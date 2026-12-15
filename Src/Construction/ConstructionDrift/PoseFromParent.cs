using System;
using System.Reflection;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.construction.constructiondrift
{
    /// <summary>
    /// Gives a part moved, rotated or attached in EVA construction mode a saved pose (orgPos, orgRot) taken from its
    /// parent's saved pose and its live pose against that parent. On stock, Part.UpdateOrgPosAndRot takes it from the
    /// live root part: in flight, the joints between the root and the part's parent are bent by gravity and the
    /// ground, and that bend goes into the edited part's saved pose while every other part keeps an unbent one. On the
    /// next load, the structure comes back straight and the edited part comes back off its parent by that bend; every
    /// further edit of the part adds one more.
    /// </summary>
    internal static class PoseFromParent
    {
        private static readonly MethodInfo OnOffsetGizmoUpdated =
            AccessTools.Method(typeof(EVAConstructionModeEditor), "OnOffsetGizmoUpdated");
        private static readonly MethodInfo OnRotateGizmoUpdated =
            AccessTools.Method(typeof(EVAConstructionModeEditor), "OnRotateGizmoUpdated");
        private static readonly MethodInfo OnAttachFlight = AccessTools.Method(typeof(Part), nameof(Part.OnAttachFlight));

        /// <summary>
        /// Patches the ends of a drag of the Move and Rotate gizmos, and the attachment of a part, in EVA construction
        /// mode: each sets the saved pose of the part again, after the stock code.
        /// </summary>
        /// <exception cref="MissingMemberException">A patched method is missing.</exception>
        public static void Install(Harmony harmony)
        {
            if (OnOffsetGizmoUpdated == null || OnRotateGizmoUpdated == null || OnAttachFlight == null)
            {
                throw new MissingMemberException(
                    "EVAConstructionModeEditor.OnOffsetGizmoUpdated, OnRotateGizmoUpdated or Part.OnAttachFlight");
            }
            HarmonyMethod gizmo = new HarmonyMethod(typeof(PoseFromParent), nameof(GizmoUpdatedPostfix));
            harmony.Patch(OnOffsetGizmoUpdated, postfix: gizmo);
            harmony.Patch(OnRotateGizmoUpdated, postfix: gizmo);
            harmony.Patch(OnAttachFlight, postfix: new HarmonyMethod(typeof(PoseFromParent), nameof(OnAttachFlightPostfix)));
        }

        /// <summary>The selected part has just been dragged with a gizmo: its saved pose is taken again.</summary>
        private static void GizmoUpdatedPostfix(EVAConstructionModeEditor __instance)
        {
            SetFromParent(__instance.SelectedPart, "moved or rotated");
        }

        /// <summary>The part has just been attached to <paramref name="parent"/>: its saved pose is taken again.</summary>
        private static void OnAttachFlightPostfix(Part __instance, Part parent)
        {
            if (__instance.parent != parent)
            {
                // Part.OnAttachFlight did nothing (parent with no vessel).
                return;
            }
            SetFromParent(__instance, "attached");
        }

        /// <summary>
        /// Sets the saved pose of <paramref name="part"/> from its parent's saved pose and its live pose against its
        /// parent: the pose the player left it in, against the part it hangs from, whatever the bend of the rest of
        /// the vessel. Nothing for a part without a parent, whose saved pose is the vessel's origin.
        /// </summary>
        private static void SetFromParent(Part part, string what)
        {
            if (part == null || part.parent == null || part.vessel == null)
            {
                return;
            }
            Transform own = part.partTransform;
            Transform parentTransform = part.parent.partTransform;
            if (own == null || parentTransform == null)
            {
                return;
            }
            Vector3 position = parentTransform.InverseTransformPoint(own.position);
            Quaternion rotation = Quaternion.Inverse(parentTransform.rotation) * own.rotation;
            Vector3 orgPos = part.parent.orgPos + part.parent.orgRot * position;
            // Quaternion.Inverse is a conjugate: products of unnormalised quaternions drift towards NaN.
            Quaternion orgRot = Normalized(part.parent.orgRot * Normalized(rotation));
            if (!IsFinite(orgPos) || !IsFinite(orgRot))
            {
                Log.Warning($"{part.partInfo.title} ({part.flightID}) {what}: pose from its parent not finite, " +
                    "stock saved pose kept");
                return;
            }
            if (Log.IsDebugEnabled)
            {
                Log.Debug($"{part.partInfo.title} ({part.flightID}) {what}: saved pose taken from its parent " +
                    $"{part.parent.partInfo.title} ({part.parent.flightID}), " +
                    $"{(orgPos - part.orgPos).magnitude * 1000f:F1} mm and " +
                    $"{AngleDegrees(orgRot, part.orgRot):F2} deg from the stock one (the bend of the vessel)");
            }
            part.orgPos = orgPos;
            part.orgRot = orgRot;
        }

        private static Quaternion Normalized(Quaternion q)
        {
            float norm = Mathf.Sqrt(q.x * q.x + q.y * q.y + q.z * q.z + q.w * q.w);
            return norm > 0f ? new Quaternion(q.x / norm, q.y / norm, q.z / norm, q.w / norm) : Quaternion.identity;
        }

        private static bool IsFinite(Vector3 v)
        {
            return !float.IsNaN(v.x) && !float.IsNaN(v.y) && !float.IsNaN(v.z) &&
                !float.IsInfinity(v.x) && !float.IsInfinity(v.y) && !float.IsInfinity(v.z);
        }

        private static bool IsFinite(Quaternion q)
        {
            return !float.IsNaN(q.x) && !float.IsNaN(q.y) && !float.IsNaN(q.z) && !float.IsNaN(q.w);
        }

        // Quaternion.Angle answers 0 below 0.162 deg: the angle from the dot product instead.
        private static double AngleDegrees(Quaternion a, Quaternion b)
        {
            double dot = Math.Abs((double)a.x * b.x + (double)a.y * b.y + (double)a.z * b.z + (double)a.w * b.w);
            return 2.0 * Math.Acos(Math.Min(1.0, dot)) * 180.0 / Math.PI;
        }
    }
}
