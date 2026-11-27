namespace com.github.lhervier.ksp.nmw.robotics.roboticsloadshift
{
    /// <summary>
    /// What the player can set in the RoboticsLoadShift node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "RoboticsLoadShift";

        /// <summary>
        /// Whether the moving part of a robotic part stays still while its vessel is packed, as the rest of the vessel
        /// does (see <see cref="ServoStillWhilePacked"/>).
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
