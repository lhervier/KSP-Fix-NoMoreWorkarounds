namespace com.github.lhervier.ksp.nmw.docking.dockingsnap
{
    /// <summary>
    /// What the player can set in the DockingSnap node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "DockingSnap";

        /// <summary>
        /// Whether two vessels dock where they stand, their ports aligned by the player (see <see cref="DockInPlace"/>).
        /// When off, no patch is installed: the module every port carries stays hidden, and vessels dock as on stock.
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
