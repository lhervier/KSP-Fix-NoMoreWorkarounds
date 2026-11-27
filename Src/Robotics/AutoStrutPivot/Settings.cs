namespace com.github.lhervier.ksp.nmw.robotics.autostrutpivot
{
    /// <summary>
    /// What the player can set in the AutoStrutPivot node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "AutoStrutPivot";

        /// <summary>
        /// Whether an unlocked robotic part in Heaviest mode is autostrutted to the heaviest part on its own side of
        /// its pivot, rather than across it (see <see cref="autostrutpivot.AutoStrutPivot"/>).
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
