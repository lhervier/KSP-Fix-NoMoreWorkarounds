namespace com.github.lhervier.ksp.nmw.construction.constructiondrift
{
    /// <summary>Writes to KSP.log for this fix, at its own logLevel: see <see cref="FixLog"/>.</summary>
    internal sealed class Log : LogBase<Log>
    {
        protected override string Name => "ConstructionDrift";
    }
}
