using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.wheels.steeringscrub
{
    /// <summary>
    /// Installs the fix once, when KSP starts, when the settings turn it on: from then on, the steered wheels of a vessel
    /// all point at one turn centre.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class SteeringScrubInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.wheels.steeringscrub";

        private void Start()
        {
            Settings.Load();
            Log.Info($"enabled {TurnGeometry.Enabled}, log level {Log.Level}");
            if (!TurnGeometry.Enabled)
            {
                return;
            }
            try
            {
                TurnGeometry.Install(new Harmony(HarmonyId));
                Log.Info("SteeringScrub installed");
            }
            catch (Exception e)
            {
                Log.Error($"Could not install SteeringScrub, wheels steer as in the game: {e}");
            }
        }
    }
}
