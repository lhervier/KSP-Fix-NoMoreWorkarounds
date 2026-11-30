namespace com.github.lhervier.ksp.nmw.ground.statics
{
    /// <summary>Writes to KSP.log for the statics, at its own logLevel: see <see cref="FixLog"/>.</summary>
    internal sealed class Log : LogBase<Log>
    {
        protected override string Name => "Statics";
    }
}
