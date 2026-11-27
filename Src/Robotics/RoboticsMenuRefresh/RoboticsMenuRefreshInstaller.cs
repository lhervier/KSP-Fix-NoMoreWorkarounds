using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.robotics.roboticsmenurefresh
{
    /// <summary>
    /// Installs the fix when the settings turn it on, once, when KSP starts: from then on, the part action window of a hinge,
    /// rotation servo or rotor shows, as soon as the part has started in flight, the fields the game means it to show.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class RoboticsMenuRefreshInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.robotics.roboticsmenurefresh";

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
                RefreshMenuAtStart.Install(new Harmony(HarmonyId));
                Log.Info("Servo menu refresh installed");
            }
            catch (Exception e)
            {
                Log.Error("Could not install the servo menu refresh, a loaded servo can still show fields it does not " +
                    $"use, as without it: {e}");
            }
        }
    }
}
