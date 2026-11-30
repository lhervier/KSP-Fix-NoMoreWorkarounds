namespace com.github.lhervier.ksp.nmw
{
    /// <summary>
    /// Base of the static <c>Log</c> class of a fix or service, so that its code writes <c>Log.Info(...)</c> on its
    /// own <see cref="FixLog"/>. A fix declares only its name:
    /// <code>internal sealed class Log : LogBase&lt;Log&gt; { protected override string Name =&gt; "DockingSnap"; }</code>
    /// The name tags its lines ("[NMW/DockingSnap]") and names its node of settings.cfg (<see cref="SettingsBase{TSelf, TLog}"/>).
    /// </summary>
    /// <typeparam name="TSelf">The fix's Log class itself: each fix gets its own static members.</typeparam>
    internal abstract class LogBase<TSelf> where TSelf : LogBase<TSelf>, new()
    {
        // An instance of TSelf is made once, only to read its Name.
        public static readonly FixLog Instance = new FixLog(new TSelf().Name);

        /// <summary>The name of the fix or service, as in its node of settings.cfg.</summary>
        protected abstract string Name { get; }

        /// <summary>The level messages are filtered at, read from the fix's logLevel.</summary>
        public static LogLevel Level
        {
            get => Instance.Level;
            set => Instance.Level = value;
        }

        public static bool IsDebugEnabled => Instance.IsDebugEnabled;

        public static bool IsTraceEnabled => Instance.IsTraceEnabled;

        public static void Error(string message) => Instance.Error(message);

        public static void Warning(string message) => Instance.Warning(message);

        public static void Info(string message) => Instance.Info(message);

        public static void Debug(string message) => Instance.Debug(message);

        public static void Trace(string message) => Instance.Trace(message);
    }
}
