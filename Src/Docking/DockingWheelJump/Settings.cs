namespace com.github.lhervier.ksp.nmw.docking.dockingwheeljump
{
    /// <summary>
    /// What the player can set in the DockingWheelJump node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "DockingWheelJump";

        /// <summary>
        /// Whether the wheels the game rebuilds when two vessels dock or undock get their spring back at once (see
        /// <see cref="DockingWheelReset"/>).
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
