namespace com.github.lhervier.ksp.nmw.stockworkarounds.lonepartmass
{
    /// <summary>
    /// What the player can set in the LonePartMass node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "LonePartMass";

        /// <summary>Whether a part lying alone on the ground settles with its own mass (see <see cref="LonePartMassFix"/>).</summary>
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
