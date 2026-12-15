using System;
using System.Collections.Generic;
using HarmonyLib;

namespace com.github.lhervier.ksp.nmw.docking.dockingsnap
{
    /// <summary>
    /// Keeps the autostruts of a vessel on their own side of a pair of ports docked in place and not aligned yet.
    ///
    /// Once docked, the two vessels are one: an autostrut to the heaviest part or to the root may go across the ports,
    /// born on the gap the capture left. It then holds the two sides where they stand, the joint between the ports
    /// cannot bring them together, and the alignment stalls; at its end, the autostrut built again lets them jump. While
    /// a pair aligns, a part whose anchor stands across its ports is given the anchor it would have had before the
    /// docking: the heaviest part of its side, the former root of its side, or for a grandparent the farthest parent on
    /// its side. Each side stays as stiff as it was before the docking, and only the joint between the ports holds the
    /// two together, as during the capture. Once the pair is aligned, its module cycles these parts, which go back to the
    /// game's anchors.
    /// </summary>
    internal static class AutoStrutAnchor
    {
        /// <summary>The per-tick cache of Part.GetMassivePart, private in the game: a second search in the same tick
        /// would start from the mass the first one found.</summary>
        private static readonly AccessTools.FieldRef<Part, Vessel> cacheVessel =
            AccessTools.FieldRefAccess<Part, Vessel>("autoStrutCacheVessel");

        /// <summary>Applies the patch. Throws when it cannot be applied.</summary>
        public static void Install(Harmony harmony)
        {
            var anchor = AccessTools.Method(typeof(Part), "GetAutoStrutAnchor");
            if (anchor == null)
            {
                throw new MissingMethodException("Part.GetAutoStrutAnchor not found");
            }
            harmony.Patch(anchor, postfix: new HarmonyMethod(typeof(AutoStrutAnchor), nameof(GetAutoStrutAnchorPostfix)));
        }

        private static void GetAutoStrutAnchorPostfix(Part __instance, ref Part __result, ref AttachNode nodeToParent,
            ref AttachNode nodeFromParent, ref bool srfAttached)
        {
            if (__result == null || !HighLogic.LoadedSceneIsFlight || __instance.vessel == null)
            {
                return;
            }
            try
            {
                List<ModuleDockingSnap> across = null;
                List<ModuleDockingSnap> pairs = Pairs(__instance.vessel);
                foreach (ModuleDockingSnap m in pairs)
                {
                    if (!m.SameSide(__instance, __result))
                    {
                        (across = across ?? new List<ModuleDockingSnap>()).Add(m);
                    }
                }
                if (across == null)
                {
                    return;
                }
                Part stock = __result;
                __result = OwnSideAnchor(__instance, pairs, ref nodeToParent, ref nodeFromParent, ref srfAttached);
                foreach (ModuleDockingSnap m in across)
                {
                    m.Replaced(__instance);
                }
                Log.Debug($"{__instance.partInfo.title} ({__instance.persistentId}), autostrut {__instance.autoStrutMode}: " +
                    $"anchor {Name(stock)} across ports aligning, {Name(__result)} instead");
            }
            catch (Exception e)
            {
                // The game's anchor, rather than no autostrut at all.
                Log.Error($"{__instance.partInfo.title} ({__instance.persistentId}): could not keep the autostrut on " +
                    $"its side of the ports: {e}");
            }
        }

        /// <summary>The driving modules of the pairs docked in place and not aligned yet on a vessel.</summary>
        private static List<ModuleDockingSnap> Pairs(Vessel v)
        {
            List<ModuleDockingSnap> pairs = new List<ModuleDockingSnap>();
            foreach (ModuleDockingSnap m in ModuleDockingSnap.Drivers)
            {
                if (m != null && m.vessel == v && m.active)
                {
                    pairs.Add(m);
                }
            }
            return pairs;
        }

        /// <summary>Whether a part stands on the same side as another of every pair aligning on their vessel.</summary>
        private static bool SameSide(List<ModuleDockingSnap> pairs, Part a, Part b)
        {
            foreach (ModuleDockingSnap m in pairs)
            {
                if (!m.SameSide(a, b))
                {
                    return false;
                }
            }
            return true;
        }

