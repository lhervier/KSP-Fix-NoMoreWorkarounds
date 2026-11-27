using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.robotics.roboticstravelsnap
{
    /// <summary>
    /// Installs the fix when the settings turn it on, once, when KSP starts: from then on, a piston, hinge or rotation servo
    /// saved while moving resumes its travel where it was when the game is loaded again.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class RoboticsTravelSnapInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.robotics.roboticstravelsnap";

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
                KeepDriveTarget.Install(new Harmony(HarmonyId));
                Log.Info("Keep drive target fix installed");
            }
            catch (Exception e)
            {
                Log.Error("Could not install the keep drive target fix, a servo saved while moving can still snap to " +
                    $"its target when the game is loaded, as without it: {e}");
            }
        }
    }
}
