using System;
using com.github.lhervier.ksp.nmw.common.vesselbodies;
using HarmonyLib;
using UnityEngine;
using VehiclePhysics;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning
{
    /// <summary>
    /// EXPLORATION ONLY, not to be released: installed with probeExplore = true in the FixedTuning node; both switches
    /// below are static, to be changed in flight by set_member.
    /// <para>maxDepenetration above 0 holds every wheel's rigidbody maxDepenetrationVelocity to it after
    /// VehicleBase.FixedUpdate, which sets it to Lerp(8, 1, speed) m/s at every step.</para>
    /// <para>noPull: after each ModuleWheelSuspension.FixedUpdate, a suspension whose last ground hit pulled its part
    /// towards the ground (WheelHit.force below 0) gets the opposite force on its part, along the hit's normal at the
    /// hit's point: the pull cancelled, a step late.</para>
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class DepenetrationProbe : MonoBehaviour
    {
        public static float maxDepenetration;
        public static bool noPull;

        /// <summary>
        /// physicalTyre: after VPP sets the WheelCollider's spring, its targetPosition goes to 0 (the spring no longer
        /// takes the part's own weight off what it pushes the ground with), and its damper is bounded so that
        /// k x + c v, x the compression from full extension and v its speed at the last step, stays at or above 0:
        /// the tyre pushes the ground, never pulls it.
        /// </summary>
        public static bool physicalTyre;

        /// <summary>With physicalTyre: the damper goes to 0 whenever the suspension extends, rather than bounded.</summary>
        public static bool strictNoPull;

        /// <summary>
        /// The persistent id of the part whose energy is audited, 0 for none: at every step, the change of its kinetic
        /// energy, and the work of gravity, of its suspension (along the hit's normal, and along the suspension's axis),
        /// of its tyre and of its colliders' contacts, summed and logged every <see cref="AuditSeconds"/> s, in W.
        /// </summary>
        public static uint auditPart;

        public static float AuditSeconds = 5f;

        /// <summary>Above 0: the solverVelocityIterations of the audited part's rigidbody, set at every step.</summary>
        public static int velocityIterations;

        /// <summary>
        /// Above 0: records that many steps of the audited part into nmw-steps.csv in KSP's folder, one line per step:
        /// the position change PhysX made beyond v dt (its corrections), the suspension's force and torque, the
        /// rotation, the contacts' impulse.
        /// </summary>
        public static int recordSteps;

        private static Vector3 lastPosition;
        private static readonly System.Collections.Generic.List<string> rows = new System.Collections.Generic.List<string>();

        private static void Record(ModuleWheels.ModuleWheelSuspension suspension, VehicleBase.WheelState state,
            AuditContacts contacts)
        {
            Part part = suspension.part;
            Rigidbody rb = part.Rigidbody;
            Vector3 up = part.vessel.upAxis;
            float dt = Time.fixedDeltaTime;
            Vector3 pos = rb.position;
            if (rows.Count > 0)
            {
                Vector3 step = pos - lastPosition;
                Vector3 hidden = step - rb.velocity * dt;
                float force = 0f, torqueAcross = 0f, comp = 0f, angle = 0f;
                if (state != null && state.grounded)
                {
                    force = state.hit.force;
                    comp = state.suspensionCompression;
                    Vector3 f = state.hit.normal * state.hit.force;
                    Vector3 torque = Vector3.Cross(state.hit.point - rb.worldCenterOfMass, f);
                    // The torque's component that turns the part about the horizontal axis it rocks on.
                    Vector3 across = Vector3.Cross(up, part.transform.up).normalized;
                    torqueAcross = Vector3.Dot(torque, across);
                    angle = Vector3.Angle(state.hit.normal, WheelContacts.Controller(suspension).SuspensionAxis) ;
                }
                Vector3 impulse = contacts.impulse;
                if (Vector3.Dot(impulse, up) < 0f)
                {
                    impulse = -impulse;
                }
                Vector3 acrossAxis = Vector3.Cross(up, part.transform.up).normalized;
                rows.Add(string.Format(System.Globalization.CultureInfo.InvariantCulture,
                    "{0:F3},{1:F3},{2:F3},{3:F4},{4:F4},{5:F3},{6:F4},{7:F4},{8:F3},{9},{10:F1}",
                    Planetarium.GetUniversalTime(), 1000 * Vector3.Dot(hidden, up), 1000 * Vector3.Dot(step, up),
                    Vector3.Dot(rb.velocity, up), force, comp, torqueAcross, Vector3.Dot(rb.angularVelocity, acrossAxis),
                    Vector3.Dot(impulse, up), contacts.count, angle));
            }
            else
            {
                rows.Add("ut,hidden_up_mm,step_up_mm,v_up,susp_force_kN,compression,susp_torque_kNm,omega_rad_s," +
                    "contact_impulse_up,contacts,ray_normal_deg");
            }
            lastPosition = pos;
            if (rows.Count > recordSteps)
            {
                System.IO.File.WriteAllLines(System.IO.Path.Combine(KSPUtil.ApplicationRootPath, "nmw-steps.csv"),
                    rows.ToArray());
                rows.Clear();
                recordSteps = 0;
            }
        }

        private static Vector3 lastVelocity, lastAngular, lastHitPoint;
        private static float lastKinetic;
        private static bool auditStarted;
        private static double sumKinetic, sumGravity, sumNormal, sumAxis, sumTyre, sumContact, sumTime;

        /// <summary>Kinetic energy of a body, translation and rotation, in kJ (t, m/s).</summary>
        private static float Kinetic(Rigidbody rb)
        {
            Vector3 w = Quaternion.Inverse(rb.rotation * rb.inertiaTensorRotation) * rb.angularVelocity;
            Vector3 i = rb.inertiaTensor;
            return 0.5f * rb.mass * rb.velocity.sqrMagnitude
                + 0.5f * (i.x * w.x * w.x + i.y * w.y * w.y + i.z * w.z * w.z);
        }

        /// <summary>Velocity at a world point of a body, from its velocities at the last step and now, averaged.</summary>
        private static Vector3 PointVelocity(Rigidbody rb, Vector3 point)
        {
            Vector3 r = point - rb.worldCenterOfMass;
            Vector3 now = rb.velocity + Vector3.Cross(rb.angularVelocity, r);
            Vector3 before = lastVelocity + Vector3.Cross(lastAngular, r);
            return 0.5f * (now + before);
        }

        private static void Audit(ModuleWheels.ModuleWheelSuspension suspension, VehicleBase.WheelState state)
        {
            Part part = suspension.part;
            Rigidbody rb = part.Rigidbody;
            auditedBody = rb;
            AuditContacts contacts = part.gameObject.GetComponent<AuditContacts>()
                ?? part.gameObject.AddComponent<AuditContacts>();
            float dt = Time.fixedDeltaTime;
            float kinetic = Kinetic(rb);
            if (auditStarted)
            {
                Vector3 g = FlightGlobals.getGeeForceAtPosition(rb.worldCenterOfMass);
                sumKinetic += kinetic - lastKinetic;
                sumGravity += rb.mass * Vector3.Dot(g, 0.5f * (rb.velocity + lastVelocity)) * dt;
                if (state != null && state.grounded)
                {
                    Vector3 pv = PointVelocity(rb, state.hit.point);
                    sumNormal += state.hit.force * Vector3.Dot(state.hit.normal, pv) * dt;
                    // The suspension's axis, pointing away from the ground like the hit's normal.
                    Vector3 axis = WheelContacts.Controller(suspension).SuspensionAxis.normalized;
                    if (Vector3.Dot(axis, state.hit.normal) < 0f)
                    {
                        axis = -axis;
                    }
                    sumAxis += state.hit.force * Vector3.Dot(axis, pv) * dt;
                    Vector3 tyre = state.hit.forwardDir * state.tireForce.y + state.hit.sidewaysDir * state.tireForce.x;
                    sumTyre += Vector3.Dot(tyre, pv) * dt;
                }
                if (contacts.count > 0)
                {
                    Vector3 point = contacts.pointSum / contacts.count;
                    Vector3 impulse = contacts.impulse;
                    if (Vector3.Dot(impulse, part.vessel.upAxis) < 0f)
                    {
                        impulse = -impulse;
                    }
                    sumContact += Vector3.Dot(impulse, PointVelocity(rb, point));
                }
                sumTime += dt;
                if (sumTime >= AuditSeconds)
                {
                    double other = sumKinetic - sumGravity;
                    Log.Info(string.Format(System.Globalization.CultureInfo.InvariantCulture,
                        "AUDIT {0} over {1:F1} s, W: kinetic change {2:F2}, gravity {3:F2}, so other forces {4:F2} = " +
                        "suspension along normal {5:F2} (or along axis {6:F2}) + tyre {7:F2} + contacts {8:F2} + " +
                        "unaccounted {9:F2} (with normal) / {10:F2} (with axis)",
                        part.partInfo.name, sumTime, 1000 * sumKinetic / sumTime, 1000 * sumGravity / sumTime,
                        1000 * other / sumTime, 1000 * sumNormal / sumTime, 1000 * sumAxis / sumTime,
                        1000 * sumTyre / sumTime, 1000 * sumContact / sumTime,
                        1000 * (other - sumNormal - sumTyre - sumContact) / sumTime,
                        1000 * (other - sumAxis - sumTyre - sumContact) / sumTime));
                    sumKinetic = sumGravity = sumNormal = sumAxis = sumTyre = sumContact = sumTime = 0;
                }
            }
            if (recordSteps > 0)
            {
                Record(suspension, state, contacts);
            }
            contacts.Clear();
            lastKinetic = kinetic;
            lastVelocity = rb.velocity;
            lastAngular = rb.angularVelocity;
            auditStarted = true;
        }

        /// <summary>
        /// Any part (persistent id in recordAnyPart), wheel or not: records recordAnySteps steps into
        /// nmw-steps-&lt;id&gt;.csv: the position change beyond v dt, the vertical velocity, the contacts' impulse.
        /// </summary>
        public static uint recordAnyPart;
        public static int recordAnySteps = 300;

        [KSPAddon(KSPAddon.Startup.Flight, false)]
        public class StepProbe : MonoBehaviour
        {
            private Part part;
            private Vector3 last;
            private readonly System.Collections.Generic.List<string> lines = new System.Collections.Generic.List<string>();

            private void FixedUpdate()
            {
                if (recordAnyPart == 0)
                {
                    return;
                }
                if (part == null || part.persistentId != recordAnyPart)
                {
                    FlightGlobals.FindLoadedPart(recordAnyPart, out part);
                    lines.Clear();
                    if (part == null || part.Rigidbody == null)
                    {
                        return;
                    }
                }
                Rigidbody rb = part.Rigidbody;
                AuditContacts contacts = part.gameObject.GetComponent<AuditContacts>()
                    ?? part.gameObject.AddComponent<AuditContacts>();
                Vector3 up = part.vessel.upAxis;
                if (lines.Count == 0)
                {
                    lines.Add("ut,hidden_up_mm,step_up_mm,v_up,contact_impulse_up,contacts");
                }
                else
                {
                    Vector3 step = rb.position - last;
                    Vector3 impulse = contacts.impulse;
                    if (Vector3.Dot(impulse, up) < 0f)
                    {
                        impulse = -impulse;
                    }
                    lines.Add(string.Format(System.Globalization.CultureInfo.InvariantCulture,
                        "{0:F3},{1:F3},{2:F3},{3:F4},{4:F4},{5}", Planetarium.GetUniversalTime(),
                        1000 * Vector3.Dot(step - rb.velocity * Time.fixedDeltaTime, up), 1000 * Vector3.Dot(step, up),
                        Vector3.Dot(rb.velocity, up), Vector3.Dot(impulse, up), contacts.count));
                }
                contacts.Clear();
                last = rb.position;
                if (lines.Count > recordAnySteps)
                {
                    System.IO.File.WriteAllLines(System.IO.Path.Combine(KSPUtil.ApplicationRootPath,
                        "nmw-steps-" + recordAnyPart + ".csv"), lines.ToArray());
                    lines.Clear();
                    recordAnyPart = 0;
                }
            }
        }

        /// <summary>Sums the impulses of a part's colliders' contacts between two steps.</summary>
        public class AuditContacts : MonoBehaviour
        {
            public Vector3 impulse, pointSum;
            public int count;
            /// <summary>The deepest penetration of a contact since the last Clear (m, 0 when none overlaps).</summary>
            public float maxPenetration;

            public void Clear()
            {
                impulse = pointSum = Vector3.zero;
                count = 0;
                maxPenetration = 0f;
            }

            private void OnCollisionStay(Collision collision)
            {
                Record(collision);
            }

            private void OnCollisionEnter(Collision collision)
            {
                Record(collision);
            }

            private void Record(Collision collision)
            {
                impulse += collision.impulse;
                for (int i = 0; i < collision.contactCount; i++)
                {
                    ContactPoint c = collision.GetContact(i);
                    pointSum += c.point;
                    count++;
                    if (-c.separation > maxPenetration)
                    {
                        maxPenetration = -c.separation;
                    }
                }
            }
        }

        private static readonly System.Collections.Generic.Dictionary<WheelCollider, float> lastCompression =
            new System.Collections.Generic.Dictionary<WheelCollider, float>();

        /// <summary>
        /// Above 1: the audited part's suspension travel is made this many times longer upwards, the fully extended
        /// point kept where it was and the weight the spring takes off kept the same: its end-stop out of reach.
        /// </summary>
        public static float travelScale;

        /// <summary>Above 0: the audited part's targetPosition, travel and centre left as VPP sets them.</summary>
        public static float targetOverride;

        /// <summary>Metres added to the audited part's travel upwards (the centre raised as much: the fully extended
        /// point kept), targetPosition left as VPP sets it.</summary>
        public static float travelExtra;

        /// <summary>Metres the audited part's collider centre is raised, travel and targetPosition unchanged: the
        /// whole travel, fully extended point included, moves up.</summary>
        public static float centerExtra;

        /// <summary>Above 0: the audited part's wheel radius (the centre left where it is: combine with centerExtra
        /// to keep the compression).</summary>
        public static float radiusOverride;

        /// <summary>Above 0: the audited part's spring times this, the damper times its square root (damping ratio
        /// kept). targetPosition is left to targetOverride; not for use with travelScale.</summary>
        public static float springScale;

        /// <summary>Above 0: the audited part's damper times this, after springScale.</summary>
        public static float damperScale;

        /// <summary>
        /// The audited part's suspension force taken from PhysX: its WheelCollider gets a spring of
        /// <see cref="ImplicitOff"/> and no damper, and the probe applies, before each physics step, the force
        /// F = k x1 + c v1 that the spring and damper VPP gave would push with at the END of the step (backward Euler),
        /// x1 and v1 the compression and its rate the part reaches under that force and gravity, the part taken alone
        /// (its own mass and inertia; what its other contacts do is not foreseen). Along the hit's normal, projected as
        /// PhysX projects its own (F times the cosine of the suspension axis to the normal), at the point of the ray.
        /// </summary>
        public static bool implicitSpring;

        /// <summary>With implicitSpring: whether gravity is foreseen in v1.</summary>
        public static bool implicitGravity = true;

        /// <summary>With implicitSpring: whether the force is kept at or above 0 (the suspension never pulls).</summary>
        public static bool implicitNoPull;

        /// <summary>With implicitSpring: the last force applied (kN, along the axis), compression (m) and rate (m/s).</summary>
        public static float implicitForce, implicitX, implicitV;

        /// <summary>With implicitSpring: whether the probe's own ray found the ground at the last step.</summary>
        public static bool implicitGrounded;

        /// <summary>The layers a wheel collider on <paramref name="layer"/> collides with.</summary>
        private static int WheelLayers(int layer)
        {
            int mask = 0;
            for (int i = 0; i < 32; i++)
            {
                if (!Physics.GetIgnoreLayerCollision(layer, i))
                {
                    mask |= 1 << i;
                }
            }
            return mask;
        }

        /// <summary>
        /// Above 0: records that many physics steps of every wheel part of the active vessel into nmw-survey.csv in
        /// KSP's folder, one line per part and step: its contacts' deepest penetration (what a depenetration velocity
        /// must clear: penetration / dt in one step), its contacts, its position change beyond v dt, its speed and the
        /// maxDepenetrationVelocity VPP gave it.
        /// </summary>
        public static int surveySteps;

        private static readonly System.Collections.Generic.List<string> surveyRows =
            new System.Collections.Generic.List<string>();
        private static readonly System.Collections.Generic.Dictionary<Part, Vector3> surveyLast =
            new System.Collections.Generic.Dictionary<Part, Vector3>();
        private static int surveyDone;
        private static float surveyTime = -1f;

        private static void Survey(Part part)
        {
            if (part.vessel != FlightGlobals.ActiveVessel)
            {
                return;
            }
            Rigidbody rb = part.Rigidbody;
            AuditContacts contacts = part.gameObject.GetComponent<AuditContacts>()
                ?? part.gameObject.AddComponent<AuditContacts>();
            if (Time.fixedTime != surveyTime)
            {
                surveyTime = Time.fixedTime;
                surveyDone++;
                if (surveyRows.Count == 0)
                {
                    surveyRows.Add("ut,part,penetration_mm,contacts,hidden_mm,speed,max_depenetration");
                }
            }
            Vector3 last;
            if (surveyLast.TryGetValue(part, out last))
            {
                Vector3 hidden = rb.position - last - rb.velocity * Time.fixedDeltaTime;
                surveyRows.Add(string.Format(System.Globalization.CultureInfo.InvariantCulture,
                    "{0:F2},{1},{2:F3},{3},{4:F3},{5:F3},{6:G3}", Planetarium.GetUniversalTime(), part.persistentId,
                    1000f * contacts.maxPenetration, contacts.count, 1000f * hidden.magnitude, rb.velocity.magnitude,
                    rb.maxDepenetrationVelocity));
            }
            surveyLast[part] = rb.position;
            contacts.Clear();
            if (surveyDone > surveySteps)
            {
                System.IO.File.WriteAllLines(System.IO.Path.Combine(KSPUtil.ApplicationRootPath, "nmw-survey.csv"),
                    surveyRows.ToArray());
                surveyRows.Clear();
                surveyLast.Clear();
                surveyDone = 0;
                surveySteps = 0;
            }
        }

        private const float ImplicitOff = 1e-4f;
        private static float implicitK, implicitC;
        private static WheelCollider implicitCollider;

        /// <summary>
        /// After VPP has read the suspension force of a wheel, before it computes its tyre's load from it: for the
        /// audited part with implicitSpring, applies the implicit force and adds it to the force VPP reads, as
        /// EndStopSlide does with its end-stop force.
        /// </summary>
        private static void CalculateSuspensionForcesPostfix(VehicleBase __instance, VehicleBase.WheelState wheel)
        {
            if (!implicitSpring || auditedBody == null || Body(__instance) != auditedBody)
            {
                return;
            }
            ApplyImplicit(auditedBody, wheel);
            if (wheel.grounded && implicitGrounded && implicitForce > 0f)
            {
                wheel.hit.force += implicitForce;
            }
        }

        /// <summary>Applies the implicit suspension force of <see cref="implicitSpring"/> to the audited part.</summary>
        private static void ApplyImplicit(Rigidbody rb, VehicleBase.WheelState state)
        {
            WheelCollider wc = implicitCollider;
            implicitGrounded = false;
            if (wc == null || state == null || implicitK <= 0f)
            {
                implicitForce = 0f;
                return;
            }
            Transform t = wc.transform;
            Vector3 up = t.up;
            Vector3 centre = t.TransformPoint(wc.center);
            // Our own ray, from the top of the wheel at full compression down to its bottom at full extension: PhysX's
            // ground hit cannot be used, its spring off makes it call the wheel in the air whenever it extends
            // (eLIMIT_SUSPENSION_EXPANSION_VELOCITY: the spring cannot push the wheel's mass down fast enough).
            RaycastHit ray;
            if (!Physics.Raycast(centre + up * wc.radius, -up, out ray, wc.suspensionDistance + 2f * wc.radius,
                WheelLayers(wc.gameObject.layer), QueryTriggerInteraction.Ignore))
            {
                implicitForce = 0f;
                return;
            }
            implicitGrounded = true;
            Vector3 n = ray.normal;
            float cos = Vector3.Dot(up, n);
            if (cos < 0.1f)
            {
                implicitForce = 0f;
                return;
            }
            // The ray along -up from the centre meets the ground's plane (through the last hit, along its normal) at
            // L: the compression from full extension, in the current pose, is travel + radius - L.
            float L = Vector3.Dot(centre - ray.point, n) / cos;
            float x = wc.suspensionDistance + wc.radius - L;
            Vector3 point = centre - up * L;
            // Compression grows as the point moves towards the ground: dx/dt = -(V . n) / cos.
            float v = -Vector3.Dot(rb.GetPointVelocity(point), n) / cos;
            float dt = Time.fixedDeltaTime;
            float vFree = v;
            if (implicitGravity)
            {
                Vector3 g = FlightGlobals.getGeeForceAtPosition(rb.worldCenterOfMass);
                vFree += -dt * Vector3.Dot(g, n) / cos;
            }
            // Compliance of the part at the point along the normal: 1/m + (r x n) . I^-1 (r x n).
            Vector3 r = point - rb.worldCenterOfMass;
            Vector3 rn = Vector3.Cross(r, n);
            Quaternion q = rb.rotation * rb.inertiaTensorRotation;
            Vector3 local = Quaternion.Inverse(q) * rn;
            Vector3 I = rb.inertiaTensor;
            Vector3 inv = new Vector3(local.x / I.x, local.y / I.y, local.z / I.z);
            float alpha = 1f / rb.mass + Vector3.Dot(rn, q * inv);
            // F = k (x + v1 dt) + c v1, v1 = vFree - dt alpha F (the normal force is F cos, and the compression rate it
            // changes is that over cos): F (1 + (k dt + c) dt alpha) = k x + (k dt + c) vFree.
            float kc = implicitK * dt + implicitC;
            float force = (implicitK * x + kc * vFree) / (1f + kc * dt * alpha);
            if (implicitNoPull && force < 0f)
            {
                force = 0f;
            }
            implicitForce = force;
            implicitX = x;
            implicitV = v;
            rb.AddForceAtPosition(n * (force * cos), point, ForceMode.Force);
        }

        private static Rigidbody auditedBody;

        private static void UpdateWheelColliderPostfix(WheelCollider wheelCol)
        {
            if (wheelCol != null && auditedBody != null && wheelCol.attachedRigidbody == auditedBody)
            {
                if (springScale > 0f)
                {
                    // Spring times springScale, damping ratio kept; targetPosition is set apart (targetOverride).
                    JointSpring s = wheelCol.suspensionSpring;
                    s.spring *= springScale;
                    s.damper *= Mathf.Sqrt(springScale);
                    wheelCol.suspensionSpring = s;
                }
                if (damperScale > 0f)
                {
                    JointSpring s = wheelCol.suspensionSpring;
                    s.damper *= damperScale;
                    wheelCol.suspensionSpring = s;
                }
                if (radiusOverride > 0f)
                {
                    wheelCol.radius = radiusOverride;
                }
                if (implicitSpring)
                {
                    // The spring and damper VPP (and FixedTuning) gave PhysX, kept for the implicit force, and PhysX's
                    // own suspension force switched off.
                    JointSpring s = wheelCol.suspensionSpring;
                    if (s.spring > ImplicitOff)
                    {
                        implicitK = s.spring;
                        implicitC = s.damper;
                    }
                    s.spring = ImplicitOff;
                    s.damper = 0f;
                    wheelCol.suspensionSpring = s;
                    implicitCollider = wheelCol;
                }
            }
            if (wheelCol != null && travelScale > 1f && auditedBody != null && wheelCol.attachedRigidbody == auditedBody)
            {
                float travel = wheelCol.suspensionDistance;
                float longer = travel * travelScale;
                JointSpring s = wheelCol.suspensionSpring;
                // VPP's own target, from scratch (its slerp would otherwise drift ours): the weight taken off kept.
                float target = Mathf.Clamp(wheelCol.sprungMass * Physics.gravity.magnitude / (s.spring * travel), 0.1f, 1f);
                if (Physics.gravity.magnitude < 0.1f)
                {
                    target = Mathf.Clamp(wheelCol.sprungMass * 9.81f / (s.spring * travel), 0.1f, 1f);
                }
                s.targetPosition = Mathf.Clamp01(target * travel / longer);
                wheelCol.suspensionSpring = s;
                wheelCol.suspensionDistance = longer;
                wheelCol.center = wheelCol.center + Vector3.up * (longer - travel);
            }
            if (wheelCol != null && auditedBody != null && wheelCol.attachedRigidbody == auditedBody)
            {
                // travelScale split into its parts, one at a time.
                if (targetOverride > 0f)
                {
                    JointSpring s = wheelCol.suspensionSpring;
                    s.targetPosition = targetOverride;
                    wheelCol.suspensionSpring = s;
                }
                if (travelExtra != 0f)
                {
                    wheelCol.suspensionDistance = wheelCol.suspensionDistance + travelExtra;
                    wheelCol.center = wheelCol.center + Vector3.up * travelExtra;
                }
                if (centerExtra != 0f)
                {
                    wheelCol.center = wheelCol.center + Vector3.up * centerExtra;
                }
            }
            if (!physicalTyre || wheelCol == null)
            {
                return;
            }
            JointSpring spring = wheelCol.suspensionSpring;
            spring.targetPosition = 0f;
            WheelHit hit;
            if (wheelCol.GetGroundHit(out hit))
            {
                Transform t = wheelCol.transform;
                Vector3 up = t.up;
                Vector3 centre = t.TransformPoint(wheelCol.center);
                // From full extension: the contact point, fully extended, lies suspensionDistance + radius below the
                // collider's centre along its up axis.
                float x = wheelCol.suspensionDistance + wheelCol.radius - Vector3.Dot(centre - hit.point, up);
                float previous;
                float v = lastCompression.TryGetValue(wheelCol, out previous)
                    ? (x - previous) / Time.fixedDeltaTime
                    : 0f;
                lastCompression[wheelCol] = x;
                if (v < 0f && strictNoPull)
                {
                    spring.damper = 0f;
                }
                else if (v < 0f)
                {
                    float most = Mathf.Max(spring.spring * Mathf.Max(x, 0f) / -v, 0f);
                    if (spring.damper > most)
                    {
                        spring.damper = most;
                    }
                }
            }
            else
            {
                lastCompression.Remove(wheelCol);
            }
            wheelCol.suspensionSpring = spring;
        }

        private static readonly AccessTools.FieldRef<VehicleBase, Rigidbody> Body =
            AccessTools.FieldRefAccess<VehicleBase, Rigidbody>("m_rigidbody");

        private void Start()
        {
            ConfigNode node = com.github.lhervier.ksp.nmw.SettingsFile.Node(Settings.Name);
            if (!com.github.lhervier.ksp.nmw.SettingsFile.ReadBool(node, Settings.Name, "probeExplore", false,
                Log.Instance))
            {
                return;
            }
            try
            {
                Harmony harmony = new Harmony("com.github.lhervier.ksp.nmw.wheels.fixedtuning.depenetrationprobe");
                harmony.Patch(AccessTools.DeclaredMethod(typeof(VehicleBase), "FixedUpdate"),
                    postfix: new HarmonyMethod(typeof(DepenetrationProbe), nameof(VehicleFixedUpdatePostfix)));
                harmony.Patch(AccessTools.DeclaredMethod(typeof(ModuleWheels.ModuleWheelSuspension), "FixedUpdate"),
                    postfix: new HarmonyMethod(typeof(DepenetrationProbe), nameof(SuspensionFixedUpdatePostfix)));
                harmony.Patch(AccessTools.DeclaredMethod(typeof(VPWheelCollider), "UpdateWheelCollider"),
                    postfix: new HarmonyMethod(typeof(DepenetrationProbe), nameof(UpdateWheelColliderPostfix)));
                harmony.Patch(AccessTools.DeclaredMethod(typeof(VehicleBase), "CalculateSuspensionForces"),
                    postfix: new HarmonyMethod(typeof(DepenetrationProbe), nameof(CalculateSuspensionForcesPostfix)));
                Log.Info("EXPLORATION: depenetration and no-pull probes installed, both off");
            }
            catch (Exception e)
            {
                Log.Error($"Could not install the exploration probes: {e}");
            }
        }

        private static void VehicleFixedUpdatePostfix(VehicleBase __instance)
        {
            Rigidbody body = Body(__instance);
            if (maxDepenetration > 0f && body != null)
            {
                body.maxDepenetrationVelocity = maxDepenetration;
            }
        }

        private static void SuspensionFixedUpdatePostfix(ModuleWheels.ModuleWheelSuspension __instance)
        {
            if (__instance.part == null || __instance.part.packed || __instance.part.Rigidbody == null)
            {
                return;
            }
            if (surveySteps > 0)
            {
                Survey(__instance.part);
            }
            KSPWheelController wheel = WheelContacts.Controller(__instance);
            VehicleBase.WheelState state = wheel != null ? wheel.currentState : null;
            if (auditPart != 0 && __instance.part.persistentId == auditPart)
            {
                if (velocityIterations > 0 && __instance.part.Rigidbody.solverVelocityIterations != velocityIterations)
                {
                    __instance.part.Rigidbody.solverVelocityIterations = velocityIterations;
                }
                Audit(__instance, state);
            }
            if (!noPull || state == null || !state.grounded || state.hit.force >= 0f)
            {
                return;
            }
            __instance.part.Rigidbody.AddForceAtPosition(state.hit.normal * -state.hit.force, state.hit.point,
                ForceMode.Force);
        }
    }
}