        /// <summary>
        /// The anchor the part would have had before the docking, on its side of every pair aligning, or null for no
        /// autostrut. The node arguments are those the game found for its own anchor; they are rewritten for the new
        /// one.
        /// </summary>
        private static Part OwnSideAnchor(Part p, List<ModuleDockingSnap> pairs, ref AttachNode nodeToParent,
            ref AttachNode nodeFromParent, ref bool srfAttached)
        {
            switch (p.autoStrutMode)
            {
                case Part.AutoStrutMode.Root:
                case Part.AutoStrutMode.ForceRoot:
                    Part root = FormerRoot(p, pairs);
                    if (root == p || (root != null && p.autoStrutExcludeParent && p.parent == root))
                    {
                        // As the game does for the root itself, and for a root excluded as the parent: no autostrut.
                        return null;
                    }
                    if (root != null && !FreePivotBetween(p, root))
                    {
                        // As the game's root anchor without a free pivot in between: the node to the parent it found
                        // stays, there is no node on a robotic part.
                        nodeFromParent = null;
                        return root;
                    }
                    // A side whose former root is gone or behind a robotic part: its heaviest part.
                    return Heaviest(p, pairs, ref nodeToParent, ref nodeFromParent, ref srfAttached);

                case Part.AutoStrutMode.Grandparent:
                case Part.AutoStrutMode.ForceGrandparent:
                    // Only the parts next to the ports have a grandparent across: the farthest parent on their side, the
                    // port, if it is not the part itself.
                    Part last = null;
                    Part up = p.parent;
                    for (int i = 0; i < 2 && up != null && SameSide(pairs, p, up); i++)
                    {
                        last = up;
                        up = up.parent;
                    }
                    nodeFromParent = null;
                    return last;

                default:
                    return Heaviest(p, pairs, ref nodeToParent, ref nodeFromParent, ref srfAttached);
            }
        }

        /// <summary>The heaviest part on the part's side, found by the game's own search with every part of the other
        /// sides excluded; null when there is none.</summary>
        private static Part Heaviest(Part p, List<ModuleDockingSnap> pairs, ref AttachNode nodeToParent,
            ref AttachNode nodeFromParent, ref bool srfAttached)
        {
            List<Part> excluded = new List<Part>();
            foreach (Part q in p.vessel.parts)
            {
                if (!SameSide(pairs, p, q))
                {
                    excluded.Add(q);
                }
            }
            if (p.autoStrutExcludeParent && p.parent != null)
            {
                excluded.Add(p.parent);
            }
            // The game's search of this tick found the part across: it must start again from nothing.
            cacheVessel(p) = null;
            // The search still walks through the other side, which it only excludes as an anchor: a robotic part there
            // may write the node on a robotic part (nodeFromParent), a limit kept to stay with the game's own search.
            Part found = p.GetMassivePart(p, out _, out AttachNode toParent, out AttachNode fromParent, out bool srf,
                excluded.ToArray());
            // The cache now holds the mass of this side only: the next search of the tick starts from nothing too.
            cacheVessel(p) = null;
            if (found == null || !SameSide(pairs, p, found))
            {
                return null;
            }
            nodeToParent = toParent;
            nodeFromParent = fromParent;
            srfAttached = srf;
            return found;
        }

        /// <summary>The root of the part's vessel before a docking in place, on the part's side of every pair aligning,
        /// maybe the part itself; null when none is known (a pair saved by an older version) or left.</summary>
        private static Part FormerRoot(Part p, List<ModuleDockingSnap> pairs)
        {
            foreach (ModuleDockingSnap m in pairs)
            {
                foreach (uint id in m.FormerRoots())
                {
                    if (id != 0 && FlightGlobals.PersistentLoadedPartIds.TryGetValue(id, out Part r) && r != null &&
                        r.vessel == p.vessel && SameSide(pairs, p, r))
                    {
                        return r;
                    }
                }
            }
            return null;
        }

        /// <summary>Whether a free pivot (an unlocked robotic part) stands on the hierarchy's path between two parts,
        /// the two ends excluded.</summary>
        private static bool FreePivotBetween(Part a, Part b)
        {
            HashSet<Part> up = new HashSet<Part>();
            for (Part q = a; q != null; q = q.parent)
            {
                up.Add(q);
            }
            Part common = b;
            while (common != null && !up.Contains(common))
            {
                common = common.parent;
            }
            foreach (Part end in new[] { a, b })
            {
                for (Part q = end; q != null && q != common; q = q.parent)
                {
                    if (q != a && q != b && q.HasFreePivot())
                    {
                        return true;
                    }
                }
            }
            return common != null && common != a && common != b && common.HasFreePivot();
        }

        private static string Name(Part p)
        {
            return p != null ? $"{p.partInfo.title} ({p.persistentId})" : "none";
        }
    }
}
