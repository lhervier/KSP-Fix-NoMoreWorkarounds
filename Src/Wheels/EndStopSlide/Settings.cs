namespace com.github.lhervier.ksp.nmw.wheels.endstopslide
{
    /// <summary>
    /// What the player can set in the EndStopSlide node of PluginData/settings.cfg. Read once, when KSP starts. The
    /// switch stays where the fix reads it (<see cref="EndStopSlide.Enabled"/>).
    /// </summary>
    internal sealed class Settings : SettingsBase<Settings, Log>
    {
        protected override void Read(FixNode node)
        {
            EndStopSlide.Enabled = Enabled;
        }
    }
}
