using System.Collections.Generic;
using System.Reflection;
using HarmonyLib;
using ModuleWheels;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.wheels.steeringscrub
{
    /// <summary>
    /// Gives each steered wheel the angle geometry asks for: a vessel turns without its tyres scrubbing when the axles of
    /// all its wheels meet at one point, the centre of the turn.
    /// <para>
    /// The game places that centre from the wheelbase alone (ModuleWheelSteering.findTurnCenter), whatever the track and
    /// the maximum angles of the wheels: close to full lock, it falls beside or between the wheels, where they cannot
    /// point. Each wheel then stops at its own maximum angle (updateSteering), they ask for different turns, and the tyres
    /// fight each other. It also picks the side a wheel steers to from the centre of mass, not from the centre of the turn:
    /// a middle axle may steer the wrong way.
    /// </para>
    /// <para>
    /// The fix replaces the angle worked out by updateSteering. The centre is the nearest one every wheel can point at
    /// within its share of its own maximum angle: the stick, times that maximum (its slider, less with its speed). Along
    /// the vessel, it is on the axle of the wheels that do not steer, as on a car; when all of them steer, it is where the
    /// turn is the tightest: halfway between the front and the rear when their maximum angles are the same.
    /// </para>
    /// <para>
    /// Wheels whose steering is inverted: all of them, the vessel turns the other way; the front or the rear alone, so that
    /// both steer to the same side, all wheels are parallel, and the vessel moves sideways without turning (crab). In any
    /// other mix no motion fits, and an inverted wheel takes the opposite of the angle the turn asks for.
    /// </para>
    /// </summary>
    public static class TurnGeometry
    {
        /// <summary>Whether the fix runs at all (settings.cfg, enabled of the SteeringScrub node).</summary>
        public static bool Enabled = true;

        /// <summary>
        /// How long a wheel off the ground still counts, in seconds: a wheel that hops must not move the centre of the
        /// turn; those of a rover a crane carries must not either.
        /// </summary>
        private const float AirborneSeconds = 3f;

        /// <summary>How often the wheels of a vessel are listed again, in seconds.</summary>
        private const float ListSeconds = 1f;

        /// <summary>Below this input, or this maximum angle in degrees, a wheel is left straight.</summary>
        private const float LeastInput = 0.001f;
        private const float LeastAngle = 0.01f;

        private static readonly MethodInfo UpdateSteering =
            AccessTools.DeclaredMethod(typeof(ModuleWheelSteering), "updateSteering");

        private static readonly Dictionary<Vessel, Turn> turns = new Dictionary<Vessel, Turn>();

        /// <summary>Patches the step where the game works out the angle of a steered wheel.</summary>
        /// <exception cref="System.MissingMemberException">ModuleWheelSteering.updateSteering is missing.</exception>
        public static void Install(Harmony harmony)
        {
            if (UpdateSteering == null)
            {
                throw new System.MissingMemberException("ModuleWheelSteering.updateSteering");
            }
            harmony.Patch(UpdateSteering,
                postfix: new HarmonyMethod(typeof(TurnGeometry), nameof(UpdateSteeringPostfix)));
            GameEvents.onGameSceneLoadRequested.Add(scene => turns.Clear());
        }

        /// <summary>
        /// Replaces the angle of a wheel, and the input given to VPP: the share of the wheel's maximum angle.
        /// </summary>
        /// <param name="input">The player's steering, positive to the left, already inverted for an inverted wheel.</param>
        private static void UpdateSteeringPostfix(ModuleWheelSteering __instance, float input, Vector3 ___CoM,
            Vector3 ___wCenter, Vector3 ___fwdAxis, Vector3 ___leftAxis, ref float __result)
        {
            KSPWheelController wheel = __instance.part.FindModuleImplementing<ModuleWheelBase>()?.Wheel;
            if (Mathf.Abs(input) < LeastInput || wheel == null || wheel.maxSteerAngle < LeastAngle)
            {
                return;
            }
            Turn turn = TurnOf(__instance.vessel);
            if (turn.At != Time.fixedTime)
            {
                turn.Work(__instance.steeringInvert ? -input : input, ___CoM, ___fwdAxis, ___leftAxis);
            }
            Vector3 own = ___wCenter - ___CoM;
            float angle;
            if (!turn.AngleOf(Vector3.Dot(own, ___fwdAxis), Vector3.Dot(own, ___leftAxis), __instance.steeringInvert,
                out angle))
            {
                return;
            }
            __instance.steerAngle = angle;
            __result = Mathf.Clamp(angle / wheel.maxSteerAngle, -1f, 1f);
        }

        private static Turn TurnOf(Vessel vessel)
        {
            Turn turn;
            if (!turns.TryGetValue(vessel, out turn))
            {
                // A new vessel is the time to forget those that are gone.
                foreach (Vessel gone in new List<Vessel>(turns.Keys))
                {
                    if (gone == null)
                    {
                        turns.Remove(gone);
                    }
                }
                turn = new Turn(vessel);
                turns.Add(vessel, turn);
            }
            return turn;
        }

        /// <summary>A wheel of the vessel, and the last time it touched the ground.</summary>
        private sealed class Wheel
        {
            public ModuleWheelBase Base;
            public ModuleWheelSteering Steering;
            public float Touched;
        }

        /// <summary>A wheel that steers, at one physics step: its place from the centre of mass, its share of its maximum
        /// angle, in radians, and the distance aside it needs per metre ahead of the centre.</summary>
        private struct Steered
        {
            public float Ahead, Left, Limit, Slope;
            public bool Inverted;
        }

        /// <summary>The turn a vessel is asked for, worked out once per physics step for all its wheels.</summary>
        private sealed class Turn
        {
            /// <summary>The physics step (Time.fixedTime) this turn was worked out at.</summary>
            public float At = float.MinValue;

            private readonly Vessel vessel;
            private readonly List<Steered> steered = new List<Steered>();
            private List<Wheel> wheels = new List<Wheel>();
            private float listed = float.MinValue;

            // 1 to turn left, -1 right.
            private float side;
            private bool allInverted, crab;
            private float crabAngle, centreAhead, centreAside;

            public Turn(Vessel vessel)
            {
                this.vessel = vessel;
            }

            /// <summary>Works out the turn, from the player's steering and the axes the game gives the vessel.</summary>
            public void Work(float input, Vector3 centreOfMass, Vector3 forward, Vector3 left)
            {
                At = Time.fixedTime;
                ListWheels();
                float fixedAhead = 0f, front = float.MinValue, rear = float.MaxValue;
                int fixedCount = 0;
                steered.Clear();
                allInverted = true;
                bool grounded = wheels.Exists(Counts);
                foreach (Wheel wheel in wheels)
                {
                    KSPWheelController controller = wheel.Base.Wheel;
                    if (controller == null || grounded && !Counts(wheel))
                    {
                        continue;
                    }
                    Vector3 at = wheel.Base.part.partTransform.TransformPoint(wheel.Base.WheelOrgPosR) - centreOfMass;
                    float ahead = Vector3.Dot(at, forward);
                    if (wheel.Steering == null || !wheel.Steering.steeringEnabled ||
                        controller.maxSteerAngle < LeastAngle)
                    {
                        fixedAhead += ahead;
                        fixedCount++;
                        continue;
                    }
                    float limit = Mathf.Abs(input) * controller.maxSteerAngle * Mathf.Deg2Rad;
                    steered.Add(new Steered
                    {
                        Ahead = ahead, Left = Vector3.Dot(at, left), Limit = limit, Slope = 1f / Mathf.Tan(limit),
                        Inverted = wheel.Steering.steeringInvert
                    });
                    allInverted &= wheel.Steering.steeringInvert;
                    front = Mathf.Max(front, ahead);
                    rear = Mathf.Min(rear, ahead);
                }
                if (steered.Count == 0)
                {
                    return;
                }
                side = Mathf.Sign(input) * (allInverted ? -1f : 1f);
                bool frontInverted;
                crab = IsCrab(front, rear, out frontInverted) && fixedCount == 0;
                if (crab)
                {
                    // Parallel wheels: the one that turns the least decides for all.
                    float least = float.MaxValue;
                    foreach (Steered wheel in steered)
                    {
                        least = Mathf.Min(least, wheel.Limit);
                    }
                    crabAngle = -side * (frontInverted ? -1f : 1f) * least * Mathf.Rad2Deg;
                    return;
                }
                centreAhead = fixedCount > 0 ? fixedAhead / fixedCount : Tightest(front, rear);
                centreAside = Aside(centreAhead);
            }

            /// <summary>
            /// The angle of a wheel, in degrees, with the game's sign: negative to the left. False when no wheel that
            /// counts steers: the game's own angle is then left.
            /// </summary>
            public bool AngleOf(float ahead, float left, bool inverted, out float angle)
            {
                angle = 0f;
                if (steered.Count == 0)
                {
                    return false;
                }
                if (crab)
                {
                    angle = crabAngle;
                    return true;
                }
                // A wheel that does not count may lie beyond the centre: it is not turned past a right angle.
                float aside = Mathf.Max(centreAside - left * side, 0f);
                angle = -side * Mathf.Atan2(ahead - centreAhead, aside) * Mathf.Rad2Deg;
                if (inverted && !allInverted)
                {
                    angle = -angle;
                }
                return true;
            }

            private void ListWheels()
            {
                if (Time.fixedTime - listed < ListSeconds && Time.fixedTime >= listed)
                {
                    wheels.RemoveAll(w => w.Base == null || w.Base.vessel != vessel);
                }
                else
                {
                    listed = Time.fixedTime;
                    List<Wheel> before = wheels;
                    wheels = new List<Wheel>();
                    foreach (ModuleWheelBase wheelBase in vessel.FindPartModulesImplementing<ModuleWheelBase>())
                    {
                        if (wheelBase.wheelType != WheelType.LEG)
                        {
                            wheels.Add(before.Find(w => w.Base == wheelBase) ?? new Wheel
                            {
                                Base = wheelBase, Touched = Time.fixedTime,
                                Steering = wheelBase.part.FindModuleImplementing<ModuleWheelSteering>()
                            });
                        }
                    }
                }
                foreach (Wheel wheel in wheels)
                {
                    if (wheel.Base.isGrounded)
                    {
                        wheel.Touched = Time.fixedTime;
                    }
                }
            }

            private static bool Counts(Wheel wheel)
            {
                return Time.fixedTime - wheel.Touched < AirborneSeconds;
            }

            /// <summary>
            /// Whether the front and the rear steer to the same side: one of them is inverted as a whole, the other not at
            /// all. The wheels in the middle half of the wheelbase have no say.
            /// </summary>
            private bool IsCrab(float front, float rear, out bool frontInverted)
            {
                int fronts = 0, frontsInverted = 0, rears = 0, rearsInverted = 0;
                float quarter = (front - rear) / 4f;
                foreach (Steered wheel in steered)
                {
                    if (wheel.Ahead > front - quarter)
                    {
                        fronts++;
                        frontsInverted += wheel.Inverted ? 1 : 0;
                    }
                    else if (wheel.Ahead < rear + quarter)
                    {
                        rears++;
                        rearsInverted += wheel.Inverted ? 1 : 0;
                    }
                }
                frontInverted = frontsInverted > 0;
                return fronts > 0 && rears > 0 &&
                    (frontsInverted == fronts && rearsInverted == 0 || frontsInverted == 0 && rearsInverted == rears);
            }

            /// <summary>
            /// Where along the vessel the centre can be the nearest, between its rear and its front axle. The distance
            /// aside is a convex function of that place: it is narrowed down by thirds, to a hundred thousandth.
            /// </summary>
            private float Tightest(float front, float rear)
            {
                for (int i = 0; i < 30; i++)
                {
                    float third = (front - rear) / 3f;
                    if (Aside(rear + third) < Aside(front - third))
                    {
                        front -= third;
                    }
                    else
                    {
                        rear += third;
                    }
                }
                return (front + rear) / 2f;
            }

            /// <summary>How far aside the nearest centre every steered wheel can point at is, at a place along the vessel.</summary>
            private float Aside(float ahead)
            {
                float aside = float.MinValue;
                foreach (Steered wheel in steered)
                {
                    aside = Mathf.Max(aside, wheel.Left * side + Mathf.Abs(wheel.Ahead - ahead) * wheel.Slope);
                }
                return aside;
            }
        }
    }
}
