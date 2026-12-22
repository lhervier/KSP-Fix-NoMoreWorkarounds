using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.offrails.wheelclearance
{
    /// <summary>
    /// Installs the fix once, when KSP starts, when the settings turn it on: a vessel KSP puts back onto the ground
    /// stands on its tyres, not in the ground up to its wheels.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class WheelClearanceInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.offrails.wheelclearance";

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
                LowestTyre.Install(new Harmony(HarmonyId));
                Log.Info("Wheel clearance fix installed");
            }
            catch (Exception e)
            {
                Log.Error($"Could not install the wheel clearance fix, vessels are put onto the ground as stock does: {e}");
            }
        }
    }
}
