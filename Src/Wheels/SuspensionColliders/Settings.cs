namespace com.github.lhervier.ksp.nmw.wheels.suspensioncolliders
{
    /// <summary>
    /// What the player can set in the SuspensionColliders node of PluginData/settings.cfg. Read once, when KSP starts.
    /// The switch stays where the fix reads it (<see cref="SuspensionColliders.Enabled"/>).
    /// </summary>
    internal sealed class Settings : SettingsBase<Settings, Log>
    {
        protected override void Read(FixNode node)
        {
            SuspensionColliders.Enabled = Enabled;
        }
    }
}
