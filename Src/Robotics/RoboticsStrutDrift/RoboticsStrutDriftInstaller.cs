using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.robotics.roboticsstrutdrift
{
    /// <summary>
    /// Installs the patches the settings turn on, once, when KSP starts, when the fix is enabled: from then on, a strut or fuel line saved in
    /// flight keeps the end it had on its target in the shape the vessel is saved with, and a strut's joint keeps the
    /// rest shape it was first built on.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class RoboticsStrutDriftInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.robotics.roboticsstrutdrift";

        private void Start()
        {
            Settings.Load();
            Log.Info($"enabled {Settings.Enabled}, strutEndFollowsShape {Settings.StrutEndFollowsShape}, " +
                $"strutKeepsRestShape {Settings.StrutKeepsRestShape}, log level {Log.Level}");
            if (!Settings.Enabled)
            {
                return;
            }
            Harmony harmony = new Harmony(HarmonyId);
            if (Settings.StrutEndFollowsShape)
            {
                try
                {
                    StrutEndFollowsShape.Install(harmony);
                    Log.Info("Strut end follows shape fix installed");
                }
                catch (Exception e)
                {
                    Log.Error("Could not install the strut end follows shape fix, struts and fuel lines across " +
                        $"robotic parts can still drift from one load to the next, as without it: {e}");
                }
            }
            if (Settings.StrutKeepsRestShape)
            {
                try
                {
                    StrutKeepsRestShape.Install(harmony);
                    Log.Info("Strut keeps rest shape fix installed");
                }
                catch (Exception e)
                {
                    Log.Error("Could not install the strut keeps rest shape fix, a strut closing a loop of robotic " +
                        $"parts can still let the loop change shape from one load to the next, as without it: {e}");
                }
            }
        }
    }
}
