namespace com.github.lhervier.ksp.nmw.wheels.tyrelag
{
    /// <summary>
    /// What the player can set in the TyreLag node of PluginData/settings.cfg. Read once, when KSP starts, by this
    /// fix's installer or by Wheel Creep's, whichever comes first. The switch stays where the fix reads it
    /// (<see cref="TyreResponse.Enabled"/>).
    /// </summary>
    internal sealed class Settings : SettingsBase<Settings, Log>
    {
        protected override void Read(FixNode node)
        {
            TyreResponse.Enabled = Enabled;
        }
    }
}
