namespace com.github.lhervier.ksp.nmw.wheels.wheelcreep
{
    /// <summary>
    /// What the player can set in the WheelCreep node of PluginData/settings.cfg. Read once, when KSP starts. The
    /// switch of each patch stays with its patch (<see cref="TyreStaticGrip.Enabled"/>,
    /// <see cref="PoseMotion.Enabled"/>, <see cref="TyreResponse.Enabled"/>).
    /// </summary>
    internal sealed class Settings : SettingsBase<Settings, Log>
    {
        protected override void Read(FixNode node)
        {
            TyreStaticGrip.Enabled = node.Bool("staticGrip", TyreStaticGrip.Enabled);
            PoseMotion.Enabled = node.Bool("tyreReadsPoses", PoseMotion.Enabled);
            TyreResponse.Enabled = node.Bool("tyreRespondsInTime", TyreResponse.Enabled);
        }
    }
}
