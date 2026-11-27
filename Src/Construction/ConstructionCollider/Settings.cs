namespace com.github.lhervier.ksp.nmw.construction.constructioncollider
{
    /// <summary>
    /// What the player can set in the ConstructionCollider node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "ConstructionCollider";

        /// <summary>
        /// Whether a part released in EVA construction mode collides again, even when it was switched between the
        /// Move and Rotate tools while selected (see <see cref="CollidersBackBeforeRecording"/>).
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
