using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning
{
    /// <summary>
    /// Installs the fix once, when KSP starts, when the settings turn it on: the player sets each suspension's spring and damping ratio, which nothing changes behind their back.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class FixedTuningInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.wheels.fixedtuning";

        private void Start()
        {
            Settings.Load();
            Log.Info($"enabled {FixedTuning.Enabled}, compression {FixedTuning.Compression}, damping {FixedTuning.Damping}, tipMargin {FixedTuning.TipMargin}, log level {Log.Level}");
            if (!FixedTuning.Enabled)
            {
                return;
            }
            try
            {
                FixedTuning.Install(new Harmony(HarmonyId));
                Log.Info("FixedTuning installed");
            }
            catch (Exception e)
            {
                Log.Error($"Could not install FixedTuning, the game sets the suspensions: {e}");
            }
        }
    }
}
