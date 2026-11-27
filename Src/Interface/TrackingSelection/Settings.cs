namespace com.github.lhervier.ksp.nmw.ui.trackingselection
{
    /// <summary>
    /// What the player can set in the TrackingSelection node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "TrackingSelection";

        /// <summary>Whether the fix is on: when off, neither patch is installed.</summary>
        public static bool Enabled { get; private set; } = true;

        /// <summary>Whether the rows a rebuild of the list removes leave the list's toggle group at once (see <see cref="RemovedRows"/>).</summary>
        public static bool ReleaseRemovedRows { get; private set; } = true;

        /// <summary>Whether a selected vessel the filters hide gets deselected (see <see cref="HiddenSelection"/>).</summary>
        public static bool DeselectHiddenVessel { get; private set; } = true;

        /// <summary>
        /// Reads the fix's node and applies its log level. A missing node, a missing value or an unknown value
        /// leaves the default: the fix and both patches on, logging at Info.
        /// </summary>
        public static void Load()
        {
            ConfigNode node = SettingsFile.Node(Name);
            Enabled = SettingsFile.ReadFix(node, Name, Log.Instance);
            ReleaseRemovedRows = SettingsFile.ReadBool(node, Name, "releaseRemovedRows", true, Log.Instance);
            DeselectHiddenVessel = SettingsFile.ReadBool(node, Name, "deselectHiddenVessel", true, Log.Instance);
        }
    }
}
