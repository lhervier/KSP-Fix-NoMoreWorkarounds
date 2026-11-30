namespace com.github.lhervier.ksp.nmw.construction.constructionlaser
{
    /// <summary>Writes to KSP.log for this fix, at its own logLevel: see <see cref="FixLog"/>.</summary>
    internal sealed class Log : LogBase<Log>
    {
        protected override string Name => "ConstructionLaser";
    }
}
