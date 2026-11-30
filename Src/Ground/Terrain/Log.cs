namespace com.github.lhervier.ksp.nmw.ground.terrain
{
    /// <summary>Writes to KSP.log for the terrain, at its own logLevel: see <see cref="FixLog"/>.</summary>
    internal sealed class Log : LogBase<Log>
    {
        protected override string Name => "Terrain";
    }
}
