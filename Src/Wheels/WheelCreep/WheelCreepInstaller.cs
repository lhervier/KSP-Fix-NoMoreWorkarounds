using System;
using HarmonyLib;
using UnityEngine;
using com.github.lhervier.ksp.nmw.wheels.phantomslide;
using com.github.lhervier.ksp.nmw.wheels.tyrelag;

namespace com.github.lhervier.ksp.nmw.wheels.wheelcreep
{
    /// <summary>
    /// Installs the fix once, when KSP starts, when the settings turn it on: from then on, every slow tyre of a vessel in
    /// flight holds a force that lasts without creeping. The fix is only supported with PhantomSlide and TyreLag on: it
    /// reads their settings, which only load once whichever installer comes first, and warns in KSP.log when either is
    /// off.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class WheelCreepInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.wheels.wheelcreep";

        private void Start()
        {
            Settings.Load();
            Log.Info($"enabled {TyreStaticGrip.Enabled}, log level {Log.Level}");
            if (!TyreStaticGrip.Enabled)
            {
                return;
            }
            try
            {
                TyreStaticGrip.Install(new Harmony(HarmonyId));
                Log.Info("WheelCreep installed");
            }
            catch (Exception e)
            {
                Log.Error($"Could not install WheelCreep, slow tyres hold as in the game: {e}");
            }
            phantomslide.Settings.Load();
            tyrelag.Settings.Load();
            if (!PoseMotion.Enabled)
            {
                // The anchors sum the steady velocities the joints leave in the wheels' Rigidbody velocity.
                Log.Warning("WheelCreep without PhantomSlide: the wheels of a parked vessel may pull against each other");
            }
            if (!TyreResponse.Enabled)
            {
                // Applied a second late on an LT-05 leg, the anchor's spring feeds energy into a light vessel.
                Log.Warning("WheelCreep without TyreLag: a light vessel on LT-05 legs may swing on itself");
            }
        }
    }
}
