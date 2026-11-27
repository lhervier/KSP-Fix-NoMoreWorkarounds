using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.stockworkarounds.lonepartmass
{
    /// <summary>
    /// Installs the fix once, when KSP starts, when the settings turn it on: a part lying alone on the ground settles with its own mass.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class LonePartMassInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.stockworkarounds.lonepartmass";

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
                LonePartMassFix.Install(new Harmony(HarmonyId));
                Log.Info("Lone part mass fix installed");
            }
            catch (Exception e)
            {
                // The patch is not in place: parts lying alone are made heavier as stock makes them.
                Log.Error($"Could not install the lone part mass fix, parts lying alone are made heavier as stock makes them: {e}");
            }
        }
    }
}
