using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.construction.constructiontoolbar
{
    /// <summary>
    /// Installs the patches the settings turn on, once, when KSP starts, when the fix is enabled: from then on, the closed warp-to-morning
    /// drawer below the time display no longer takes the pointer over the EVA construction tools, and the
    /// construction mode's block moves down below the time display when the next alarm shows.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class ConstructionToolbarInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.construction.constructiontoolbar";

        private void Start()
        {
            Settings.Load();
            Log.Info($"enabled {Settings.Enabled}, " +
                $"closedDrawerLetsPointerThrough {Settings.ClosedDrawerLetsPointerThrough}, " +
                $"constructionModeBelowAlarm {Settings.ConstructionModeBelowAlarm}, log level {Log.Level}");
            if (!Settings.Enabled)
            {
                return;
            }
            Harmony harmony = new Harmony(HarmonyId);
            if (Settings.ClosedDrawerLetsPointerThrough)
            {
                try
                {
                    ClosedDrawerFilter.Install(harmony);
                    Log.Info("Closed drawer fix installed");
                }
                catch (Exception e)
                {
                    Log.Error($"Could not install the closed drawer fix, the drawer takes the pointer as on stock: {e}");
                }
            }
            if (Settings.ConstructionModeBelowAlarm)
            {
                try
                {
                    ConstructionBelowAlarm.Install(harmony);
                    Log.Info("Construction mode below alarm fix installed");
                }
                catch (Exception e)
                {
                    Log.Error("Could not install the construction mode below alarm fix, the time display covers the " +
                        $"construction mode's block as on stock when the next alarm shows: {e}");
                }
            }
        }
    }
}
