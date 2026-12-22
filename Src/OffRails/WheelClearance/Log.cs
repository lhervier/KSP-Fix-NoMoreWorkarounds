namespace com.github.lhervier.ksp.nmw.offrails.wheelclearance
{
    /// <summary>Writes to KSP.log for Wheel Clearance, at its own logLevel: see <see cref="FixLog"/>.</summary>
    internal sealed class Log : LogBase<Log>
    {
        protected override string Name => "WheelClearance";
    }
}
