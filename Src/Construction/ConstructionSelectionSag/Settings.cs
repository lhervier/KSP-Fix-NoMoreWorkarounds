namespace com.github.lhervier.ksp.nmw.construction.constructionselectionsag
{
    /// <summary>
    /// What the player can set in the ConstructionSelectionSag node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "ConstructionSelectionSag";

        /// <summary>
        /// Whether a landed vessel is held still while one of its parts is selected with the Move or Rotate tool of
        /// EVA construction mode (see <see cref="SelectedVesselHeldStill"/>).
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
