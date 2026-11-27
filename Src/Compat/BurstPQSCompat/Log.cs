namespace com.github.lhervier.ksp.nmw.compat.burstpqscompat
{
    /// <summary>Writes to KSP.log for the BurstPQS compatibility, at its own logLevel: see <see cref="FixLog"/>.</summary>
    internal static class Log
    {
        public static readonly FixLog Instance = new FixLog("BurstPQSCompat");

        /// <summary>The level messages are filtered at.</summary>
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
