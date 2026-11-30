namespace com.github.lhervier.ksp.nmw.wheels.suspensioncolliders
{
    /// <summary>
    /// What the player can set in the SuspensionColliders node of PluginData/settings.cfg. Read once, when KSP starts.
    /// The switch stays where the fix reads it (<see cref="SuspensionColliders.Enabled"/>).
    /// </summary>
    internal static class Settings
    {
        public const string Name = "SuspensionColliders";

        /// <summary>
        /// Reads the fix's node and applies its log level. A missing node, a missing value or an unknown value
        /// leaves the default: the fix on, logging at Info.
        /// </summary>
        public static void Load()
        {
            SuspensionColliders.Enabled = SettingsFile.ReadFix(SettingsFile.Node(Name), Name, Log.Instance);
        }
    }
}
