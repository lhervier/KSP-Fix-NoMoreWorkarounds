namespace com.github.lhervier.ksp.nmw
{
    /// <summary>
    /// Base of the static <c>Settings</c> class of a fix or service: what the player can set in its node of
    /// PluginData/settings.cfg, the node named after its <typeparamref name="TLog"/>. <see cref="Load"/> reads, once,
    /// its logLevel and its switch, enabled, then hands the node to <see cref="Read"/> for the fix's own settings. A
    /// missing node, a missing value or an unknown value (the latter with a warning) leaves the default: the fix on,
    /// logging at Info, each setting at the value it starts with.
    /// <code>internal sealed class Settings : SettingsBase&lt;Settings, Log&gt; { }</code>
    /// </summary>
    /// <typeparam name="TSelf">The fix's Settings class itself: each fix gets its own static members.</typeparam>
    /// <typeparam name="TLog">The fix's Log class, which names the node and gets the log level.</typeparam>
    internal abstract class SettingsBase<TSelf, TLog>
        where TSelf : SettingsBase<TSelf, TLog>, new()
        where TLog : LogBase<TLog>, new()
    {
        // The instance through which Load calls the fix's HasSwitch and Read.
        private static readonly TSelf self = new TSelf();
        private static bool loaded;

        /// <summary>Whether the fix is on: when off, its installer installs nothing. Always on for a service.</summary>
        public static bool Enabled { get; private set; } = true;

        /// <summary>Whether the node has an enabled switch: false for a service, which only has its logLevel.</summary>
        protected virtual bool HasSwitch => true;

        /// <summary>Reads the node, the first time only: from the fix's installer, when KSP starts.</summary>
        public static void Load()
        {
            if (loaded)
            {
                return;
            }
            loaded = true;
            FixNode node = new FixNode(LogBase<TLog>.Instance);
            node.ReadLogLevel();
            if (self.HasSwitch)
            {
                Enabled = node.Bool("enabled", true);
            }
            self.Read(node);
        }

        /// <summary>Reads the fix's own settings from its node, after its logLevel and its switch.</summary>
        protected virtual void Read(FixNode node)
        {
        }
    }
}
