namespace com.github.lhervier.ksp.nmw.ui.mapiconcircling
{
    /// <summary>
    /// What the player can set in the MapIconCircling node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "MapIconCircling";

        /// <summary>
        /// Whether an unloaded landed vessel keeps its centre of mass, hence its map icon, at its place after a
        /// floating origin shift longer than 10 km (see <see cref="LandedCoMAfterShift"/>).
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
