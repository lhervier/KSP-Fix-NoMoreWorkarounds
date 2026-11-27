using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.ui.brakesbutton
{
    /// <summary>
    /// Installs the fix when the settings turn it on, once, when KSP starts: from then on, in flight, a click on the
    /// brakes, lights or gear button reaches the button wherever the button shows, and no longer the
    /// altimeter's frame drawn over it.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class BrakesButtonInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.ui.brakesbutton";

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
                AltimeterFrameFilter.Install(new Harmony(HarmonyId));
                Log.Info("Altimeter frame fix installed");
            }
            catch (Exception e)
            {
                Log.Error($"Could not install the altimeter frame fix, the frame takes clicks as on stock: {e}");
            }
        }
    }
}
