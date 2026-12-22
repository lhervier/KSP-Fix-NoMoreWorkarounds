namespace com.github.lhervier.ksp.nmw.wheels.steeringscrub
{
    /// <summary>
    /// What the player can set in the SteeringScrub node of PluginData/settings.cfg. Read once, when KSP starts, by this
    /// fix's installer. The switch stays where the fix reads it (<see cref="TurnGeometry.Enabled"/>).
    /// </summary>
    internal sealed class Settings : SettingsBase<Settings, Log>
    {
        protected override void Read(FixNode node)
        {
            TurnGeometry.Enabled = Enabled;
        }
    }
}
