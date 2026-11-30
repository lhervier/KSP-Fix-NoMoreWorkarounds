namespace com.github.lhervier.ksp.nmw.ground.scatter
{
    /// <summary>Writes to KSP.log for the scatter, at its own logLevel: see <see cref="FixLog"/>.</summary>
    internal sealed class Log : LogBase<Log>
    {
        protected override string Name => "Scatter";
    }
}
