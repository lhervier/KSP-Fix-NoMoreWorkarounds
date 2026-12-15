using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.construction.constructiondrift
{
    /// <summary>
    /// Installs the patches the settings turn on, once, when KSP starts: from then on, a part moved, rotated or
    /// attached in EVA construction mode comes back, after a reload, where it was left against its parent.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class ConstructionDriftInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.construction.constructiondrift";

        private void Start()
        {
            Settings.Load();
            Log.Info($"enabled {Settings.Enabled}, poseFromParent {Settings.PoseFromParent}, " +
                $"heldUntilJointed {Settings.HeldUntilJointed}, log level {Log.Level}");
            if (!Settings.Enabled)
            {
                return;
            }
            Harmony harmony = new Harmony(HarmonyId);
            if (Settings.PoseFromParent)
            {
                try
                {
                    PoseFromParent.Install(harmony);
                    Log.Info("Pose from parent fix installed");
                }
                catch (Exception e)
                {
                    Log.Error("Could not install the pose from parent fix, an edited part keeps the bend of its " +
                        $"vessel in its saved pose as on stock: {e}");
                }
            }
            if (Settings.HeldUntilJointed)
            {
                try
                {
                    HeldUntilJointed.Install(harmony);
                    Log.Info("Held until jointed fix installed");
                }
                catch (Exception e)
                {
                    Log.Error("Could not install the held until jointed fix, a released part falls for one physics " +
                        $"step before its joint as on stock: {e}");
                }
            }
        }
    }
}
