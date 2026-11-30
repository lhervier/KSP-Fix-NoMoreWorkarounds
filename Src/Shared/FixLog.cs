namespace com.github.lhervier.ksp.nmw
{
    /// <summary>How much a fix writes to KSP.log, from the quietest to the most talkative.</summary>
    internal enum LogLevel
    {
        Error,
        Warning,
        Info,
        Debug,
        Trace
    }

    /// <summary>
    /// Writes to KSP.log for one fix or service, tagged "[NMW/&lt;name&gt;]", filtered by its own <see cref="Level"/>
    /// (each fix has its own logLevel in settings.cfg). Errors are always written.
    /// </summary>
    internal sealed class FixLog
    {
        private readonly string prefix;

        public FixLog(string name)
        {
            Name = name;
            prefix = "[NMW/" + name + "] ";
        }

        /// <summary>The name of the fix or service, as in its node of settings.cfg.</summary>
        public string Name { get; }

        /// <summary>The level messages are filtered at.</summary>
        public LogLevel Level { get; set; } = LogLevel.Info;

        public bool IsDebugEnabled => Level >= LogLevel.Debug;

        public bool IsTraceEnabled => Level >= LogLevel.Trace;

        public void Error(string message)
        {
            UnityEngine.Debug.LogError(prefix + message);
        }

        public void Warning(string message)
        {
            if (Level >= LogLevel.Warning)
            {
                UnityEngine.Debug.LogWarning(prefix + message);
            }
        }

        public void Info(string message)
        {
            if (Level >= LogLevel.Info)
            {
                UnityEngine.Debug.Log(prefix + message);
            }
        }

        public void Debug(string message)
        {
            if (Level >= LogLevel.Debug)
            {
                UnityEngine.Debug.Log(prefix + "[DEBUG] " + message);
            }
        }

        public void Trace(string message)
        {
            if (Level >= LogLevel.Trace)
            {
                UnityEngine.Debug.Log(prefix + "[TRACE] " + message);
            }
        }
    }
}
