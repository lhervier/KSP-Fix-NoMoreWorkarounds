using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.wheels.terraingrip
{
    /// <summary>
    /// Installs the fix once, when KSP starts, before any vessel loads, when it is enabled: on the bodies of the grip
    /// table, the wheels get the grip of the terrain they stand on, and the tyre grip of automatic friction no longer
    /// drops with gravity.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class TerrainGripInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.wheels.terraingrip";

        private void Start()
        {
            Settings.Load();
            Log.Info($"enabled {Settings.Enabled}, terrainGrip {TerrainGripManager.Enabled}, " +
                $"terrainFriction {TerrainFriction.Enabled}, kerbinAutoFriction {AutoFrictionCurve.Enabled}, " +
                $"log level {Log.Level}");
            if (!Settings.Enabled)
            {
                return;
            }
            if (AutoFrictionCurve.Enabled)
            {
                try
                {
                    AutoFrictionCurve.Install(new Harmony(HarmonyId));
                    Log.Info("Automatic friction set to its value on Kerbin, on every body of the grip table");
                }
                catch (Exception e)
                {
                    Log.Error($"Could not patch automatic friction, it drops with gravity as in the game: {e}");
                }
            }
            if (TerrainFriction.Enabled)
            {
                try
                {
                    TerrainFriction.Install(new Harmony(HarmonyId + ".terrainfriction"));
                    ContactMaterials.Install();
                    Log.Info("Terrain friction installed");
                }
                catch (Exception e)
                {
                    Log.Error($"Could not install the terrain friction, the terrain's colliders keep the game's: {e}");
                }
            }
            if (TerrainGripManager.Enabled)
            {
                try
                {
                    TerrainGripManager.Install();
                    Log.Info("Terrain grip installed");
                }
                catch (Exception e)
                {
                    Log.Error($"Could not install the terrain grip, every terrain has the same grip as in the game: {e}");
                }
            }
        }
    }
}
