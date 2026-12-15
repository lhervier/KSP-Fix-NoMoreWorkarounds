using System;
using System.Reflection;
using EditorGizmos;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.construction.constructionsnap
{
    /// <summary>
    /// In flight, rounds a part snapped with the gizmos in Absolute mode in the design frame of its vessel: the frame of
    /// the saved poses (orgPos, orgRot), relative to the root part, as the vessel was built, unbent. On stock, at the
    /// first click on a handle, GizmoOffset.SnapToGrid and GizmoRotate.SnapToGrid round the part against the axes of
    /// Unity's world: in the editors these are the axes of the hangar, the frame the gizmo shows; in flight they are
    /// none the player sees (the gizmo then follows the root part), and the part jumps by up to half a step on every
    /// axis, the ones not dragged included. Here, as the editors round it in their frame: the offset from its
    /// parent's origin to the part's, to the step of the Move gizmo, and the Euler angles of its rotation, to the step
    /// of the Rotate gizmo; then the part is put at the rounded pose against its live parent. Its design pose is taken
    /// from its parent's saved pose and its live pose against that parent: the bend of the rest of the vessel does not
    /// go into it, and a part already on the grid of the design does not move.
    /// </summary>
    internal static class DesignFrameSnap
    {
        private static readonly MethodInfo OffsetSnapToGrid = AccessTools.Method(typeof(GizmoOffset), "SnapToGrid");
        private static readonly MethodInfo RotateSnapToGrid = AccessTools.Method(typeof(GizmoRotate), "SnapToGrid");
        private static readonly FieldInfo OffsetHost = AccessTools.Field(typeof(GizmoOffset), "host");
        private static readonly FieldInfo RotateHost = AccessTools.Field(typeof(GizmoRotate), "host");

        /// <summary>Patches the snapping of both gizmos; in the editors, and for a part without a parent, the stock one
        /// runs.</summary>
        /// <exception cref="MissingMemberException">A patched method or a field read is missing.</exception>
        public static void Install(Harmony harmony)
        {
            if (OffsetSnapToGrid == null || RotateSnapToGrid == null || OffsetHost == null || RotateHost == null)
            {
                throw new MissingMemberException("GizmoOffset or GizmoRotate: SnapToGrid or host");
            }
            harmony.Patch(OffsetSnapToGrid,
                prefix: new HarmonyMethod(typeof(DesignFrameSnap), nameof(OffsetSnapToGridPrefix)));
            harmony.Patch(RotateSnapToGrid,
                prefix: new HarmonyMethod(typeof(DesignFrameSnap), nameof(RotateSnapToGridPrefix)));
        }

        /// <summary>Rounds the offset of the part from its parent in the design frame, in place of the stock code.</summary>
        private static bool OffsetSnapToGridPrefix(GizmoOffset __instance)
        {
            Transform host = (Transform)OffsetHost.GetValue(__instance);
            Part part = EditedPart(host);
            if (part == null)
            {
                return true;
            }
            DesignPose(part, out Vector3 orgPos, out _);
            float step = __instance.SnapInterval;
            Vector3 offset = orgPos - part.parent.orgPos;
            Vector3 rounded = new Vector3(Round(offset.x, step), Round(offset.y, step), Round(offset.z, step));
            Vector3 local = Quaternion.Inverse(part.parent.orgRot) * rounded;
            Vector3 before = host.position;
            host.position = part.parent.partTransform.TransformPoint(local);
            // As the stock code does: the gizmo onto the part.
            __instance.transform.position = host.position;
            if (Log.IsDebugEnabled)
            {
                Log.Debug($"{part.partInfo.title} ({part.flightID}) snapped in the design frame: offset from its parent " +
                    $"{Format(offset)} to {Format(rounded)}, moved {(host.position - before).magnitude * 1000f:F1} mm");
            }
            return false;
        }

        /// <summary>Rounds the rotation of the part in the design frame, in place of the stock code.</summary>
        private static bool RotateSnapToGridPrefix(GizmoRotate __instance)
        {
            Transform host = (Transform)RotateHost.GetValue(__instance);
            Part part = EditedPart(host);
            if (part == null)
            {
                return true;
            }
            DesignPose(part, out _, out Quaternion orgRot);
            float step = __instance.SnapDegrees;
            Vector3 euler = orgRot.eulerAngles;
            Quaternion rounded = Quaternion.Euler(Round(euler.x, step), Round(euler.y, step), Round(euler.z, step));
            Quaternion relative = Normalized(Quaternion.Inverse(part.parent.orgRot) * rounded);
            Quaternion before = host.rotation;
            host.rotation = Normalized(part.parent.partTransform.rotation * relative);
            if (Log.IsDebugEnabled)
            {
                Log.Debug($"{part.partInfo.title} ({part.flightID}) snapped in the design frame: rotation " +
                    $"{Format(euler)} to {Format(rounded.eulerAngles)}, turned {AngleDegrees(before, host.rotation):F2} deg");
            }
            return false;
        }

        /// <summary>The part behind a gizmo's host in flight, with a parent and a vessel; else null (stock snapping).</summary>
        private static Part EditedPart(Transform host)
        {
            if (!HighLogic.LoadedSceneIsFlight || host == null)
            {
                return null;
            }
            Part part = host.GetComponent<Part>();
            if (part == null || part.parent == null || part.vessel == null || part.partTransform == null ||
                part.parent.partTransform == null)
            {
                return null;
            }
            return part;
        }

        /// <summary>
        /// The pose the save would keep for the part, taken from its parent's saved pose and its live pose against that
        /// parent (as Construction Drift takes it): relative to the root part, without the bend of the vessel.
        /// </summary>
        private static void DesignPose(Part part, out Vector3 orgPos, out Quaternion orgRot)
        {
            Transform own = part.partTransform;
            Transform parent = part.parent.partTransform;
            orgPos = part.parent.orgPos + part.parent.orgRot * parent.InverseTransformPoint(own.position);
            // Quaternion.Inverse is a conjugate: products of unnormalised quaternions drift towards NaN.
            orgRot = Normalized(part.parent.orgRot * Normalized(Quaternion.Inverse(parent.rotation) * own.rotation));
        }

        private static float Round(float value, float step)
        {
            return step > 0f ? Mathf.Round(value / step) * step : value;
        }

        private static Quaternion Normalized(Quaternion q)
        {
            float norm = Mathf.Sqrt(q.x * q.x + q.y * q.y + q.z * q.z + q.w * q.w);
            return norm > 0f ? new Quaternion(q.x / norm, q.y / norm, q.z / norm, q.w / norm) : Quaternion.identity;
        }

        // Quaternion.Angle answers 0 below 0.162 deg: the angle from the dot product instead.
        private static double AngleDegrees(Quaternion a, Quaternion b)
        {
            double dot = Math.Abs((double)a.x * b.x + (double)a.y * b.y + (double)a.z * b.z + (double)a.w * b.w);
            return 2.0 * Math.Acos(Math.Min(1.0, dot)) * 180.0 / Math.PI;
        }

        private static string Format(Vector3 v) => $"({v.x:F4}, {v.y:F4}, {v.z:F4})";
    }
}
