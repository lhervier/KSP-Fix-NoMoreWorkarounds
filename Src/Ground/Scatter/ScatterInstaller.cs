using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.ground.scatter
{
    /// <summary>
    /// Installs the fix once, when KSP starts, when the settings turn it on: the terrain scatter (rocks, grass and trees) is drawn from the terrain quads it was built on.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class ScatterInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.ground.scatter";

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
                if (ScatterFix.Install(new Harmony(HarmonyId)))
                {
                    Log.Info("Scatter fix installed");
                }
                else
                {
                    Log.Warning("Scatter fix not installed: Rock Precision Fix is installed, and does the same."
                        + " Remove Rock Precision Fix to use this mod's scatter fix instead");
                }
            }
            catch (Exception e)
            {
                // Whatever patch did get applied does nothing: the scatter is exactly where stock puts it.
                Log.Error($"Could not install the scatter fix, the scatter is left where stock places it: {e}");
            }
        }
    }
}
