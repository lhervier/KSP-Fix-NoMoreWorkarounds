using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.offrails.autostrut
{
    /// <summary>
    /// Installs the fix once, when KSP starts, when it is enabled: from then on, every autostrut KSP builds in flight holds the
    /// vessel's original shape, even when it is built while the vessel is bent.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class AutoStrutInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.offrails.autostrut";

        private void Start()
        {
            Settings.Load();
            Log.Info($"enabled {Settings.Enabled}, mode {Settings.Mode}, log level {Log.Level}");
            if (!Settings.Enabled)
            {
                return;
            }
            Harmony harmony = new Harmony(HarmonyId);
            try
            {
                AutoStrutPose.Install(harmony);
                Log.Info("Autostrut fix installed");
            }
            catch (Exception e)
            {
                // Whatever patch did get applied does nothing on its own: the autostruts are exactly stock.
                Log.Error($"Could not install the autostrut fix, autostruts are left as stock builds them: {e}");
            }
            if (Settings.Mode == FixMode.TwistLimit)
            {
                try
                {
                    JointTwistLimit.Install(harmony);
                    Log.Info("Twist limit of every part joint fixed");
                }
                catch (Exception e)
                {
                    Log.Error($"Could not fix the twist limit of part joints, they are left as stock sets them: {e}");
                }
            }
        }
    }
}
