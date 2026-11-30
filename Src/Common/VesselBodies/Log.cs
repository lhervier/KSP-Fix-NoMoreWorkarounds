namespace com.github.lhervier.ksp.nmw.common.vesselbodies
{
    /// <summary>Writes to KSP.log for the Vessel Bodies service, at its own logLevel: see <see cref="FixLog"/>.</summary>
    internal sealed class Log : LogBase<Log>
    {
        protected override string Name => "VesselBodies";
    }
}
