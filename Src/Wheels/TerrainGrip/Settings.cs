namespace com.github.lhervier.ksp.nmw.wheels.terraingrip
{
    /// <summary>
    /// What the player can set in the TerrainGrip node of PluginData/settings.cfg. Read once, when KSP starts. The
    /// switch of each part of the fix stays with it (<see cref="TerrainGripManager.Enabled"/>,
    /// <see cref="AutoFrictionCurve.Enabled"/>, <see cref="TerrainFriction.Enabled"/>).
    /// </summary>
    internal static class Settings
    {
        public const string Name = "TerrainGrip";

        /// <summary>Whether the fix is on: when off, none of its parts is installed.</summary>
        public static bool Enabled { get; private set; } = true;

        /// <summary>
        /// Reads the fix's node and applies its log level. A missing node, a missing value or an unknown value
        /// leaves the default: the fix and its parts on, logging at Info.
        /// </summary>
        public static void Load()
        {
            ConfigNode node = SettingsFile.Node(Name);
            Enabled = SettingsFile.ReadFix(node, Name, Log.Instance);
            TerrainGripManager.Enabled = SettingsFile.ReadBool(node, Name, "terrainGrip", TerrainGripManager.Enabled,
                Log.Instance);
            AutoFrictionCurve.Enabled = SettingsFile.ReadBool(node, Name, "kerbinAutoFriction",
                AutoFrictionCurve.Enabled, Log.Instance);
            TerrainFriction.Enabled = SettingsFile.ReadBool(node, Name, "terrainFriction", TerrainFriction.Enabled,
                Log.Instance);
        }
    }
}
