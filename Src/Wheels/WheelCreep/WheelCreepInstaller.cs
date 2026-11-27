using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.wheels.wheelcreep
{
    /// <summary>
    /// Installs the patches the settings turn on, once, when KSP starts, when the fix is enabled: from then on, every tyre of a vessel in flight
    /// reads how fast its contact slides from how the physics really moved its wheel, answers it as fast as the stock
    /// wheels do, and, slow, holds a force that lasts without creeping.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class WheelCreepInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.wheels.wheelcreep";

        private void Start()
        {
            Settings.Load();
            Log.Info($"enabled {Settings.Enabled}, tyreReadsPoses {PoseMotion.Enabled}, " +
                $"tyreRespondsInTime {TyreResponse.Enabled}, staticGrip {TyreStaticGrip.Enabled}, log level {Log.Level}");
            if (!Settings.Enabled)
            {
                return;
            }
            bool responds = false;
            if (TyreResponse.Enabled)
            {
                try
                {
                    TyreResponse.Install(new Harmony(HarmonyId + ".tyreresponse"));
                    responds = true;
                    Log.Info("Tyre response fix installed");
                }
                catch (Exception e)
                {
                    Log.Error($"Could not install the tyre response fix, tyres answer as late as in the game: {e}");
                }
            }
            if (TyreStaticGrip.Enabled)
            {
                try
                {
                    TyreStaticGrip.Install(new Harmony(HarmonyId + ".staticgrip"));
                    Log.Info("Tyre static grip fix installed");
                }
                catch (Exception e)
                {
                    Log.Error($"Could not install the tyre static grip fix, slow tyres hold as in the game: {e}");
                }
                if (!PoseMotion.Enabled)
                {
                    // The anchors sum the steady velocities the joints leave in the wheels' Rigidbody velocity.
                    Log.Warning("Tyre static grip without tyreReadsPoses: the wheels of a parked vessel may pull " +
                        "against each other");
                }
                if (!responds)
                {
                    // Applied a second late on an LT-05 leg, the anchor's spring feeds energy into a light vessel.
                    Log.Warning("Tyre static grip without the tyre response fix (tyreRespondsInTime): a light " +
                        "vessel on LT-05 legs may swing on itself");
                }
            }
            if (PoseMotion.Enabled)
            {
                try
                {
                    PoseMotion.Install(new Harmony(HarmonyId + ".posemotion"));
                    Log.Info("Tyre slide from poses fix installed");
                }
                catch (Exception e)
                {
                    Log.Error($"Could not install the tyre slide from poses fix, tyres read their slide as in the game: {e}");
                }
            }
        }
    }
}
