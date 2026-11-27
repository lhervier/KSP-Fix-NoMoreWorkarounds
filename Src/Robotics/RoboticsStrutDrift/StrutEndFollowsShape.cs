using System;
using System.Reflection;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.robotics.roboticsstrutdrift
{
    /// <summary>
    /// Saves the end of a strut or fuel line (a CompoundPart) where it meets its target in the vessel's saved shape.
    /// A CompoundPart saves its end in its own frame (pos, rot, dir) and never updates it in flight. When the vessel
    /// loads, still packed, CompoundPart.UpdateWorldValues turns that end into an anchor on the target, from the poses
    /// the parts get from their orgPos/orgRot, and CModuleStrut builds its joint from them. KSP Community Fixes
    /// RoboticsDrift keeps orgPos/orgRot up to date with the robotic parts, load bending included: the saved end then
    /// no longer meets the anchor, the strut hooks a little further on each load, and the gap grows.
    /// </summary>
    internal static class StrutEndFollowsShape
    {
        private static readonly MethodInfo OnSave =
            AccessTools.DeclaredMethod(typeof(CompoundPart), nameof(CompoundPart.OnSave), new[] { typeof(ConfigNode) });

        private static readonly AccessTools.FieldRef<CompoundPart, Vector3> AnchorPosition =
            AccessTools.FieldRefAccess<CompoundPart, Vector3>("wTgtPos");

        private static readonly AccessTools.FieldRef<CompoundPart, Quaternion> AnchorRotation =
            AccessTools.FieldRefAccess<CompoundPart, Quaternion>("wTgtRot");

        /// <summary>Below this shift of the saved end, in metres, nothing is logged.</summary>
        private const float LoggedShift = 1e-4f;

        /// <summary>Patches the save of compound parts.</summary>
        /// <exception cref="MissingMemberException">CompoundPart does not have the method or fields used.</exception>
        public static void Install(Harmony harmony)
        {
            if (OnSave == null)
            {
                throw new MissingMemberException("CompoundPart.OnSave(ConfigNode)");
            }
            harmony.Patch(OnSave, postfix: new HarmonyMethod(typeof(StrutEndFollowsShape), nameof(OnSavePostfix)));
        }

        /// <summary>
        /// In flight, for an attached compound part, rewrites the saved end (pos, rot, dir) so that, placed at the
        /// saved poses of the compound part and its target, it falls on the anchor the compound part holds on its
        /// target. The live compound part is left untouched.
        /// </summary>
        private static void OnSavePostfix(CompoundPart __instance, ConfigNode node)
        {
            try
            {
                Rewrite(__instance, node);
            }
            catch (Exception e)
            {
                Log.Error($"Could not save the end of {__instance?.partInfo?.name} where it meets its target, saved " +
                    $"as without the fix: {e}");
            }
        }

        private static void Rewrite(CompoundPart part, ConfigNode node)
        {
            if (!HighLogic.LoadedSceneIsFlight || node == null || part.attachState != CompoundPart.AttachState.Attached)
            {
                return;
            }
            Part target = part.target;
            Vessel vessel = part.vessel;
            if (target == null || vessel == null || !vessel.loaded || target.vessel != vessel)
            {
                return;
            }

            // Saved poses: where each part is placed when the vessel loads (Vessel.SetPosition / SetRotation), up to
            // the vessel's own position and rotation, which cancel out here.
            Matrix4x4 partPose = Matrix4x4.TRS(part.orgPos, part.orgRot, part.transform.lossyScale);
            Matrix4x4 targetPose = Matrix4x4.TRS(target.orgPos, target.orgRot, target.transform.lossyScale);

            Vector3 end = partPose.inverse.MultiplyPoint3x4(targetPose.MultiplyPoint3x4(AnchorPosition(part)));
            Quaternion endRotation = Quaternion.Inverse(part.orgRot) * target.orgRot * AnchorRotation(part);

            node.SetValue("pos", KSPUtil.WriteVector(end));
            node.SetValue("rot", KSPUtil.WriteQuaternion(endRotation));
            node.SetValue("dir", KSPUtil.WriteVector(end.normalized));

            if (Log.IsDebugEnabled)
            {
                float shift = (end - part.targetPosition).magnitude;
                if (shift >= LoggedShift)
                {
                    Log.Debug($"End of {part.partInfo?.name} ({part.persistentId}) on {target.partInfo?.name} " +
                        $"({target.persistentId}) of {vessel.vesselName} saved {shift * 1000f:F1} mm from where it " +
                        "would have been");
                }
            }
        }
    }
}
