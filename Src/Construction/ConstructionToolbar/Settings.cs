namespace com.github.lhervier.ksp.nmw.construction.constructiontoolbar
{
    /// <summary>
    /// What the player can set in the ConstructionToolbar node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "ConstructionToolbar";

        /// <summary>Whether the fix is on: when off, none of its patches is installed.</summary>
        public static bool Enabled { get; private set; } = true;

        /// <summary>
        /// Whether the closed warp-to-morning drawer lets the pointer through to what lies beneath it, the EVA
        /// construction tools among them (see <see cref="ClosedDrawerFilter"/>).
        /// </summary>
        public static bool ClosedDrawerLetsPointerThrough { get; private set; } = true;

        /// <summary>
        /// Whether the EVA construction mode's block moves down below the time display when the next alarm shows
        /// above it (see <see cref="ConstructionBelowAlarm"/>).
        /// </summary>
        public static bool ConstructionModeBelowAlarm { get; private set; } = true;

        /// <summary>
        /// Reads the fix's node and applies its log level. A missing node, a missing value or an unknown value
        /// leaves the default: the fix and its patches on, logging at Info.
        /// </summary>
        public static void Load()
        {
            ConfigNode node = SettingsFile.Node(Name);
            Enabled = SettingsFile.ReadFix(node, Name, Log.Instance);
            ClosedDrawerLetsPointerThrough = SettingsFile.ReadBool(node, Name, "closedDrawerLetsPointerThrough", true, Log.Instance);
            ConstructionModeBelowAlarm = SettingsFile.ReadBool(node, Name, "constructionModeBelowAlarm", true, Log.Instance);
        }
    }
}
