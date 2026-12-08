using System;
using System.Reflection;
using HarmonyLib;

namespace com.github.lhervier.ksp.nmw.compat.realsolarsystemcompat
{
    /// <summary>
    /// Turns off Real Solar System's runway fix, which the Statics fix makes useless.
    ///
    /// Real Solar System ships RSSRunwayFix, an addon started in every flight scene that works around the
    /// runway of the KSC moving under a craft. It turns off the colliders of the runway's sections once they
    /// are loaded, leaving the one collider of the whole runway; and while the active craft is landed on the
    /// runway, it raises the distance at which KSP moves the floating origin back onto the craft to 2,700 m,
    /// and keeps the origin from moving at all. That distance stays raised once the craft has left the
    /// runway, until it changes situation, goes on rails or is switched from. With the Statics fix, the
    /// runway is placed in double precision: it no longer moves when the origin does, and its sections no
    /// longer step against one another.
    ///
    /// The change this patch stands for, in RealSolarSystem.RSSRunwayFix.Start(), returns at its top: the
    /// addon then subscribes to no event, turns no collider off, and never touches the floating origin. Its
    /// Awake still runs, so that its Instance, which Real Solar System's window reads, stays set. Installed
    /// only when the Statics fix is on and active: without it, the runway fix runs as unpatched.
    /// </summary>
    internal static class RealSolarSystemCompat
    {
        private const string RunwayFixTypeName = "RealSolarSystem.RSSRunwayFix";

        /// <summary>
        /// Applies the patch when Real Solar System is installed and <paramref name="enabled"/>. The Statics fix
        /// works with the runway fix on as well, so nothing here turns it off: a patch that cannot be applied
        /// leaves the runway fix running, and says so.
        /// </summary>
        public static void Install(Harmony harmony, bool enabled)
        {
            if (AccessTools.TypeByName(RunwayFixTypeName) == null)
            {
                return;
            }
            if (!enabled)
            {
                Log.Info("Real Solar System: its patch is turned off in the settings, its runway fix runs: the"
                    + " floating origin does not move while a craft rolls on the runway of the KSC");
                return;
            }
            try
            {
                harmony.CreateClassProcessor(typeof(StartPatch)).Patch();
            }
            catch (Exception e)
            {
                Log.Warning($"Real Solar System: could not turn its runway fix off, it runs: {e.Message}");
                return;
            }
            Log.Info("Real Solar System: its runway fix turned off, the statics fix places the runway");
        }

        [HarmonyPatch]
        private static class StartPatch
        {
            private static MethodBase TargetMethod()
            {
                // Null, and the patch fails, if Real Solar System no longer has it.
                return AccessTools.Method(AccessTools.TypeByName(RunwayFixTypeName), "Start", Type.EmptyTypes);
            }

            /// <summary>Skips the whole of Start.</summary>
            private static bool Prefix()
            {
                return false;
            }
        }
    }
}
