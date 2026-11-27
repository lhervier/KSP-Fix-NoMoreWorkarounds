namespace com.github.lhervier.ksp.nmw.construction.constructionbuttons
{
    /// <summary>
    /// What the player can set in the ConstructionButtons node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "ConstructionButtons";

        /// <summary>Whether the fix is on: when off, none of its patches is installed.</summary>
        public static bool Enabled { get; private set; } = true;

        /// <summary>
        /// Whether the snap button of the EVA construction mode shows the step actually in use (see
        /// <see cref="constructionbuttons.SnapIcon"/>).
        /// </summary>
        public static bool SnapIcon { get; private set; } = true;

        /// <summary>
        /// Whether the coordinate space button of the EVA construction mode reads, translated, the space actually in
        /// use (see <see cref="constructionbuttons.CoordSpaceLabel"/>).
        /// </summary>
        public static bool CoordSpaceLabel { get; private set; } = true;

        /// <summary>
        /// Reads the fix's node and applies its log level. A missing node, a missing value or an unknown value
        /// leaves the default: the fix and its patches on, logging at Info.
        /// </summary>
        public static void Load()
        {
            ConfigNode node = SettingsFile.Node(Name);
            Enabled = SettingsFile.ReadFix(node, Name, Log.Instance);
            SnapIcon = SettingsFile.ReadBool(node, Name, "snapIcon", true, Log.Instance);
            CoordSpaceLabel = SettingsFile.ReadBool(node, Name, "coordSpaceLabel", true, Log.Instance);
        }
    }
}
