using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.construction.constructionairwalk
{
    /// <summary>
    /// Installs the fix when the settings turn it on, once, when KSP starts: from then on, a kerbal who held a part in
    /// EVA construction mode while standing on a vessel no longer walks on thin air once it has left that vessel.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class ConstructionAirWalkInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.construction.constructionairwalk";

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
                KerbalContactsCountedOnce.Install(new Harmony(HarmonyId));
                Log.Info("Kerbal contacts counted once fix installed");
            }
            catch (Exception e)
            {
                Log.Error("Could not install the kerbal contacts counted once fix, a kerbal can still walk on thin " +
                    $"air after holding a part, as on stock: {e}");
            }
        }
    }
}
