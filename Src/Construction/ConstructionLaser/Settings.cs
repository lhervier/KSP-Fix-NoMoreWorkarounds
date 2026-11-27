namespace com.github.lhervier.ksp.nmw.construction.constructionlaser
{
    /// <summary>
    /// What the player can set in the ConstructionLaser node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "ConstructionLaser";

        /// <summary>
        /// Whether the stock code compares a kerbal's trait by its internal name instead of its translated title, so
        /// that an engineer welds in EVA construction mode in any language (see <see cref="TraitsComparedByName"/>).
        /// </summary>
        public static bool Enabled { get; private set; } = true;

        /// <summary>
        /// Reads the fix's node and applies its log level. A missing node, a missing value or an unknown value
        /// leaves the default: the fix on, logging at Info.
        /// </summary>
        public static void Load()
        {
            Enabled = SettingsFile.ReadFix(SettingsFile.Node(Name), Name, Log.Instance);
        }
    }
}
