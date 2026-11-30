namespace com.github.lhervier.ksp.nmw.construction.groundanchor
{
    /// <summary>Writes to KSP.log for the ground anchor, at its own logLevel: see <see cref="FixLog"/>.</summary>
    internal sealed class Log : LogBase<Log>
    {
        protected override string Name => "GroundAnchor";
    }
}
