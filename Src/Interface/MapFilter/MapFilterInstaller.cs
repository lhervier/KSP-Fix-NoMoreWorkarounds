using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.ui.mapfilter
{
    /// <summary>
    /// Installs the fix when the settings turn it on, once, when KSP starts: from then on, a click at the very top of
    /// the map view reaches the tab that opens the vessel filters, and no longer a hidden filter button.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class MapFilterInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.ui.mapfilter";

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
                FoldedFilterButtons.Install(new Harmony(HarmonyId));
                Log.Info("Folded filters fix installed");
            }
            catch (Exception e)
            {
                Log.Error($"Could not install the folded filters fix, the filter buttons take clicks as on stock: {e}");
            }
        }
    }
}
