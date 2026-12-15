using System;
using System.Collections.Generic;
using System.Reflection;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.construction.constructiondrift
{
    /// <summary>
    /// Keeps a part leaving EVA construction mode still until its joint to its parent exists. On stock, a part
    /// released after a move or a rotation (EVAConstructionModeEditor.ResetToPhysicalPart), or a part just attached
    /// (Part.Start, after Part.OnAttachFlight), gets a non-kinematic Rigidbody a frame before its attach joint: for one
    /// physics step, gravity acts on a part held by nothing, and the joint is then made where it fell (3.9 mm on
    /// Kerbin), below the pose the save keeps for it. Its Rigidbody is kept kinematic until the joint is made, then
    /// given back the state and the velocity the stock code gives it.
    /// </summary>
    internal static class HeldUntilJointed
    {
        private static readonly MethodInfo ResetToPhysicalPart =
            AccessTools.Method(typeof(EVAConstructionModeEditor), "ResetToPhysicalPart");
        private static readonly MethodInfo OnAttachFlight = AccessTools.Method(typeof(Part), nameof(Part.OnAttachFlight));
        private static readonly MethodInfo SetCollisionIgnores =
            AccessTools.Method(typeof(Part), nameof(Part.SetCollisionIgnores));
        private static readonly MethodInfo CreateAttachJoint =
            AccessTools.Method(typeof(Part), nameof(Part.CreateAttachJoint));

        // The parts leaving EVA construction mode whose attach joint is not made yet.
        private static readonly HashSet<Part> Waiting = new HashSet<Part>();

        /// <summary>
        /// Patches the release of an edited part and the attachment of a part in EVA construction mode, which list the
        /// part; the setting up of its Rigidbody, which holds a listed part; and the making of its attach joint, which
        /// lets it go.
        /// </summary>
        /// <exception cref="MissingMemberException">A patched method is missing.</exception>
        public static void Install(Harmony harmony)
        {
            if (ResetToPhysicalPart == null || OnAttachFlight == null || SetCollisionIgnores == null ||
                CreateAttachJoint == null)
            {
                throw new MissingMemberException("EVAConstructionModeEditor.ResetToPhysicalPart, " +
                    "Part.OnAttachFlight, Part.SetCollisionIgnores or Part.CreateAttachJoint");
            }
            harmony.Patch(ResetToPhysicalPart,
                prefix: new HarmonyMethod(typeof(HeldUntilJointed), nameof(ResetToPhysicalPartPrefix)));
            harmony.Patch(OnAttachFlight,
                postfix: new HarmonyMethod(typeof(HeldUntilJointed), nameof(OnAttachFlightPostfix)));
            harmony.Patch(SetCollisionIgnores,
                postfix: new HarmonyMethod(typeof(HeldUntilJointed), nameof(SetCollisionIgnoresPostfix)));
            harmony.Patch(CreateAttachJoint,
                prefix: new HarmonyMethod(typeof(HeldUntilJointed), nameof(CreateAttachJointPrefix)));
            GameEvents.onGameSceneLoadRequested.Add(scene => Waiting.Clear());
        }

        /// <summary>
        /// The edited part is being released: listed before the coroutine makes it physical (its first step runs
        /// inside StartCoroutine, after this method has returned it).
        /// </summary>
        private static void ResetToPhysicalPartPrefix(Part p)
        {
            Wait(p, "released");
        }

        /// <summary>The part has just been attached: listed before its Part.Start makes its Rigidbody.</summary>
        private static void OnAttachFlightPostfix(Part __instance, Part parent)
        {
            if (__instance.parent == parent)
            {
                Wait(__instance, "attached");
            }
        }

        private static void Wait(Part part, string what)
        {
            if (part == null)
            {
                return;
            }
            Waiting.RemoveWhere(p => p == null);
            Waiting.Add(part);
            if (Log.IsTraceEnabled)
            {
                Log.Trace($"{part.partInfo.title} ({part.flightID}) {what}: held until its joint is made");
            }
        }

        /// <summary>
        /// Called by Part.PromoteToPhysicalPart (release) and Part.Start (attachment) right after they set up the
        /// part's Rigidbody, non-kinematic, a frame before its joint: a listed part is made kinematic.
        /// </summary>
        private static void SetCollisionIgnoresPostfix(Part __instance)
        {
            if (!Waiting.Contains(__instance))
            {
                return;
            }
            Rigidbody rb = __instance.rb;
            if (rb == null || rb.isKinematic || __instance.attachJoint != null)
            {
                return;
            }
            rb.isKinematic = true;
            if (Log.IsDebugEnabled)
            {
                Log.Debug($"{__instance.partInfo.title} ({__instance.flightID}) held still until its joint is made");
            }
        }

        /// <summary>
        /// The attach joint of a listed part is about to be made: its Rigidbody gets back the state the stock code
        /// gives it (kinematic only while its vessel is packed) and the velocity of its parent, as
        /// Part.PromoteToPhysicalPart gives it.
        /// </summary>
        private static void CreateAttachJointPrefix(Part __instance)
        {
            if (!Waiting.Remove(__instance))
            {
                return;
            }
            Rigidbody rb = __instance.rb;
            if (rb == null)
            {
                return;
            }
            rb.isKinematic = __instance.packed;
            Rigidbody parentRb = __instance.parent != null ? __instance.parent.Rigidbody : null;
            if (!rb.isKinematic && parentRb != null)
            {
                rb.velocity = parentRb.velocity;
                rb.angularVelocity = parentRb.angularVelocity;
            }
        }
    }
}
