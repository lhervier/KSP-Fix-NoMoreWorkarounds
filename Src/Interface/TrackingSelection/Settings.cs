namespace com.github.lhervier.ksp.nmw.ui.trackingselection
{
    internal sealed class Settings : SettingsBase<Settings, Log>
    {
        /// <summary>Whether the rows a rebuild of the list removes leave the list's toggle group at once (see <see cref="RemovedRows"/>).</summary>
        public static bool ReleaseRemovedRows { get; private set; } = true;

        /// <summary>Whether a selected vessel the filters hide gets deselected (see <see cref="HiddenSelection"/>).</summary>
        public static bool DeselectHiddenVessel { get; private set; } = true;

        protected override void Read(FixNode node)
        {
            ReleaseRemovedRows = node.Bool("releaseRemovedRows", true);
            DeselectHiddenVessel = node.Bool("deselectHiddenVessel", true);
        }
    }
}
