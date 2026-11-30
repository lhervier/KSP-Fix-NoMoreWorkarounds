namespace com.github.lhervier.ksp.nmw.wheels.damperbounce
{
    /// <summary>
    /// What the player can set in the DamperBounce node of PluginData/settings.cfg. Read once, when KSP starts. The
    /// switch stays where the fix reads it (<see cref="DamperBounce.Enabled"/>).
    /// </summary>
    internal sealed class Settings : SettingsBase<Settings, Log>
    {
        protected override void Read(FixNode node)
        {
            DamperBounce.Enabled = Enabled;
        }
    }
}
