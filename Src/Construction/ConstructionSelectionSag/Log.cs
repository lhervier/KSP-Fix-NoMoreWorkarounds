namespace com.github.lhervier.ksp.nmw.construction.constructionselectionsag
{
    /// <summary>Writes to KSP.log for this fix, at its own logLevel: see <see cref="FixLog"/>.</summary>
    internal static class Log
    {
        public static readonly FixLog Instance = new FixLog("ConstructionSelectionSag");

        /// <summary>The level messages are filtered at.</summary>
        public static LogLevel Level
        {
            get => Instance.Level;
            set => Instance.Level = value;
        }

        public static bool IsDebugEnabled => Instance.IsDebugEnabled;

        public static void Error(string message) => Instance.Error(message);

        public static void Warning(string message) => Instance.Warning(message);

        public static void Info(string message) => Instance.Info(message);

        public static void Debug(string message) => Instance.Debug(message);
    }
}
