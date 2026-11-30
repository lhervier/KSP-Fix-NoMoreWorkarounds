namespace com.github.lhervier.ksp.nmw.construction.constructiontoolbar
{
    internal sealed class Settings : SettingsBase<Settings, Log>
    {
        /// <summary>
        /// Whether the closed warp-to-morning drawer lets the pointer through to what lies beneath it, the EVA
        /// construction tools among them (see <see cref="ClosedDrawerFilter"/>).
        /// </summary>
        public static bool ClosedDrawerLetsPointerThrough { get; private set; } = true;

        /// <summary>
        /// Whether the EVA construction mode's block moves down below the time display when the next alarm shows
        /// above it (see <see cref="ConstructionBelowAlarm"/>).
        /// </summary>
        public static bool ConstructionModeBelowAlarm { get; private set; } = true;

        protected override void Read(FixNode node)
        {
            ClosedDrawerLetsPointerThrough = node.Bool("closedDrawerLetsPointerThrough", true);
            ConstructionModeBelowAlarm = node.Bool("constructionModeBelowAlarm", true);
        }
    }
}
