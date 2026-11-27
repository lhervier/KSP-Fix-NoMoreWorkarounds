using System.Reflection;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw
{
    /// <summary>
    /// Writes the version of the mod to KSP.log, once, when KSP starts. Each fix installs itself from its own addon and
    /// reads its own node of settings.cfg.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class NoMoreWorkarounds : MonoBehaviour
    {
        private void Start()
        {
            string version = typeof(NoMoreWorkarounds).Assembly
                .GetCustomAttribute<AssemblyInformationalVersionAttribute>()?.InformationalVersion;
            new FixLog("Startup").Info($"Version {version}, settings in {SettingsFile.Path}");
        }
    }
}
