using System;
using System.Reflection;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.construction.constructionairwalk
{
    /// <summary>
    /// Counts a kerbal's contact with a collider once, however many times Unity reports it as a new one.
    /// <para>
    /// Part.currentCollisions counts, per collider touched, the OnCollisionEnter received minus the OnCollisionExit,
    /// and Part.OnCollisionExit only recomputes vessel.Landed once that count is down to zero. A kerbal's part gets
    /// each exit twice (from Unity and from KerbalEVA.OnCollisionExit), but each enter once.
    /// </para>
    /// <para>
    /// In EVA construction mode, with the Place tool, holding a part gives each physicsless part in flight a
    /// Rigidbody of its own, and releasing it destroys that Rigidbody (Part.OnCurrentMousePartChanged). Each time,
    /// the collider of the part changes body, and Unity reports a new enter to a kerbal standing on it, without the
    /// exit of the old contact. The count goes up by one; when the kerbal leaves, the two exits no longer bring it
    /// to zero, Landed is never recomputed and stays true: KerbalEVA.SurfaceContact only reads it, so the kerbal
    /// walks on thin air, and the jetpack no longer takes off.
    /// </para>
    /// <para>
    /// Only EVA kerbals are clamped: a vessel part gets each exit once, and two of its colliders touching the same
    /// collider rightly count two. A kerbal's count is at most one after an enter; since each exit removes two, a
    /// count of two already ended at the first exit on stock.
    /// </para>
    /// </summary>
    internal static class KerbalContactsCountedOnce
    {
        private static readonly MethodInfo OnCollisionEnter =
            AccessTools.Method(typeof(Part), nameof(Part.OnCollisionEnter));

        /// <summary>Patches the contact count of a part entering a collision.</summary>
        /// <exception cref="MissingMemberException">Part does not have the method patched.</exception>
        public static void Install(Harmony harmony)
        {
            if (OnCollisionEnter == null)
            {
                throw new MissingMemberException("Part.OnCollisionEnter");
            }
            harmony.Patch(OnCollisionEnter,
                postfix: new HarmonyMethod(typeof(KerbalContactsCountedOnce), nameof(OnCollisionEnterPostfix)));
        }

        /// <summary>Brings a kerbal's count of the collider just entered back to one.</summary>
        private static void OnCollisionEnterPostfix(Part __instance, Collision c)
        {
            Vessel vessel = __instance.vessel;
            if (vessel == null || !vessel.isEVA)
            {
                return;
            }
            Collider collider = c.collider;
            if (collider == null || !__instance.currentCollisions.TryGetValue(collider, out int count) || count <= 1)
            {
                return;
            }
            __instance.currentCollisions[collider] = 1;
            if (Log.IsDebugEnabled)
            {
                Part touched = FlightGlobals.GetPartUpwardsCached(collider.gameObject);
                string what = touched != null ? $"{touched.partInfo?.name} ({touched.persistentId})" : collider.name;
                Log.Debug($"{vessel.vesselName}: contact with {collider.name} of {what} counted once, " +
                    $"not {count}");
            }
        }
    }
}
