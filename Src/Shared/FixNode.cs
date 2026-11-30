using System;
using System.Globalization;

namespace com.github.lhervier.ksp.nmw
{
    /// <summary>
    /// The node of one fix or service in PluginData/settings.cfg, named after its log, read value by value. Each read
    /// returns the fallback when the node or the value is missing, and also, with a warning on the fix's log, when the
    /// value cannot be read.
    /// </summary>
    internal sealed class FixNode
    {
        private readonly ConfigNode node;
        private readonly FixLog log;

        public FixNode(FixLog log)
        {
            this.log = log;
            node = SettingsFile.Node(log.Name);
        }

        /// <summary>Sets the level of the fix's log from its logLevel.</summary>
        public void ReadLogLevel()
        {
            log.Level = Enum("logLevel", log.Level);
        }

        public bool Bool(string value, bool fallback)
        {
            string text = node?.GetValue(value);
            if (text == null)
            {
                return fallback;
            }
            if (bool.TryParse(text, out bool parsed))
            {
                return parsed;
            }
            return Unknown(value, text, fallback);
        }

        /// <summary>A number, in invariant culture.</summary>
        public float Float(string value, float fallback)
        {
            string text = node?.GetValue(value);
            if (text == null)
            {
                return fallback;
            }
            if (float.TryParse(text, NumberStyles.Float, CultureInfo.InvariantCulture, out float parsed))
            {
                return parsed;
            }
            return Unknown(value, text, fallback);
        }

        /// <summary>One of the names of <typeparamref name="T"/>, case ignored.</summary>
        public T Enum<T>(string value, T fallback) where T : struct
        {
            string text = node?.GetValue(value);
            if (text == null)
            {
                return fallback;
            }
            if (System.Enum.TryParse(text, true, out T parsed) && System.Enum.IsDefined(typeof(T), parsed))
            {
                return parsed;
            }
            return Unknown(value, text, fallback);
        }

        private T Unknown<T>(string value, string text, T fallback)
        {
            log.Warning($"Unknown {value} '{text}' in the {log.Name} node of {SettingsFile.Path}, using {fallback}");
            return fallback;
        }
    }
}
