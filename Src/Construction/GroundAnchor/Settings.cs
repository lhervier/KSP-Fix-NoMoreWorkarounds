namespace com.github.lhervier.ksp.nmw.construction.groundanchor
{
    internal sealed class Settings : SettingsBase<Settings, Log>
    {
        /// <summary>Whether the anchor's collider is brought down to the bottom of the anchor.</summary>
        public static bool Model { get; private set; } = true;

        /// <summary>Whether a vessel holding an anchor is loaded where it was saved.</summary>
        public static bool VesselLoad { get; private set; } = true;

        /// <summary>Whether an anchor is kept frozen from the moment it is loaded.</summary>
        public static bool Rivet { get; private set; } = true;

        protected override void Read(FixNode node)
        {
            Model = node.Bool("model", true);
            VesselLoad = node.Bool("load", true);
            Rivet = node.Bool("rivet", true);
        }
    }
}
