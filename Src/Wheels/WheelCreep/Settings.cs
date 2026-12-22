namespace com.github.lhervier.ksp.nmw.wheels.wheelcreep
{
    /// <summary>
    /// What the player can set in the WheelCreep node of PluginData/settings.cfg. Read once, when KSP starts. The
    /// switch stays where the fix reads it (<see cref="TyreStaticGrip.Enabled"/>).
    /// </summary>
    internal sealed class Settings : SettingsBase<Settings, Log>
    {
        protected override void Read(FixNode node)
        {
            TyreStaticGrip.Enabled = Enabled;
        }
    }
}
