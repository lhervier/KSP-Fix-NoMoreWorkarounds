using System;
using System.Collections.Generic;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.docking.dockingsnap
{
    /// <summary>
    /// Reads the settings and installs the patches, once, when KSP starts, when the fix is enabled: from then on, two vessels dock where they
    /// stand, and nothing goes through their ports until they are aligned. Lives until KSP quits.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class DockingSnapInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.docking.dockingsnap";

        private void Start()
        {
            // A once-only addon is destroyed with the main menu otherwise, and its GameEvents subscription with it.
            DontDestroyOnLoad(gameObject);
            Settings.Load();
            Log.Info($"enabled {Settings.Enabled}, log level {Log.Level}");
            if (!Settings.Enabled)
            {
                return;
            }

            Harmony harmony = new Harmony(HarmonyId);
            // Nothing is docked in place unless the transfers through the ports can be held back until they are aligned.
            try
            {
                TransferBlock.Install(harmony);
                GameEvents.onCrewTransferPartListCreated.Add(OnCrewTransferPartListCreated);
                DockInPlace.Install(harmony);
                AutoStrutAnchor.Install(harmony);
                Log.Info("Vessels docked where they stand, ports aligned afterwards");
            }
            catch (Exception e)
            {
                harmony.UnpatchAll(HarmonyId);
                GameEvents.onCrewTransferPartListCreated.Remove(OnCrewTransferPartListCreated);
                Log.Error($"Could not install the patches, vessels dock as in the stock game: {e}");
            }
        }

        private void Update()
        {
            DockingCamera.Update();
        }

        private void OnDestroy()
        {
            GameEvents.onCrewTransferPartListCreated.Remove(OnCrewTransferPartListCreated);
        }

        // GameEvents take no static handler.
        private void OnCrewTransferPartListCreated(GameEvents.HostedFromToAction<Part, List<Part>> lists)
        {
            TransferBlock.FilterCrewTransfer(lists);
        }
    }
}
