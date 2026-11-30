namespace com.github.lhervier.ksp.nmw.stockworkarounds.lonepartmass
{
    /// <summary>Writes to KSP.log for the lone part mass fix, at its own logLevel: see <see cref="FixLog"/>.</summary>
    internal sealed class Log : LogBase<Log>
    {
        protected override string Name => "LonePartMass";
    }
}
