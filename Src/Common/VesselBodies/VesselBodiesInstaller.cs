using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.common.vesselbodies
{
    /// <summary>
    /// Installs the service once, when KSP starts: the read of the vessels' bodies that DamperBounce and EndStopSlide
    /// share, and the measure of their cost when the settings ask for it.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class VesselBodiesInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.common.vesselbodies";

        private void Start()
        {
            Settings.Load();
            Log.Info($"measureCost {CostMeasure.Enabled}, log level {Log.Level}");
            VesselBodies.Install();
            if (CostMeasure.Enabled)
            {
                CostMeasure.Install(new Harmony(HarmonyId + ".costmeasure"));
            }
        }
    }
}
