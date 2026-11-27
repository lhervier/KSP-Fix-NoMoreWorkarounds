namespace com.github.lhervier.ksp.nmw.wheels.wheelcreep
{
    /// <summary>
    /// What the player can set in the WheelCreep node of PluginData/settings.cfg. Read once, when KSP starts. The
    /// switch of each patch stays with its patch (<see cref="TyreStaticGrip.Enabled"/>,
    /// <see cref="PoseMotion.Enabled"/>, <see cref="TyreResponse.Enabled"/>).
    /// </summary>
    internal static class Settings
    {
        public const string Name = "WheelCreep";

        /// <summary>Whether the fix is on: when off, none of its patches is installed.</summary>
        public static bool Enabled { get; private set; } = true;

        /// <summary>
        /// Reads the fix's node and applies its log level. A missing node, a missing value or an unknown value
        /// leaves the default: the fix and its patches on, logging at Info.
        /// </summary>
        public static void Load()
        {
            ConfigNode node = SettingsFile.Node(Name);
            Enabled = SettingsFile.ReadFix(node, Name, Log.Instance);
            TyreStaticGrip.Enabled = SettingsFile.ReadBool(node, Name, "staticGrip", TyreStaticGrip.Enabled,
                Log.Instance);
            PoseMotion.Enabled = SettingsFile.ReadBool(node, Name, "tyreReadsPoses", PoseMotion.Enabled, Log.Instance);
            TyreResponse.Enabled = SettingsFile.ReadBool(node, Name, "tyreRespondsInTime", TyreResponse.Enabled,
                Log.Instance);
        }
    }
}
