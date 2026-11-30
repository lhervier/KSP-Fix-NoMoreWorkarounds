namespace com.github.lhervier.ksp.nmw.wheels.suspensioncolliders
{
    /// <summary>Writes to KSP.log for Suspension Colliders, at its own logLevel: see <see cref="FixLog"/>.</summary>
    internal sealed class Log : LogBase<Log>
    {
        protected override string Name => "SuspensionColliders";
    }
}
