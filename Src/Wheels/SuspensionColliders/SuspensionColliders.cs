using System.Collections.Generic;
using HarmonyLib;
using ModuleWheels;
using UnityEngine;
using VehiclePhysics;

namespace com.github.lhervier.ksp.nmw.wheels.suspensioncolliders
{
    /// <summary>
    /// The suspension a wheel or leg draws no longer carries the part's colliders with it.
    /// <para>Stock: at every frame, <c>VPWheelCollider.UpdateVisualWheel</c> places the suspension's transform
    /// (<c>ModuleWheelSuspension.suspensionTransformName</c>, <c>SuspensionPivot</c> on most wheels) where its ray meets
    /// the ground, plus <c>groundPenetration</c>. Whatever hangs under it follows, colliders included: the TR-2L's
    /// <c>obj_bracketCollider</c> rises and falls 19 mm inside its part. A collider moved that way is teleported, with
    /// no velocity: when it rests on the ground (a wheel lying on its side, a rover on its back) it goes into the
    /// ground at every extension, PhysX pushes the part out without velocity, and the part gains energy: a TR-2L lying
    /// alone on the runway hops forever. Stock knew it for two parts only: <c>suspensionColliderName</c> switches one
    /// collider off (the LT-1's piston, the large gear's damper).</para>
    /// <para>Fix: when the wheel is set up, every enabled, solid collider under the suspension's transform, but the
    /// tyre's own shell (<c>collisionEnhancer</c>) and the tyre <c>ModuleWheelDamage</c> swaps when the wheel breaks, is moved up to the transform's parent, where the suspension at its
    /// highest puts it (<c>UpdateVisualWheel</c> with the ground touching at full compression): a collider held there
    /// is never lower in its part than stock ever puts it, so it touches the ground only where stock already would (the
    /// LT-05's lower leg, held at rest, would stick out under the foot of a leg compressed further). The drawing still
    /// moves; the collider stays still in its part, and still follows whatever moves the suspension's parent (a gear
    /// deploying). A collider that shares its object with a renderer, or sits on the suspension's transform itself, is
    /// left where it is, with a warning: moving it would freeze the drawing.</para>
    /// </summary>
    internal static class SuspensionColliders
    {
        public static bool Enabled = true;

        private static readonly AccessTools.FieldRef<ModuleWheelSuspension, Transform> SuspensionTransform =
            AccessTools.FieldRefAccess<ModuleWheelSuspension, Transform>("suspensionTransform");

        private static readonly AccessTools.FieldRef<ModuleWheelSubmodule, KSPWheelController> Wheel =
            AccessTools.FieldRefAccess<ModuleWheelSubmodule, KSPWheelController>("wheel");

        /// <summary>Part names already reported at Info, so that a rover's wheels write one line each kind.</summary>
        private static readonly HashSet<string> Reported = new HashSet<string>();

        public static void Install(Harmony harmony)
        {
            harmony.Patch(AccessTools.DeclaredMethod(typeof(ModuleWheelSuspension), "OnWheelSetup"),
                postfix: new HarmonyMethod(typeof(SuspensionColliders), nameof(OnWheelSetupPostfix)));
        }

        private static void OnWheelSetupPostfix(ModuleWheelSuspension __instance)
        {
            Transform pivot = SuspensionTransform(__instance);
            if (pivot == null || pivot.parent == null)
            {
                return;
            }
            VPWheelCollider vp = Wheel(__instance)?.wheelCollider;
            if (vp == null)
            {
                return;
            }
            List<string> moved = null;
            List<Transform> tyres = Tyres(__instance.part);
            // The colliders' poses are taken with the suspension at its highest, then it is put back where it was:
            // UpdateVisualWheel's own placement, the contact at no distance.
            Vector3 current = pivot.position;
            Transform host = vp.transform;
            pivot.position = vp.disableSuspensionMovement ? host.position : host.position - host.up
                * (vp.groundPenetration - vp.suspensionDistance * (1f - vp.suspensionAnchor) + vp.suspensionOffset);
            foreach (Collider collider in pivot.GetComponentsInChildren<Collider>(true))
            {
                if (collider is WheelCollider || collider.isTrigger || !collider.enabled)
                {
                    continue;
                }
                // The tyre's own shell (collisionEnhancer, what KSP takes as the wheel's bottom) must keep following
                // the wheel: held at rest, it would stick out under the tyre whenever the suspension compresses more.
                if (collider.name.Contains("collisionEnhancer"))
                {
                    continue;
                }
                Transform t = collider.transform;
                // The tyre, whole or broken (ModuleWheelDamage shows one or the other, the XL3's bustedwheel): it is
                // drawn, and must follow the suspension like the tyre's shell.
                if (tyres.Exists(tyre => t.IsChildOf(tyre)))
                {
                    continue;
                }
                if (!t.IsChildOf(pivot))
                {
                    // Already moved up with a parent of its own.
                    continue;
                }
                if (t == pivot || t.GetComponentInChildren<Renderer>(true) != null)
                {
                    Log.Warning($"{__instance.part.partInfo.name}: {t.name} moves with the suspension and is left "
                        + "there: moving it would freeze the drawing");
                    continue;
                }
                t.SetParent(pivot.parent, true);
                (moved = moved ?? new List<string>()).Add(t.name);
            }
            pivot.position = current;
            if (moved == null)
            {
                return;
            }
            string line = $"{__instance.part.partInfo.name}: {string.Join(", ", moved)} no longer moved by {pivot.name}";
            if (Reported.Add(__instance.part.partInfo.name))
            {
                Log.Info(line);
            }
            else
            {
                Log.Debug(line);
            }
        }

        /// <summary>The tyre's models a part's <c>ModuleWheelDamage</c> swaps when the wheel breaks.</summary>
        private static List<Transform> Tyres(Part part)
        {
            var tyres = new List<Transform>();
            foreach (ModuleWheelDamage damage in part.FindModulesImplementing<ModuleWheelDamage>())
            {
                foreach (string name in new[] { damage.damagedTransformName, damage.undamagedTransformName })
                {
                    Transform tyre = string.IsNullOrEmpty(name) ? null : part.FindModelTransform(name);
                    if (tyre != null)
                    {
                        tyres.Add(tyre);
                    }
                }
            }
            return tyres;
        }
    }
}
