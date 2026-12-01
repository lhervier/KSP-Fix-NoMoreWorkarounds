using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.wheels.liftedwheelcontact
{
    /// <summary>
    /// Installs the fix once, when KSP starts, when the settings turn it on: a wheel that leaves the ground forgets
    /// where it last touched it.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class LiftedWheelContactInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.wheels.liftedwheelcontact";

        private void Start()
        {
            Settings.Load();
            Log.Info($"enabled {LiftedWheelContact.Enabled}, log level {Log.Level}");
            if (!LiftedWheelContact.Enabled)
            {
                return;
            }
            try
            {
                LiftedWheelContact.Install(new Harmony(HarmonyId));
                Log.Info("LiftedWheelContact installed");
            }
            catch (Exception e)
            {
                Log.Error($"Could not install LiftedWheelContact, a lifted wheel keeps its last contact, as without it: {e}");
            }
        }
    }
}
