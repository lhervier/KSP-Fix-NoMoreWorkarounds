using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.wheels.suspensioncolliders
{
    /// <summary>
    /// Installs the fix once, when KSP starts, when the settings turn it on: the suspension a wheel or leg draws moving
    /// up and down no longer carries the part's colliders with it.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class SuspensionCollidersInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.wheels.suspensioncolliders";

        private void Start()
        {
            Settings.Load();
            Log.Info($"enabled {SuspensionColliders.Enabled}, log level {Log.Level}");
            if (!SuspensionColliders.Enabled)
            {
                return;
            }
            try
            {
                SuspensionColliders.Install(new Harmony(HarmonyId));
                Log.Info("SuspensionColliders installed");
            }
            catch (Exception e)
            {
                Log.Error($"Could not install SuspensionColliders, the colliders move with the suspension, as without it: {e}");
            }
        }
    }
}
