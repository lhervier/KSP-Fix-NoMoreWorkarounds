namespace com.github.lhervier.ksp.nmw.compat.kerbalkonstructscompat
{
    /// <summary>
    /// What the player can set in the KerbalKonstructsCompat node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "KerbalKonstructsCompat";

        /// <summary>Whether the statics fix patches Kerbal Konstructs, when it is installed (see <see cref="KerbalKonstructsCompat"/>). Read by the statics fix, which installs the patch.</summary>
        public static bool Enabled { get; private set; } = true;

        /// <summary>
        /// Reads the node and applies its log level. A missing node, a missing value or an unknown value leaves the
        /// default: on, logging at Info.
        /// </summary>
        public static void Load()
        {
            ConfigNode node = SettingsFile.Node(Name);
            Enabled = SettingsFile.ReadFix(node, Name, Log.Instance);
        }
    }
}
