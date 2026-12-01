using HarmonyLib;
using VehiclePhysics;

namespace com.github.lhervier.ksp.nmw.wheels.liftedwheelcontact
{
    /// <summary>
    /// A wheel that leaves the ground forgets where it last touched it, so that its part's own colliders keep the
    /// vessel landed when they rest on the ground.
    /// <para>Stock: a wheel off the ground keeps its last contact (<c>WheelState.hit</c>, collider and point frozen,
    /// as Unity's <c>WheelCollider.GetGroundHit</c> gives it). <c>ModuleWheelBase.LandedDetectionNeedsUpdate</c> then
    /// finds a ground collider under a wheel that is not grounded at every physics step, and
    /// <c>LandingDetectionUpdate</c> calls <c>Part.ResetCollisions</c> at every step: the part's ground contact is
    /// wiped, <c>UpdateLandedSplashed</c> runs with <c>Landed</c> false and sets the situation to FLYING or
    /// SUB_ORBITAL, until <c>OnCollisionStay</c> gives the contact back and <c>LateUpdate</c> sets LANDED again. A
    /// wheel resting alone on its other colliders (a TR-2L lying on its bracket) flips its situation twice per frame,
    /// fires <c>onVesselSituationChange</c> each time, and is saved SUB_ORBITAL. A wheel in the air on a rover held up
    /// by its other wheels only resets its own part at every step.</para>
    /// <para>Fix: before the landing detection, a wheel that is not grounded has its contact cleared, as a wheel that
    /// never touched the ground has it. The detection then sees the change once, resets the part's collisions once,
    /// and leaves the ground contact to the part's colliders. Every reader of the contact in KSP and in this mod reads
    /// it only when the wheel is grounded, but <c>ModuleWheelSteering</c>'s sideways slip, which then reads zero.</para>
    /// </summary>
    internal static class LiftedWheelContact
    {
        public static bool Enabled = true;

        private static readonly AccessTools.FieldRef<ModuleWheelBase, KSPWheelController> Wheel =
            AccessTools.FieldRefAccess<ModuleWheelBase, KSPWheelController>("wheel");

        public static void Install(Harmony harmony)
        {
            harmony.Patch(AccessTools.DeclaredMethod(typeof(ModuleWheelBase), "LandingDetectionUpdate"),
                prefix: new HarmonyMethod(typeof(LiftedWheelContact), nameof(LandingDetectionUpdatePrefix)));
        }

        private static void LandingDetectionUpdatePrefix(ModuleWheelBase __instance)
        {
            KSPWheelController wheel = Wheel(__instance);
            VehicleBase.WheelState state = wheel?.currentState;
            if (state == null || state.grounded || state.hit.collider == null)
            {
                return;
            }
            // Cleared at every step the wheel is off the ground: VPP copies Unity's frozen contact back into the state
            // at each of its own steps. No log line here, it would come at every step.
            state.hit = default;
        }
    }
}
