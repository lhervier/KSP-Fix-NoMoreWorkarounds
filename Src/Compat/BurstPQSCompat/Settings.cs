namespace com.github.lhervier.ksp.nmw.compat.burstpqscompat
{
    /// <summary>
    /// What the player can set in the BurstPQSCompat node of PluginData/settings.cfg, a service without a switch: its log
    /// level. Read once, the first time the service is used.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "BurstPQSCompat";

        private static bool loaded;

        /// <summary>Reads the node and applies its log level, once. A missing node or value: logging at Info.</summary>
        public static void Load()
        {
            if (loaded)
            {
                return;
            }
            loaded = true;
            SettingsFile.ReadLogLevel(SettingsFile.Node(Name), Name, Log.Instance);
        }
    }
}
