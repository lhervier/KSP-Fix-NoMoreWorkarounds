using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.wheels.endstopslide
{
    /// <summary>
    /// Installs the fix once, when KSP starts, when the settings turn it on: a bottomed suspension tells the tyres the weight its end-stop carries.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class EndStopSlideInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.wheels.endstopslide";

        private void Start()
        {
            Settings.Load();
            Log.Info($"enabled {EndStopSlide.Enabled}, log level {Log.Level}");
            if (!EndStopSlide.Enabled)
            {
                return;
            }
            try
            {
                EndStopSlide.Install(new Harmony(HarmonyId));
                Log.Info("EndStopSlide installed");
            }
            catch (Exception e)
            {
                Log.Error($"Could not install EndStopSlide, the tyres read the spring alone: {e}");
            }
        }
    }
}
