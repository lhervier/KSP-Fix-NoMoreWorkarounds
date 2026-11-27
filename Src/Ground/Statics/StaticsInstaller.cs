using System;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.ground.statics
{
    /// <summary>
    /// Installs the fix once, when KSP starts, when the settings turn it on: the statics are placed in double precision, and driven through scene changes and from frame to frame.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.Instantly, true)]
    public class StaticsInstaller : MonoBehaviour
    {
        private const string HarmonyId = "com.github.lhervier.ksp.nmw.ground.statics";

        private void Start()
        {
            // An addon started once is still destroyed at the first scene change; the statics fix needs this one
            // for the whole session.
            DontDestroyOnLoad(gameObject);
            Settings.Load();
            Log.Info($"enabled {Settings.Enabled}, log level {Log.Level}");
            if (Settings.Enabled)
            {
                try
                {
                    StaticsFix.Install(new Harmony(HarmonyId));
                    Log.Info("Statics fix installed");
                }
                catch (Exception e)
                {
                    // Whatever patch did get applied does nothing: the statics are exactly where stock puts them.
                    Log.Error($"Could not install the statics fix, the statics are left where stock places them: {e}");
                }
            }
            GameEvents.onGameSceneLoadRequested.Add(OnGameSceneLoadRequested);
            GameEvents.onFlightReady.Add(OnFlightReady);
        }

        private void OnDestroy()
        {
            GameEvents.onGameSceneLoadRequested.Remove(OnGameSceneLoadRequested);
            GameEvents.onFlightReady.Remove(OnFlightReady);
        }

        private void Update()
        {
            StaticsFix.Update();
        }

        // Instance methods, although they only reach static state: GameEvents throws on a static handler.
        private void OnGameSceneLoadRequested(GameScenes scene)
        {
            StaticsFix.OnSceneChangeRequested();
        }

        private void OnFlightReady()
        {
            StaticsFix.OnFlightReady();
        }
    }
}
