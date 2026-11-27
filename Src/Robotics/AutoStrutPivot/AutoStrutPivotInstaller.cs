using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.robotics.autostrutpivot
{
    /// <summary>
    /// Installs the fix when the settings turn it on, once, when KSP starts: from then on, no autostrut of an unlocked
    /// robotic part crosses that part's own pivot.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class AutoStrutPivotInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.robotics.autostrutpivot";

        private void Start()
        {
            Settings.Load();
            Log.Info($"enabled {Settings.Enabled}, log level {Log.Level}");
            if (!Settings.Enabled)
            {
                return;
            }
            try
            {
                AutoStrutPivot.Install(new Harmony(HarmonyId));
                Log.Info("Heaviest on own side fix installed");
            }
            catch (Exception e)
            {
                Log.Error("Could not install the heaviest on own side fix, the autostrut of a robotic part can still " +
                    $"cross its pivot and block it, as without it: {e}");
            }
        }
    }
}
