namespace com.github.lhervier.ksp.nmw.construction.constructionwarpfall
{
    /// <summary>
    /// What the player can set in the ConstructionWarpFall node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "ConstructionWarpFall";

        /// <summary>Whether the fix is on: when off, none of its patches is installed.</summary>
        public static bool Enabled { get; private set; } = true;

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

        /// <summary>
        /// Reads the fix's node and applies its log level. A missing node, a missing value or an unknown value
        /// leaves the default: the fix and its patches on, logging at Info.
        /// </summary>
        public static void Load()
        {
            ConfigNode node = SettingsFile.Node(Name);
            Enabled = SettingsFile.ReadFix(node, Name, Log.Instance);
            PhysicslessPartsStayStill = SettingsFile.ReadBool(node, Name, "physicslessPartsStayStill", true, Log.Instance);
            OrphanRigidbodiesRemoved = SettingsFile.ReadBool(node, Name, "orphanRigidbodiesRemoved", true, Log.Instance);
        }
    }
}
