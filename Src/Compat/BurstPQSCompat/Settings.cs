namespace com.github.lhervier.ksp.nmw.compat.burstpqscompat
{
    /// <summary>
    /// What the player can set in the BurstPQSCompat node of PluginData/settings.cfg, a service without a switch: its log
    /// level. Read once, the first time the service is used.
    /// </summary>
    internal sealed class Settings : SettingsBase<Settings, Log>
    {
        protected override bool HasSwitch => false;
    }
}
