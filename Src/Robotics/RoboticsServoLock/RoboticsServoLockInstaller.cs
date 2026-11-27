using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.robotics.roboticsservolock
{
    /// <summary>
    /// Installs the fix when the settings turn it on, once, when KSP starts: from then on, a robotic part turning about its
    /// X axis reads its angle from its rotation (see <see cref="ExactAngle"/>).
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class RoboticsServoLockInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.robotics.roboticsservolock";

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
                ExactAngle.Install(new Harmony(HarmonyId));
                Log.Info("Exact angle fix installed");
            }
            catch (Exception e)
            {
                Log.Error("Could not install the exact angle fix, a still hinge near 90 degrees can still refuse to " +
                    $"lock, as without it: {e}");
            }
        }
    }
}
