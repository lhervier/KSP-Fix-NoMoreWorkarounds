namespace com.github.lhervier.ksp.nmw.ground.rocs
{
    /// <summary>
    /// What the player can set in the Rocs node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "Rocs";

        /// <summary>Whether the surface features are drawn from the terrain quads they were built on (see <see cref="RocFix"/>).</summary>
        public static bool Enabled { get; private set; } = true;

        /// <summary>
        /// Reads the node and applies its log level. A missing node, a missing value or an unknown value leaves the
        /// default: on, logging at Info.
        /// </summary>
        public static void Load()
        {
            ConfigNode node = SettingsFile.Node(Name);
            Enabled = SettingsFile.ReadFix(node, Name, Log.Instance);
        }
    }
}
