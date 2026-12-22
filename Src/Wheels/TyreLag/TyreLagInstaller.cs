using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.wheels.tyrelag
{
    /// <summary>
    /// Installs the fix once, when KSP starts, when the settings turn it on: from then on, every tyre answers a slide as
    /// fast as the stock wheels do, the LT-05 leg's included.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class TyreLagInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.wheels.tyrelag";

        private void Start()
        {
            Settings.Load();
            Log.Info($"enabled {TyreResponse.Enabled}, log level {Log.Level}");
            if (!TyreResponse.Enabled)
            {
                return;
            }
            try
            {
                TyreResponse.Install(new Harmony(HarmonyId));
                Log.Info("TyreLag installed");
            }
            catch (Exception e)
            {
                Log.Error($"Could not install TyreLag, tyres answer as late as in the game: {e}");
            }
        }
    }
}
