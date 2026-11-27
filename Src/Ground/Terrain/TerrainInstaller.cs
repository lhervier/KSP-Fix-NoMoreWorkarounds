using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.ground.terrain
{
    /// <summary>
    /// Installs the fix once, when KSP starts, when the settings turn it on: the terrain is placed in double precision, the same way at every load.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class TerrainInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.ground.terrain";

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
                TerrainFix.Install(new Harmony(HarmonyId));
                Log.Info("Terrain fix installed");
            }
            catch (Exception e)
            {
                // Whatever patch did get applied does nothing: the terrain is exactly stock.
                Log.Error($"Could not install the terrain fix, the terrain is left as stock builds it: {e}");
            }
        }
    }
}
