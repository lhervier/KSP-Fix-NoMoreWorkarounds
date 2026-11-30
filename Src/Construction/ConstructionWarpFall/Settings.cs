namespace com.github.lhervier.ksp.nmw.construction.constructionwarpfall
{
    internal sealed class Settings : SettingsBase<Settings, Log>
    {
        /// <summary>
        /// Whether the physicsless parts stay in place when a vessel comes off rails while a part is held in EVA
        /// construction mode (see <see cref="PhysicslessPartsStayStill"/>).
        /// </summary>
        public static bool PhysicslessPartsStayStill { get; private set; } = true;

        /// <summary>
        /// Whether the Rigidbodies the stock code leaves on the physicsless parts, when a held part is released with
        /// the construction panel already closed, are removed instead of only being kept kinematic. Only read when
        /// <see cref="PhysicslessPartsStayStill"/> is on.
        /// </summary>
        public static bool OrphanRigidbodiesRemoved { get; private set; } = true;

        protected override void Read(FixNode node)
        {
            PhysicslessPartsStayStill = node.Bool("physicslessPartsStayStill", true);
            OrphanRigidbodiesRemoved = node.Bool("orphanRigidbodiesRemoved", true);
        }
    }
}
