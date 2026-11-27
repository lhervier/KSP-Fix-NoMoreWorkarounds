namespace com.github.lhervier.ksp.nmw.ground.scatter
{
    /// <summary>
    /// What the player can set in the Scatter node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "Scatter";

        /// <summary>Whether the terrain scatter is drawn from the terrain quads it was built on (see <see cref="ScatterFix"/>).</summary>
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
