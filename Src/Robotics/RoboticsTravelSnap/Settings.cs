namespace com.github.lhervier.ksp.nmw.robotics.roboticstravelsnap
{
    /// <summary>
    /// What the player can set in the RoboticsTravelSnap node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "RoboticsTravelSnap";

        /// <summary>
        /// Whether the intermediate target of a servo is saved, given back when the servo starts, and kept still while
        /// the servo's part is packed (see <see cref="roboticstravelsnap.KeepDriveTarget"/>).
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
