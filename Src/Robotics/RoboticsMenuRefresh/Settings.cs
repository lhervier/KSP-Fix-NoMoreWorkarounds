namespace com.github.lhervier.ksp.nmw.robotics.roboticsmenurefresh
{
    /// <summary>
    /// What the player can set in the RoboticsMenuRefresh node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "RoboticsMenuRefresh";

        /// <summary>
        /// Whether the part action window of a hinge, rotation servo or rotor is set right once the part has started
        /// in flight (see <see cref="RefreshMenuAtStart"/>).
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
