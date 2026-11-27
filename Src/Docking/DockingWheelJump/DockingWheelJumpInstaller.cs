using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.docking.dockingwheeljump
{
    /// <summary>
    /// Installs the fix when the settings turn it on, once, when KSP starts: from then on, the wheels the game rebuilds when two
    /// vessels dock or undock get their spring back at once, and a vessel standing on them no longer jumps.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class DockingWheelJumpInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.docking.dockingwheeljump";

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
                DockingWheelReset.Install(new Harmony(HarmonyId));
                Log.Info("Docking wheel reset installed");
            }
            catch (Exception e)
            {
                Log.Error($"Could not install the docking wheel reset, a docking makes landed vessels jump as in the game: {e}");
            }
        }
    }
}
