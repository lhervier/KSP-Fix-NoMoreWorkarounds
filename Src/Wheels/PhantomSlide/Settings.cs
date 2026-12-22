namespace com.github.lhervier.ksp.nmw.wheels.phantomslide
{
    /// <summary>
    /// What the player can set in the PhantomSlide node of PluginData/settings.cfg. Read once, when KSP starts, by this
    /// fix's installer or by Wheel Creep's, whichever comes first. The switch stays where the fix reads it
    /// (<see cref="PoseMotion.Enabled"/>).
    /// </summary>
    internal sealed class Settings : SettingsBase<Settings, Log>
    {
        protected override void Read(FixNode node)
        {
            PoseMotion.Enabled = Enabled;
        }
    }
}
