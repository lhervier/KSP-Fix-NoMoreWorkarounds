namespace com.github.lhervier.ksp.nmw.compat.kopernicuscompat
{
    /// <summary>Writes to KSP.log for the Kopernicus compatibility, at its own logLevel: see <see cref="FixLog"/>.</summary>
    internal sealed class Log : LogBase<Log>
    {
        protected override string Name => "KopernicusCompat";
    }
}
