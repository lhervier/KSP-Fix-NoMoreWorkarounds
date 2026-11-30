namespace com.github.lhervier.ksp.nmw.ground.rocs
{
    /// <summary>Writes to KSP.log for the surface features, at its own logLevel: see <see cref="FixLog"/>.</summary>
    internal sealed class Log : LogBase<Log>
    {
        protected override string Name => "Rocs";
    }
}
