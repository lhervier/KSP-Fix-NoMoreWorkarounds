using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.docking.lostundockbutton
{
    /// <summary>
    /// Installs the fix when the settings turn it on, once, when KSP starts: from then on, two vessels docked by several
    /// pairs of ports can still be undocked once the first pair is.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class LostUndockButtonInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.docking.lostundockbutton";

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
                PairHandOver.Install(new Harmony(HarmonyId));
                Log.Info("Hand-over between pairs of docking ports installed");
            }
            catch (Exception e)
            {
                Log.Error("Could not install the hand-over between pairs of docking ports, two vessels docked by several " +
                    $"pairs can lose their Undock button as in the game: {e}");
            }
        }
    }
}
