using System;
using System.Collections.Generic;
using System.Text;
using HarmonyLib;

namespace com.github.lhervier.ksp.nmw.ground.scatterdensity
{
    /// <summary>
    /// Grows a terrain quad's scatter (rocks, grass and trees) from that quad alone, whatever was built before it.
    ///
    /// Stock counts the scatter of a quad while it builds it: PQSLandControl.OnVertexBuild adds, for every vertex and
    /// every kind of scatter, the density of the land classes under it to one running total per kind, lcScatterList.
    /// PQSLandControl.OnQuadBuilt then gives the quad a holder of each kind whose total is positive, and sets that total
    /// back to zero. A land class can have a negative density, to keep a kind of scatter off it: Kerbin's beaches
    /// do, for its trees and its grass. A total left negative is never set back to zero: it is carried over to the next
    /// quads built, which pay it back out of their own scatter and grow none of that kind until it is paid. A craft that
    /// came close to a beach, then went on, finds trees and grass missing wherever the terrain is built next, until the
    /// game is loaded again: PQSLandControl.OnSetup starts the totals at zero.
    ///
    /// Here, once stock has used the totals of a quad, a negative one is set back to zero as well. A negative density
    /// still keeps its kind of scatter off the quad it is on, and off that quad alone.
    /// </summary>
    internal static class ScatterDensityFix
    {
        // Private field of PQSLandControl: the running total of each kind of scatter, in the order of its scatters.
        private static AccessTools.FieldRef<PQSLandControl, double[]> _totals;

        // Spheres already reported, so that this message appears once per body and per session.
        private static readonly HashSet<PQS> _announced = new HashSet<PQS>();

        /// <summary>Applies the patch. Throws when it cannot be applied: the scatter then grows as on stock.</summary>
        public static void Install(Harmony harmony)
        {
            _totals = AccessTools.FieldRefAccess<PQSLandControl, double[]>("lcScatterList");
            harmony.CreateClassProcessor(typeof(OnQuadBuiltPatch)).Patch();
        }

        /// <summary>
        /// Sets back to zero every negative total of a land control, once stock has given its quad the scatter of the
        /// positive ones. Leaves the totals as they are if anything fails.
        /// </summary>
        private static void DropDebts(PQSLandControl landControl, PQ quad)
        {
            try
            {
                double[] totals = _totals(landControl);
                if (totals == null)
                {
                    return;
                }
                StringBuilder dropped = null;
                for (int i = 0; i < totals.Length; i++)
                {
                    if (totals[i] >= 0.0)
                    {
                        continue;
                    }
                    if (Log.IsDebugEnabled || dropped == null)
                    {
                        dropped = dropped ?? new StringBuilder();
                        if (dropped.Length > 0)
                        {
                            dropped.Append(", ");
                        }
                        dropped.Append($"{ScatterName(landControl, i)} {totals[i]:0.000}");
                    }
                    totals[i] = 0.0;
                }
                if (dropped == null)
                {
                    return;
                }
                PQS sphere = landControl.sphere;
                if (sphere != null && _announced.Add(sphere))
                {
                    Log.Info($"{sphere.name}: a negative scatter density is no longer carried to the next quads"
                        + $" (first dropped: {dropped})");
                }
                if (Log.IsDebugEnabled)
                {
                    Log.Debug($"quad '{(quad != null ? quad.name : "?")}': negative scatter density dropped: {dropped}");
                }
            }
            catch (Exception e)
            {
                Log.Error($"Could not drop the negative scatter density left by quad '{(quad != null ? quad.name : "?")}': {e}");
            }
        }

        private static string ScatterName(PQSLandControl landControl, int index)
        {
            PQSLandControl.LandClassScatter[] scatters = landControl.scatters;
            return scatters != null && index < scatters.Length && scatters[index] != null
                ? scatters[index].scatterName : "#" + index;
        }

        [HarmonyPatch(typeof(PQSLandControl), nameof(PQSLandControl.OnQuadBuilt))]
        private static class OnQuadBuiltPatch
        {
            // After the stock method, which uses the positive totals and sets them back to zero.
            private static void Postfix(PQSLandControl __instance, PQ quad)
            {
                DropDebts(__instance, quad);
            }
        }
    }
}
