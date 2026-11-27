namespace com.github.lhervier.ksp.nmw.wheels.damperbounce
{
    /// <summary>
    /// What the player can set in the DamperBounce node of PluginData/settings.cfg. Read once, when KSP starts. The
    /// switch stays where the fix reads it (<see cref="DamperBounce.Enabled"/>).
    /// </summary>
    internal static class Settings
    {
        public const string Name = "DamperBounce";

        /// <summary>
        /// Reads the fix's node and applies its log level. A missing node, a missing value or an unknown value
        /// leaves the default: the fix on, logging at Info.
        /// </summary>
        public static void Load()
        {
            DamperBounce.Enabled = SettingsFile.ReadFix(SettingsFile.Node(Name), Name, Log.Instance);
        }
    }
}
