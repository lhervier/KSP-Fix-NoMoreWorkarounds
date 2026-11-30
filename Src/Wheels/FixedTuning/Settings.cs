namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning
{
    /// <summary>
    /// What the player can set in the FixedTuning node of PluginData/settings.cfg. Read once, when KSP starts. The
    /// values stay where the fix reads them (<see cref="FixedTuning"/>, <see cref="LegGeometryProbe"/>).
    /// </summary>
    internal sealed class Settings : SettingsBase<Settings, Log>
    {
        protected override void Read(FixNode node)
        {
            FixedTuning.Enabled = Enabled;
            FixedTuning.Compression = node.Float("compression", FixedTuning.Compression);
            FixedTuning.Damping = node.Float("damping", FixedTuning.Damping);
            FixedTuning.TipMargin = node.Float("tipMargin", FixedTuning.TipMargin);
            LegGeometryProbe.Enabled = node.Bool("probeLegGeometry", LegGeometryProbe.Enabled);
        }
    }
}
