namespace com.github.lhervier.ksp.nmw.ui.brakesbutton
{
    /// <summary>
    /// What the player can set in the BrakesButton node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "BrakesButton";

        /// <summary>
        /// Whether the altimeter's frame lets the clicks through to the brakes, lights and gear buttons where
        /// it does not show over them (see <see cref="AltimeterFrameFilter"/>).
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
