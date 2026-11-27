namespace com.github.lhervier.ksp.nmw.construction.constructionground
{
    /// <summary>
    /// What the player can set in the ConstructionGround node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "ConstructionGround";

        /// <summary>
        /// Whether, while EVA construction mode is on, a part moved toward the ground stops where it touches it (see
        /// <see cref="ConstructionGroundFix"/>).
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
