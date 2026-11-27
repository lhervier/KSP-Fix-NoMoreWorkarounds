namespace com.github.lhervier.ksp.nmw.ui.mapfilter
{
    /// <summary>
    /// What the player can set in the MapFilter node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "MapFilter";

        /// <summary>Whether the filter buttons of the folded vessel filter panel ignore clicks (see <see cref="FoldedFilterButtons"/>).</summary>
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
