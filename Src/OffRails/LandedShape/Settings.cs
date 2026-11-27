namespace com.github.lhervier.ksp.nmw.offrails.landedshape
{
    /// <summary>
    /// What the player can set in the LandedShape node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "LandedShape";

        /// <summary>Whether the fix is on: when off, none of its patches is installed.</summary>
        public static bool Enabled { get; private set; } = true;

        /// <summary>
        /// Whether a landed vessel is loaded at the altitude it was saved at, instead of being raised to the height
        /// the terrain is computed at (see <see cref="LandedLoadFix"/>).
        /// </summary>
        public static bool FixLandedLoad { get; private set; } = true;

        /// <summary>
        /// Whether a landed vessel gets back, as it starts moving, the shape its load gave it (see
        /// <see cref="LandedShapeModule"/>).
        /// </summary>
        public static bool KeepLandedShape { get; private set; } = true;

        /// <summary>
        /// Reads the fix's node and applies its log level. A missing node, a missing value or an unknown value
        /// leaves the default: the fix and its patches on, logging at Info.
        /// </summary>
        public static void Load()
        {
            ConfigNode node = SettingsFile.Node(Name);
            Enabled = SettingsFile.ReadFix(node, Name, Log.Instance);
            FixLandedLoad = SettingsFile.ReadBool(node, Name, "fixLandedLoad", true, Log.Instance);
            KeepLandedShape = SettingsFile.ReadBool(node, Name, "keepLandedShape", true, Log.Instance);
        }
    }
}
