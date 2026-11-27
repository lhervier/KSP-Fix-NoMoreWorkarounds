namespace com.github.lhervier.ksp.nmw.robotics.roboticsstrutdrift
{
    /// <summary>
    /// What the player can set in the RoboticsStrutDrift node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "RoboticsStrutDrift";

        /// <summary>Whether the fix is on: when off, neither patch is installed.</summary>
        public static bool Enabled { get; private set; } = true;

        /// <summary>
        /// Whether a strut or fuel line saved in flight keeps its end on its target in the vessel's saved shape
        /// (see <see cref="StrutEndFollowsShape"/>).
        /// </summary>
        public static bool StrutEndFollowsShape { get; private set; } = true;

        /// <summary>
        /// Whether the joint of a strut keeps, from one load to the next, the rest shape it was first built on
        /// (see <see cref="StrutKeepsRestShape"/>).
        /// </summary>
        public static bool StrutKeepsRestShape { get; private set; } = true;

        /// <summary>
        /// Reads the fix's node and applies its log level. A missing node, a missing value or an unknown value
        /// leaves the default: the fix and both patches on, logging at Info.
        /// </summary>
        public static void Load()
        {
            ConfigNode node = SettingsFile.Node(Name);
            Enabled = SettingsFile.ReadFix(node, Name, Log.Instance);
            StrutEndFollowsShape = SettingsFile.ReadBool(node, Name, "strutEndFollowsShape", true, Log.Instance);
            StrutKeepsRestShape = SettingsFile.ReadBool(node, Name, "strutKeepsRestShape", true, Log.Instance);
        }
    }
}
