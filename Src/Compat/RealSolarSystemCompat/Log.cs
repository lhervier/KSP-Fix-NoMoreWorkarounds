namespace com.github.lhervier.ksp.nmw.compat.realsolarsystemcompat
{
    /// <summary>Writes to KSP.log for the Real Solar System compatibility, at its own logLevel: see <see cref="FixLog"/>.</summary>
    internal sealed class Log : LogBase<Log>
    {
        protected override string Name => "RealSolarSystemCompat";
    }
}
