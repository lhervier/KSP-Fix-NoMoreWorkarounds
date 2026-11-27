namespace com.github.lhervier.ksp.nmw.construction.groundanchor
{
    /// <summary>
    /// What the player can set in the GroundAnchor node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "GroundAnchor";

        /// <summary>Whether the fix is on: when off, none of its three parts is installed.</summary>
        public static bool Enabled { get; private set; } = true;

        /// <summary>Whether the anchor's collider is brought down to the bottom of the anchor.</summary>
        public static bool Model { get; private set; } = true;

        /// <summary>Whether a vessel holding an anchor is loaded where it was saved.</summary>
        public static bool VesselLoad { get; private set; } = true;

        /// <summary>Whether an anchor is kept frozen from the moment it is loaded.</summary>
        public static bool Rivet { get; private set; } = true;

        /// <summary>
        /// Reads the node and applies its log level. A missing node, a missing value or an unknown value leaves the
        /// default: on, logging at Info.
        /// </summary>
        public static void Load()
        {
            ConfigNode node = SettingsFile.Node(Name);
            Enabled = SettingsFile.ReadFix(node, Name, Log.Instance);
            Model = SettingsFile.ReadBool(node, Name, "model", true, Log.Instance);
            VesselLoad = SettingsFile.ReadBool(node, Name, "load", true, Log.Instance);
            Rivet = SettingsFile.ReadBool(node, Name, "rivet", true, Log.Instance);
        }
    }
}
