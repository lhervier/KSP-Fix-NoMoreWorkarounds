namespace com.github.lhervier.ksp.nmw.wheels.liftedwheelcontact
{
    /// <summary>
    /// What the player can set in the LiftedWheelContact node of PluginData/settings.cfg. Read once, when KSP starts.
    /// The switch stays where the fix reads it (<see cref="LiftedWheelContact.Enabled"/>).
    /// </summary>
    internal sealed class Settings : SettingsBase<Settings, Log>
    {
        protected override void Read(FixNode node)
        {
            LiftedWheelContact.Enabled = Enabled;
        }
    }
}
