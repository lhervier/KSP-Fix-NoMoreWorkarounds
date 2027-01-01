using System;
using System.Reflection;
using HarmonyLib;

namespace com.github.lhervier.ksp.nmw.docking.lostundockbutton
{
    /// <summary>
    /// Finishes the game's hand-over from one pair of docking ports to another, when two vessels docked by several pairs have
    /// the first one undocked. The port that held the second pair's joint (Docked (same vessel)) docks the two vessels
    /// again through its pair, becomes docker or dockee, and asks the other port to become the opposite. That port is
    /// "Docked (dockee)" already, or "Ready" after a load, and its state machine ignores a request its state does not list:
    /// both ports end as dockees, with no Undock button, or the button comes with an exception at every frame.
    ///
    /// Right after the game docks the vessels again, the other port is given its partner back if it lost it, and the
    /// state it is about to be asked for. Nothing else is changed: neither a first docking, nor a load, nor two ports
    /// already left without a button.
    /// </summary>
    internal static class PairHandOver
    {
        private static readonly MethodInfo DockToVessel =
            AccessTools.DeclaredMethod(typeof(ModuleDockingNode), nameof(ModuleDockingNode.DockToVessel));

        /// <summary>Set by the game on both ports of a pair that takes over, never on a first docking.</summary>
        private static readonly AccessTools.FieldRef<ModuleDockingNode, bool> SameVesselUndockRedock =
            AccessTools.FieldRefAccess<ModuleDockingNode, bool>("sameVesselUndockRedock");

        /// <exception cref="MissingMemberException">The method the fix patches is missing from the game.</exception>
        public static void Install(Harmony harmony)
        {
            if (DockToVessel == null)
            {
                throw new MissingMemberException("ModuleDockingNode.DockToVessel");
            }
            harmony.Patch(DockToVessel,
                postfix: new HarmonyMethod(typeof(PairHandOver), nameof(DockToVesselPostfix)) { priority = Priority.Last });
        }

        /// <summary>The docker is the instance, the dockee the argument; the one that takes over has just entered its state,
        /// the other one is asked for its own once this method returns.</summary>
        private static void DockToVesselPostfix(ModuleDockingNode __instance, ModuleDockingNode node)
        {
            try
            {
                if (TakesOver(node, node.st_docked_dockee))
                {
                    Follow(__instance, node, __instance.on_capture_docker, __instance.st_docked_docker);
                }
                else if (TakesOver(__instance, __instance.st_docked_docker))
                {
                    Follow(node, __instance, node.on_capture_dockee, node.st_docked_dockee);
                }
            }
            catch (Exception e)
            {
                Log.Error($"Could not finish the hand-over between two pairs of docking ports: {e}");
            }
        }

        /// <summary>Whether a port has just left "Docked (same vessel)" for <paramref name="state"/>, to dock the two vessels
        /// again through its pair.</summary>
        private static bool TakesOver(ModuleDockingNode port, KFSMState state)
        {
            return SameVesselUndockRedock(port) && port.fsm.CurrentState == state &&
                port.fsm.LastState == port.st_docker_sameVessel;
        }

        /// <summary>Brings a port to the state its partner needs, through the game's own event, listed in its current state for
        /// that time only. The game's own request, which comes next, is then ignored.</summary>
        private static void Follow(ModuleDockingNode port, ModuleDockingNode partner, KFSMEvent request, KFSMState state)
        {
            KFSMState from = port.fsm.CurrentState;
            // A port loaded as "Ready" does not know its partner.
            bool lost = port.otherNode == null;
            port.otherNode = partner;
            if (from == state || from.IsValid(request))
            {
                // Already there, or able to answer the game by itself.
                if (lost)
                {
                    Log.Info($"{port.part.partInfo.title} ({port.part.persistentId}): from {from.name} to {state.name}, its " +
                        $"partner {partner.part.partInfo.title} ({partner.part.persistentId}) given back");
                }
                return;
            }
            from.AddEvent(request);
            try
            {
                port.fsm.RunEvent(request);
            }
            finally
            {
                from.StateEvents.Remove(request);
            }
            Log.Info($"{port.part.partInfo.title} ({port.part.persistentId}): from {from.name} to {state.name}, the vessels " +
                $"now held by this port and {partner.part.partInfo.title} ({partner.part.persistentId})");
        }
    }
}
