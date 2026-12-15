namespace com.github.lhervier.ksp.nmw.construction.constructiondrift
{
    internal sealed class Settings : SettingsBase<Settings, Log>
    {
        /// <summary>
        /// Whether a part moved, rotated or attached in EVA construction mode keeps the pose it was given against its
        /// parent, instead of one that holds the bend of the rest of the vessel (see <see cref="PoseFromParent"/>).
        /// </summary>
        public static bool PoseFromParent { get; private set; } = true;

        /// <summary>
        /// Whether a part released in EVA construction mode stays still until its joint to its parent exists, instead
        /// of falling for one physics step (see <see cref="HeldUntilJointed"/>).
        /// </summary>
        public static bool HeldUntilJointed { get; private set; } = true;

        protected override void Read(FixNode node)
        {
            PoseFromParent = node.Bool("poseFromParent", true);
            HeldUntilJointed = node.Bool("heldUntilJointed", true);
        }
    }
}
