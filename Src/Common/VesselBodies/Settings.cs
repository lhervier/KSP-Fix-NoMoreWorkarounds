namespace com.github.lhervier.ksp.nmw.common.vesselbodies
{
    /// <summary>
    /// What the player can set in the VesselBodies node of PluginData/settings.cfg, a service without a switch. Read
    /// once, when KSP starts.
    /// </summary>
    internal sealed class Settings : SettingsBase<Settings, Log>
    {
        protected override bool HasSwitch => false;

        protected override void Read(FixNode node)
        {
            CostMeasure.Enabled = node.Bool("measureCost", CostMeasure.Enabled);
        }
    }
}
