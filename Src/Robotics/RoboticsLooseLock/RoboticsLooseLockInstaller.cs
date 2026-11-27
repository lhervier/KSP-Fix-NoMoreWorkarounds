using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.robotics.roboticslooselock
{
    /// <summary>
    /// Installs the fix when the settings turn it on, once, when KSP starts: from then on, a robotic part whose motor drive was
    /// zeroed during on-rails time warp gets it back as soon as that warp is over.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class RoboticsLooseLockInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.robotics.roboticslooselock";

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
                RestoreDriveAfterWarp.Install(new Harmony(HarmonyId));
                Log.Info("Restore drive after warp fix installed");
            }
            catch (Exception e)
            {
                Log.Error("Could not install the restore drive after warp fix, a locked robotic part can still go " +
                    $"limp after on-rails time warp, as without it: {e}");
            }
        }
    }
}
