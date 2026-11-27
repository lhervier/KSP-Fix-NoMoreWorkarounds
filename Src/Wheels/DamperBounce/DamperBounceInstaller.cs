using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.wheels.damperbounce
{
    /// <summary>
    /// Installs the fix once, when KSP starts, when the settings turn it on: a damper no longer throws back the wheel or leg it holds, on the ground or in the air.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class DamperBounceInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.wheels.damperbounce";

        private void Start()
        {
            Settings.Load();
            Log.Info($"enabled {DamperBounce.Enabled}, log level {Log.Level}");
            if (!DamperBounce.Enabled)
            {
                return;
            }
            try
            {
                DamperBounce.Install(new Harmony(HarmonyId));
                Log.Info("DamperBounce installed");
            }
            catch (Exception e)
            {
                Log.Error($"Could not install DamperBounce, the dampers are the ones KSP sets, as without it: {e}");
            }
        }
    }
}
