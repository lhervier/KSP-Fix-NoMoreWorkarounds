using System.IO;

namespace com.github.lhervier.ksp.nmw
{
    /// <summary>
    /// PluginData/settings.cfg, next to the DLL: one node per fix or service, named after it, holding its switch
    /// (enabled, fixes only), its logLevel and its own settings. Read once, the first time a fix asks for its node,
    /// when KSP starts. Its values are read through <see cref="FixNode"/>.
    /// </summary>
    internal static class SettingsFile
    {
        private static readonly FixLog log = new FixLog("Settings");
        private static ConfigNode root;
        private static bool loaded;

        /// <summary>Where the settings file is.</summary>
        public static string Path
        {
            get
            {
                string folder = System.IO.Path.GetDirectoryName(typeof(SettingsFile).Assembly.Location);
                return System.IO.Path.Combine(System.IO.Path.Combine(folder, "PluginData"), "settings.cfg");
            }
        }

        /// <summary>
        /// The node of the fix or service <paramref name="name"/>, or null when the file or the node is missing or
        /// unreadable (with a warning): the fix then keeps its defaults.
        /// </summary>
        public static ConfigNode Node(string name)
        {
            if (!loaded)
            {
                loaded = true;
                Load();
            }
            if (root == null)
            {
                return null;
            }
            ConfigNode node = root.GetNode(name);
            if (node == null)
            {
                log.Warning($"No {name} node in {Path}, {name} keeps its defaults");
            }
            return node;
        }

        private static void Load()
        {
            string path = Path;
            if (!File.Exists(path))
            {
                log.Warning($"No settings file at {path}, every fix keeps its defaults");
                return;
            }
            root = ConfigNode.Load(path);
            if (root == null)
            {
                log.Warning($"Could not read {path}, every fix keeps its defaults");
            }
        }
    }
}
