namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning
{
    /// <summary>Writes to KSP.log for Fixed Tuning, at its own logLevel: see <see cref="FixLog"/>.</summary>
    internal sealed class Log : LogBase<Log>
    {
        protected override string Name => "FixedTuning";
    }
}
