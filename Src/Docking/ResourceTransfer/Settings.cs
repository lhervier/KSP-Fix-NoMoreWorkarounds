namespace com.github.lhervier.ksp.nmw.docking.resourcetransfer
{
    internal sealed class Settings : SettingsBase<Settings, Log>
    {
        /// <summary>Whether a transfer that nothing flows through any more is stopped (see <see cref="IdleTransferStop"/>).</summary>
        public static bool StopIdleTransfers { get; private set; } = true;

        /// <summary>Whether every transfer control is linked with those of the other open windows (see <see cref="TransferLinks"/>).</summary>
        public static bool LinkAllTransfers { get; private set; } = true;

        protected override void Read(FixNode node)
        {
            StopIdleTransfers = node.Bool("stopIdleTransfers", true);
            LinkAllTransfers = node.Bool("linkAllTransfers", true);
        }
    }
}
