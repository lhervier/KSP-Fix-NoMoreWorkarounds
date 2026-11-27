namespace com.github.lhervier.ksp.nmw.robotics.roboticslooselock
{
    /// <summary>
    /// What the player can set in the RoboticsLooseLock node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "RoboticsLooseLock";

        /// <summary>
        /// Whether a robotic part whose motor drive was zeroed during on-rails time warp gets it back once the warp is
        /// over (see <see cref="roboticslooselock.RestoreDriveAfterWarp"/>).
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
