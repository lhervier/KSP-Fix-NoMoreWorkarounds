namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning
{
    /// <summary>
    /// What the player can set in the FixedTuning node of PluginData/settings.cfg. Read once, when KSP starts. The
    /// values stay where the fix reads them (<see cref="FixedTuning"/>, <see cref="LegGeometryProbe"/>).
    /// </summary>
    internal static class Settings
    {
        public const string Name = "FixedTuning";

        /// <summary>
        /// Reads the fix's node and applies its log level. A missing node, a missing value or an unknown value
        /// leaves the default: the fix on, logging at Info, the values of <see cref="FixedTuning"/>.
        /// </summary>
        public static void Load()
        {
            ConfigNode node = SettingsFile.Node(Name);
            FixedTuning.Enabled = SettingsFile.ReadFix(node, Name, Log.Instance);
            FixedTuning.Compression = SettingsFile.ReadFloat(node, Name, "compression", FixedTuning.Compression,
                Log.Instance);
            FixedTuning.Damping = SettingsFile.ReadFloat(node, Name, "damping", FixedTuning.Damping, Log.Instance);
            FixedTuning.TipMargin = SettingsFile.ReadFloat(node, Name, "tipMargin", FixedTuning.TipMargin,
                Log.Instance);
            LegGeometryProbe.Enabled = SettingsFile.ReadBool(node, Name, "probeLegGeometry", LegGeometryProbe.Enabled,
                Log.Instance);
        }
    }
}
