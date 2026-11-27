using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.construction.groundanchor
{
    /// <summary>
    /// Installs the fix once, when KSP starts, when the settings turn it on: the stock ground anchor stays at the height it was placed at, load after load.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class GroundAnchorInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.construction.groundanchor";

        private void Start()
        {
            // The parts are loaded after this addon starts, and may be loaded again: the model fix needs this one
            // for the whole session.
            DontDestroyOnLoad(gameObject);
            Settings.Load();
            Log.Info($"enabled {Settings.Enabled}, model {Settings.Model}, load {Settings.VesselLoad}, " +
                $"rivet {Settings.Rivet}, log level {Log.Level}");
            if (!Settings.Enabled)
            {
                return;
            }
            Harmony harmony = new Harmony(HarmonyId);
            if (Settings.Model)
            {
                // The parts are not loaded yet: the anchor's collider is fixed once they are, and again if the
                // part database is ever reloaded.
                GameEvents.OnPartLoaderLoaded.Add(OnPartLoaderLoaded);
                Log.Info("Ground anchor model fix installed");
            }
            if (Settings.VesselLoad)
            {
                try
                {
                    GroundAnchorFix.Install(harmony);
                    Log.Info("Ground anchor load fix installed");
                }
                catch (Exception e)
                {
                    // The patch is not in place: anchored vessels are loaded as stock loads them.
                    Log.Error("Could not install the ground anchor load fix, anchored vessels are loaded as stock " +
                        $"loads them: {e}");
                }
            }
            if (Settings.Rivet)
            {
                try
                {
                    GroundAnchorFix.InstallRivet(harmony);
                    Log.Info("Ground anchor rivet fix installed");
                }
                catch (Exception e)
                {
                    // The patch is not in place: anchors are riveted again as stock rivets them.
                    Log.Error("Could not install the ground anchor rivet fix, anchors are riveted as stock rivets " +
                        $"them: {e}");
                }
            }
        }

        private void OnDestroy()
        {
            GameEvents.OnPartLoaderLoaded.Remove(OnPartLoaderLoaded);
        }

        private void OnPartLoaderLoaded()
        {
            try
            {
                GroundAnchorFix.Apply();
            }
            catch (Exception e)
            {
                // The collider is only replaced once the new one is complete: the anchor is exactly stock.
                Log.Error($"Could not fix the ground anchor's model, it is left as stock: {e}");
            }
        }
    }
}
