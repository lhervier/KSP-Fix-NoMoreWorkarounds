using UnityEngine;

namespace com.github.lhervier.ksp.nmw.ui.mapiconcircling
{
    /// <summary>
    /// Reads the settings and logs the version, once, when KSP starts. The fix itself runs in flight, in
    /// <see cref="LandedCoMAfterShift"/>.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class MapIconCirclingInstaller : MonoBehaviour
    {
        private void Start()
        {
            Settings.Load();
            Log.Info($"enabled {Settings.Enabled}, log level {Log.Level}");
        }
    }
}
