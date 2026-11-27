using UnityEngine;

namespace com.github.lhervier.ksp.nmw.construction.constructionselectionsag
{
    /// <summary>
    /// Reads the settings once, when KSP starts. The fix itself is <see cref="SelectedVesselHeldStill"/>, started with
    /// each flight scene when the settings turn it on.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class ConstructionSelectionSagInstaller : MonoBehaviour
    {
        private void Start()
        {
            Settings.Load();
            Log.Info($"enabled {Settings.Enabled}, log level {Log.Level}");
        }
    }
}
