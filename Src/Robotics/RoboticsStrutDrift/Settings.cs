namespace com.github.lhervier.ksp.nmw.robotics.roboticsstrutdrift
{
    internal sealed class Settings : SettingsBase<Settings, Log>
    {
        /// <summary>
        /// Whether a strut or fuel line saved in flight keeps its end on its target in the vessel's saved shape
        /// (see <see cref="StrutEndFollowsShape"/>).
        /// </summary>
        public static bool StrutEndFollowsShape { get; private set; } = true;

        /// <summary>
        /// Whether the joint of a strut keeps, from one load to the next, the rest shape it was first built on
        /// (see <see cref="StrutKeepsRestShape"/>).
        /// </summary>
        public static bool StrutKeepsRestShape { get; private set; } = true;

        protected override void Read(FixNode node)
        {
            StrutEndFollowsShape = node.Bool("strutEndFollowsShape", true);
            StrutKeepsRestShape = node.Bool("strutKeepsRestShape", true);
        }
    }
}
