using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.ground.scatterdensity
{
    /// <summary>
    /// Installs the fix once, when KSP starts, when the settings turn it on: a terrain quad's scatter no longer depends
    /// on the quads built before it.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class ScatterDensityInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.ground.scatterdensity";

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
                ScatterDensityFix.Install(new Harmony(HarmonyId));
                Log.Info("Scatter density fix installed");
            }
            catch (Exception e)
            {
                // The patch was not applied: the scatter grows as on stock.
                Log.Error($"Could not install the scatter density fix, the scatter grows as on stock: {e}");
            }
        }
    }
}
