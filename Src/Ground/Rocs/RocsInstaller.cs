using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.ground.rocs
{
    /// <summary>
    /// Installs the fix once, when KSP starts, when the settings turn it on: Breaking Ground's surface features are drawn from the terrain quads they were built on.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class RocsInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.ground.rocs";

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
                RocFix.Install(new Harmony(HarmonyId));
                Log.Info("Surface features fix installed");
            }
            catch (Exception e)
            {
                // Whatever patch did get applied does nothing: the surface features are exactly where stock puts them.
                Log.Error($"Could not install the surface features fix, the surface features are left where stock places them: {e}");
            }
        }
    }
}
