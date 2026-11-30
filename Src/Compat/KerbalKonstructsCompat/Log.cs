namespace com.github.lhervier.ksp.nmw.compat.kerbalkonstructscompat
{
    /// <summary>Writes to KSP.log for the Kerbal Konstructs compatibility, at its own logLevel: see <see cref="FixLog"/>.</summary>
    internal sealed class Log : LogBase<Log>
    {
        protected override string Name => "KerbalKonstructsCompat";
    }
}
