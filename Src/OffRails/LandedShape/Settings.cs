namespace com.github.lhervier.ksp.nmw.offrails.landedshape
{
    internal sealed class Settings : SettingsBase<Settings, Log>
    {
        /// <summary>
        /// Whether a landed vessel is loaded at the altitude it was saved at, instead of being raised to the height
        /// the terrain is computed at (see <see cref="LandedLoadFix"/>).
        /// </summary>
        public static bool FixLandedLoad { get; private set; } = true;

        /// <summary>
        /// Whether a landed vessel gets back, as it starts moving, the shape its load gave it (see
        /// <see cref="LandedShapeModule"/>).
        /// </summary>
        public static bool KeepLandedShape { get; private set; } = true;

        protected override void Read(FixNode node)
        {
            FixLandedLoad = node.Bool("fixLandedLoad", true);
            KeepLandedShape = node.Bool("keepLandedShape", true);
        }
    }
}
