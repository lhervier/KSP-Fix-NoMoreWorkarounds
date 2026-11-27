namespace com.github.lhervier.ksp.nmw.stockworkarounds.physicseasing
{
    /// <summary>
    /// What the player can set in the PhysicsEasing node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "PhysicsEasing";

        /// <summary>
        /// Whether the game no longer eases a vessel into physics, a landed or splashed vessel leaving the rails held
        /// still until its wheels hold it (see <see cref="NoEasing"/> and <see cref="PhysicsHold"/>).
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
