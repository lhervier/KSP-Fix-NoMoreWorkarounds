namespace com.github.lhervier.ksp.nmw.wheels.terraingrip
{
    /// <summary>
    /// What the player can set in the TerrainGrip node of PluginData/settings.cfg. Read once, when KSP starts. The
    /// switch of each part of the fix stays with it (<see cref="TerrainGripManager.Enabled"/>,
    /// <see cref="AutoFrictionCurve.Enabled"/>, <see cref="TerrainFriction.Enabled"/>).
    /// </summary>
    internal sealed class Settings : SettingsBase<Settings, Log>
    {
        protected override void Read(FixNode node)
        {
            TerrainGripManager.Enabled = node.Bool("terrainGrip", TerrainGripManager.Enabled);
            AutoFrictionCurve.Enabled = node.Bool("kerbinAutoFriction", AutoFrictionCurve.Enabled);
            TerrainFriction.Enabled = node.Bool("terrainFriction", TerrainFriction.Enabled);
        }
    }
}
