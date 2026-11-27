namespace com.github.lhervier.ksp.nmw.robotics.roboticstipgap
{
    /// <summary>
    /// What the player can set in the RoboticsTipGap node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "RoboticsTipGap";

        /// <summary>
        /// Whether the joint of a part hanging from the moving side of a robotic part is anchored at their attach node
        /// (see <see cref="roboticstipgap.AnchorJointAtNode"/>).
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
