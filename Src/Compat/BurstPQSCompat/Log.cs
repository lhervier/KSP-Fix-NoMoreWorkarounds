namespace com.github.lhervier.ksp.nmw.compat.burstpqscompat
{
    /// <summary>Writes to KSP.log for the BurstPQS compatibility, at its own logLevel: see <see cref="FixLog"/>.</summary>
    internal sealed class Log : LogBase<Log>
    {
        protected override string Name => "BurstPQSCompat";
    }
}
