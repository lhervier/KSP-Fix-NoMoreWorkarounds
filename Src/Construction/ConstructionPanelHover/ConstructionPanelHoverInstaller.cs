using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.construction.constructionpanelhover
{
    /// <summary>
    /// Installs the fix when the settings turn it on, once, when KSP starts: from then on, a part held in EVA construction
    /// mode no longer stays red because of the contacts it had when it was hidden.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class ConstructionPanelHoverInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.construction.constructionpanelhover";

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
                HiddenPartContactsReset.Install(new Harmony(HarmonyId));
                Log.Info("Hidden part contacts reset fix installed");
            }
            catch (Exception e)
            {
                Log.Error("Could not install the hidden part contacts reset fix, a held part can still stay red for " +
                    $"good, as on stock: {e}");
            }
        }
    }
}
