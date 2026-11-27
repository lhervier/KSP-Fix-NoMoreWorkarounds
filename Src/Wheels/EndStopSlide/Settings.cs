namespace com.github.lhervier.ksp.nmw.wheels.endstopslide
{
    /// <summary>
    /// What the player can set in the EndStopSlide node of PluginData/settings.cfg. Read once, when KSP starts. The
    /// switch stays where the fix reads it (<see cref="EndStopSlide.Enabled"/>).
    /// </summary>
    internal static class Settings
    {
        public const string Name = "EndStopSlide";

        /// <summary>
        /// Reads the fix's node and applies its log level. A missing node, a missing value or an unknown value
        /// leaves the default: the fix on, logging at Info.
        /// </summary>
        public static void Load()
        {
            EndStopSlide.Enabled = SettingsFile.ReadFix(SettingsFile.Node(Name), Name, Log.Instance);
        }
    }
}
