using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.wheels.phantomslide
{
    /// <summary>
    /// Installs the fix once, when KSP starts, when the settings turn it on: from then on, every tyre of a vessel in
    /// flight reads how fast its contact slides from how the physics really moved its wheel.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class PhantomSlideInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.wheels.phantomslide";

        private void Start()
        {
            Settings.Load();
            Log.Info($"enabled {PoseMotion.Enabled}, log level {Log.Level}");
            if (!PoseMotion.Enabled)
            {
                return;
            }
            try
            {
                PoseMotion.Install(new Harmony(HarmonyId));
                Log.Info("PhantomSlide installed");
            }
            catch (Exception e)
            {
                Log.Error($"Could not install PhantomSlide, tyres read their slide as in the game: {e}");
            }
        }
    }
}
