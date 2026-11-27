using System;
using System.IO;

namespace com.github.lhervier.ksp.nmw
{
    /// <summary>
    /// PluginData/settings.cfg, next to the DLL: one node per fix or service, named after it, holding its switch
    /// (enabled, fixes only), its logLevel and its own settings. Read once, the first time a fix asks for its node,
    /// when KSP starts.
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

        /// <summary>
        /// Reads, from the node of a fix, its logLevel into <paramref name="log"/> and its switch, enabled; returns
        /// the switch. A missing node or value leaves the defaults: the fix on, logging at Info.
        /// </summary>
        public static bool ReadFix(ConfigNode node, string name, FixLog log)
        {
            ReadLogLevel(node, name, log);
            return ReadBool(node, name, "enabled", true, log);
        }

        /// <summary>Reads, from the node of a fix or service, its logLevel into <paramref name="log"/>.</summary>
        public static void ReadLogLevel(ConfigNode node, string name, FixLog log)
        {
            string level = node?.GetValue("logLevel");
            if (level == null)
            {
                return;
            }
            LogLevel parsed;
            if (Enum.TryParse(level, true, out parsed) && Enum.IsDefined(typeof(LogLevel), parsed))
            {
                log.Level = parsed;
            }
            else
            {
                log.Warning($"Unknown logLevel '{level}' in the {name} node of {Path}, logging at {log.Level}");
            }
        }

        /// <summary>
        /// Returns the boolean <paramref name="value"/> of <paramref name="node"/>, or <paramref name="fallback"/>
        /// when the node or the value is missing, or the value is not a boolean (the latter with a warning).
        /// </summary>
        public static bool ReadBool(ConfigNode node, string name, string value, bool fallback, FixLog log)
        {
            string text = node?.GetValue(value);
            if (text == null)
            {
                return fallback;
            }
            bool parsed;
            if (bool.TryParse(text, out parsed))
            {
                return parsed;
            }
            log.Warning($"Unknown {value} '{text}' in the {name} node of {Path}, using {fallback}");
            return fallback;
        }

        /// <summary>
        /// Returns the number <paramref name="value"/> of <paramref name="node"/> (invariant culture), or
        /// <paramref name="fallback"/> when the node or the value is missing, or the value is not a number (the latter
        /// with a warning).
        /// </summary>
        public static float ReadFloat(ConfigNode node, string name, string value, float fallback, FixLog log)
        {
            string text = node?.GetValue(value);
            if (text == null)
            {
                return fallback;
            }
            float parsed;
            if (float.TryParse(text, System.Globalization.NumberStyles.Float,
                System.Globalization.CultureInfo.InvariantCulture, out parsed))
            {
                return parsed;
            }
            log.Warning($"Unknown {value} '{text}' in the {name} node of {Path}, using {fallback}");
            return fallback;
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
