using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.construction.constructionsnap
{
    /// <summary>
    /// Installs the fix when the settings turn it on, once, when KSP starts: from then on, in flight, the snapping of the
    /// gizmos in Absolute mode rounds the part against the vessel as it was built, and no longer makes it jump at the
    /// first click.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class ConstructionSnapInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.construction.constructionsnap";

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
                DesignFrameSnap.Install(new Harmony(HarmonyId));
                Log.Info("Design frame snapping fix installed");
            }
            catch (Exception e)
            {
                Log.Error("Could not install the design frame snapping fix, a part snapped in Absolute mode jumps " +
                    $"against the axes of the world as on stock: {e}");
            }
        }
    }
}
