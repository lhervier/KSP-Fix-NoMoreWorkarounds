namespace com.github.lhervier.ksp.nmw.construction.constructionpanelhover
{
    /// <summary>
    /// What the player can set in the ConstructionPanelHover node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "ConstructionPanelHover";

        /// <summary>
        /// Whether a part held in EVA construction mode forgets its contacts when it is hidden or shown again
        /// (see <see cref="com.github.lhervier.ksp.nmw.construction.constructionpanelhover.HiddenPartContactsReset"/>).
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
