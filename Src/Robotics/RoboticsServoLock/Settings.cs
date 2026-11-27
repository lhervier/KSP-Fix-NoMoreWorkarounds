namespace com.github.lhervier.ksp.nmw.robotics.roboticsservolock
{
    /// <summary>
    /// What the player can set in the RoboticsServoLock node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "RoboticsServoLock";

        /// <summary>
        /// Whether a robotic part turning about its X axis reads its angle from its rotation rather than from its
        /// Euler angles (see <see cref="roboticsservolock.ExactAngle"/>).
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
