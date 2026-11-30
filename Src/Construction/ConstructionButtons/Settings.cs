namespace com.github.lhervier.ksp.nmw.construction.constructionbuttons
{
    internal sealed class Settings : SettingsBase<Settings, Log>
    {
        /// <summary>
        /// Whether the snap button of the EVA construction mode shows the step actually in use (see
        /// <see cref="constructionbuttons.SnapIcon"/>).
        /// </summary>
        public static bool SnapIcon { get; private set; } = true;

        /// <summary>
        /// Whether the coordinate space button of the EVA construction mode reads, translated, the space actually in
        /// use (see <see cref="constructionbuttons.CoordSpaceLabel"/>).
        /// </summary>
        public static bool CoordSpaceLabel { get; private set; } = true;

        protected override void Read(FixNode node)
        {
            SnapIcon = node.Bool("snapIcon", true);
            CoordSpaceLabel = node.Bool("coordSpaceLabel", true);
        }
    }
}
