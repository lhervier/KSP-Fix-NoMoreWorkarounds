using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.construction.constructioncollider
{
    /// <summary>
    /// Installs the fix when the settings turn it on, once, when KSP starts: from then on, a part edited in EVA construction
    /// mode collides again once released, even when it was switched between the Move and Rotate tools while
    /// selected.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class ConstructionColliderInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.construction.constructioncollider";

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
                CollidersBackBeforeRecording.Install(new Harmony(HarmonyId));
                Log.Info("Released part collides fix installed");
            }
            catch (Exception e)
            {
                Log.Error("Could not install the released part collides fix, a part switched between the Move and " +
                    $"Rotate tools stays a trigger as on stock: {e}");
            }
        }
    }
}
