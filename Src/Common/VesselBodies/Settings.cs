namespace com.github.lhervier.ksp.nmw.common.vesselbodies
{
    /// <summary>
    /// What the player can set in the VesselBodies node of PluginData/settings.cfg, a service without a switch. Read
    /// once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "VesselBodies";

        /// <summary>
        /// Reads the service's node and applies its log level. A missing node, a missing value or an unknown value
        /// leaves the default: logging at Info, no cost measure.
        /// </summary>
        public static void Load()
        {
            ConfigNode node = SettingsFile.Node(Name);
            SettingsFile.ReadLogLevel(node, Name, Log.Instance);
            CostMeasure.Enabled = SettingsFile.ReadBool(node, Name, "measureCost", CostMeasure.Enabled, Log.Instance);
        }
    }
}
