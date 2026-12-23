using System;
using System.Collections.Generic;
using System.Globalization;
using System.Reflection;
using CompoundParts;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.robotics.roboticsstrutdrift
{
    /// <summary>
    /// Keeps the rest shape of a strut's joint from one load to the next. CModuleStrut.OnTargetSet builds the joint
    /// once, when the vessel loads, and a ConfigurableJoint rests at the relative pose its two bodies have at that
    /// instant: the shape the vessel was saved with. A strut closing a loop of robotic parts holds tension when the
    /// game is saved; rebuilt without it on the bent saved shape, it lets the servos move the loop to a new shape,
    /// which the next save keeps, and so on. This remembers the relative pose of the two parts the joint joins when
    /// the joint was first built, saves it with the strut, and builds the joint on it at each load.
    /// </summary>
    internal static class StrutKeepsRestShape
    {
        private const string RootKey = "rsdRestRoot";
        private const string TargetKey = "rsdRestTarget";
        private const string PositionKey = "rsdRestPos";
        private const string RotationKey = "rsdRestRot";

        /// <summary>The pose of the joint's target part in its root part's frame, when the joint rests.</summary>
        private sealed class RestShape
        {
            public uint RootId;
            public uint TargetId;
            public Vector3 Position;
            public Quaternion Rotation;
        }

        /// <summary>Where a target part was before it was put on the rest shape for the joint to be built.</summary>
        private struct HeldPose
        {
            public Part Target;
            public Vector3 Position;
            public Quaternion Rotation;
        }

        // Rest shapes read from the save, then the one each live strut's joint was built on. A strut leaves them when it
        // is destroyed: it would keep its vessel in memory, and every vessel of its scene with it. A
        // ConditionalWeakTable would not do: its keys are not weak in the Mono of KSP.
        private static readonly Dictionary<CompoundPart, RestShape> Loaded = new Dictionary<CompoundPart, RestShape>();
        private static readonly Dictionary<CompoundPart, RestShape> Built = new Dictionary<CompoundPart, RestShape>();

        private static readonly MethodInfo OnLoad =
            AccessTools.DeclaredMethod(typeof(CompoundPart), nameof(CompoundPart.OnLoad), new[] { typeof(ConfigNode) });
        private static readonly MethodInfo OnSave =
            AccessTools.DeclaredMethod(typeof(CompoundPart), nameof(CompoundPart.OnSave), new[] { typeof(ConfigNode) });
        private static readonly MethodInfo OnTargetSet =
            AccessTools.DeclaredMethod(typeof(CModuleStrut), nameof(CModuleStrut.OnTargetSet), new[] { typeof(Part) });

        /// <summary>Patches the load, the save and the joint building of struts.</summary>
        /// <exception cref="MissingMemberException">A patched method does not exist.</exception>
        public static void Install(Harmony harmony)
        {
            if (OnLoad == null)
            {
                throw new MissingMemberException("CompoundPart.OnLoad(ConfigNode)");
            }
            if (OnSave == null)
            {
                throw new MissingMemberException("CompoundPart.OnSave(ConfigNode)");
            }
            if (OnTargetSet == null)
            {
                throw new MissingMemberException("CModuleStrut.OnTargetSet(Part)");
            }
            harmony.Patch(OnLoad, postfix: new HarmonyMethod(typeof(StrutKeepsRestShape), nameof(OnLoadPostfix)));
            harmony.Patch(OnSave, postfix: new HarmonyMethod(typeof(StrutKeepsRestShape), nameof(OnSavePostfix)));
            harmony.Patch(OnTargetSet,
                prefix: new HarmonyMethod(typeof(StrutKeepsRestShape), nameof(OnTargetSetPrefix)),
                postfix: new HarmonyMethod(typeof(StrutKeepsRestShape), nameof(OnTargetSetPostfix)));
            // Not at the scene change: a strut can still be saved between the request and its destruction.
            GameEvents.onPartDestroyed.Add(part => Forget(part as CompoundPart));
        }

        /// <summary>Forgets the rest shapes of a strut that is being destroyed; nothing for null.</summary>
        private static void Forget(CompoundPart strut)
        {
            // The reference, not Unity's ==, which may already take a part being destroyed for null.
            if (ReferenceEquals(strut, null))
            {
                return;
            }
            Loaded.Remove(strut);
            Built.Remove(strut);
        }

        /// <summary>Reads the rest shape the strut was saved with, if any.</summary>
        private static void OnLoadPostfix(CompoundPart __instance, ConfigNode node)
        {
            try
            {
                if (node == null || !node.HasValue(PositionKey))
                {
                    return;
                }
                RestShape shape = new RestShape
                {
                    RootId = uint.Parse(node.GetValue(RootKey), CultureInfo.InvariantCulture),
                    TargetId = uint.Parse(node.GetValue(TargetKey), CultureInfo.InvariantCulture),
                    Position = KSPUtil.ParseVector3(node.GetValue(PositionKey)),
                    Rotation = KSPUtil.ParseQuaternion(node.GetValue(RotationKey))
                };
                Loaded[__instance] = shape;
            }
            catch (Exception e)
            {
                Log.Warning($"Could not read the rest shape saved with {__instance?.partInfo?.name}, its joint will " +
                    $"rest on the shape it loads with, as without the fix: {e.Message}");
            }
        }

        /// <summary>Saves, in flight, the rest shape the strut's joint was built on.</summary>
        private static void OnSavePostfix(CompoundPart __instance, ConfigNode node)
        {
            if (!HighLogic.LoadedSceneIsFlight || node == null)
            {
                return;
            }
            RestShape shape;
            if (!Built.TryGetValue(__instance, out shape))
            {
                return;
            }
            node.SetValue(RootKey, shape.RootId.ToString(CultureInfo.InvariantCulture), true);
            node.SetValue(TargetKey, shape.TargetId.ToString(CultureInfo.InvariantCulture), true);
            node.SetValue(PositionKey, KSPUtil.WriteVector(shape.Position), true);
            node.SetValue(RotationKey, KSPUtil.WriteQuaternion(shape.Rotation), true);
        }

        /// <summary>
        /// Before the joint is built, puts its target part on the saved rest shape relative to its root part, when
        /// the strut was saved with one for these two parts.
        /// </summary>
        private static void OnTargetSetPrefix(CModuleStrut __instance, Part target, out HeldPose __state)
        {
            __state = default(HeldPose);
            try
            {
                Part root;
                Part jointTarget;
                CompoundPart strut;
                if (!JointParts(__instance, target, out strut, out root, out jointTarget))
                {
                    return;
                }
                RestShape shape;
                if (!Loaded.TryGetValue(strut, out shape) || shape.RootId != root.persistentId ||
                    shape.TargetId != jointTarget.persistentId)
                {
                    return;
                }
                Transform t = jointTarget.transform;
                __state = new HeldPose { Target = jointTarget, Position = t.position, Rotation = t.rotation };
                Transform r = root.transform;
                Vector3 restPosition = r.position + r.rotation * shape.Position;
                Quaternion restRotation = r.rotation * shape.Rotation;
                if (Log.IsDebugEnabled)
                {
                    Log.Debug($"Joint of {strut.partInfo?.name} ({strut.persistentId}) from {root.partInfo?.name} to " +
                        $"{jointTarget.partInfo?.name} built on its rest shape; the target was " +
                        $"{(t.position - restPosition).magnitude * 1000f:F1} mm and " +
                        $"{Quaternion.Angle(t.rotation, restRotation):F3}° away from it");
                }
                MoveTo(jointTarget, restPosition, restRotation);
            }
            catch (Exception e)
            {
                Log.Error($"Could not build the joint of a strut on its rest shape, built as without the fix: {e}");
                if (__state.Target != null)
                {
                    MoveTo(__state.Target, __state.Position, __state.Rotation);
                    __state = default(HeldPose);
                }
            }
        }

        /// <summary>
        /// After the joint is built, puts the target part back, and remembers the rest shape the joint was built on:
        /// the saved one, or, for a strut saved without one, the shape the parts had.
        /// </summary>
        private static void OnTargetSetPostfix(CModuleStrut __instance, Part target, HeldPose __state)
        {
            try
            {
                Part root;
                Part jointTarget;
                CompoundPart strut;
                if (!JointParts(__instance, target, out strut, out root, out jointTarget))
                {
                    return;
                }
                Transform r = root.transform;
                Transform t = jointTarget.transform;
                RestShape shape = new RestShape
                {
                    RootId = root.persistentId,
                    TargetId = jointTarget.persistentId,
                    Position = Quaternion.Inverse(r.rotation) * (t.position - r.position),
                    Rotation = Quaternion.Inverse(r.rotation) * t.rotation
                };
                Built[strut] = shape;
            }
            finally
            {
                if (__state.Target != null)
                {
                    MoveTo(__state.Target, __state.Position, __state.Rotation);
                }
            }
        }

        /// <summary>
        /// The two parts CModuleStrut.OnTargetSet joins, as it finds them, when it builds a joint: in flight, two
        /// different parts with rigidbodies.
        /// </summary>
        private static bool JointParts(CModuleStrut module, Part target, out CompoundPart strut, out Part root,
            out Part jointTarget)
        {
            strut = module.part as CompoundPart;
            root = null;
            jointTarget = null;
            if (!HighLogic.LoadedSceneIsFlight || strut == null || target == null)
            {
                return false;
            }
            Rigidbody rootBody = strut.Rigidbody;
            Rigidbody targetBody = target.Rigidbody;
            if (rootBody == null || targetBody == null)
            {
                return false;
            }
            root = rootBody.GetComponent<Part>();
            jointTarget = targetBody.GetComponent<Part>();
            return root != null && jointTarget != null && root != jointTarget && jointTarget.rb != null;
        }

        // Puts a part's transform and rigidbody at a pose, and lets the physics engine know at once.
        private static void MoveTo(Part part, Vector3 position, Quaternion rotation)
        {
            part.transform.SetPositionAndRotation(position, rotation);
            part.rb.position = position;
            part.rb.rotation = rotation;
            Physics.SyncTransforms();
        }
    }
}
