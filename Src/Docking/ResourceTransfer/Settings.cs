namespace com.github.lhervier.ksp.nmw.docking.resourcetransfer
{
    /// <summary>
    /// What the player can set in the ResourceTransfer node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "ResourceTransfer";

        /// <summary>Whether the fix is on: when off, none of its patches is installed.</summary>
        public static bool Enabled { get; private set; } = true;

        /// <summary>Whether a transfer that nothing flows through any more is stopped (see <see cref="IdleTransferStop"/>).</summary>
        public static bool StopIdleTransfers { get; private set; } = true;

        /// <summary>Whether every transfer control is linked with those of the other open windows (see <see cref="TransferLinks"/>).</summary>
        public static bool LinkAllTransfers { get; private set; } = true;

        /// <summary>
        /// Reads the fix's node and applies its log level. A missing node, a missing value or an unknown value
        /// leaves the default: the fix and its patches on, logging at Info.
        /// </summary>
        public static void Load()
        {
            ConfigNode node = SettingsFile.Node(Name);
            Enabled = SettingsFile.ReadFix(node, Name, Log.Instance);
            StopIdleTransfers = SettingsFile.ReadBool(node, Name, "stopIdleTransfers", true, Log.Instance);
            LinkAllTransfers = SettingsFile.ReadBool(node, Name, "linkAllTransfers", true, Log.Instance);
        }
    }
}
