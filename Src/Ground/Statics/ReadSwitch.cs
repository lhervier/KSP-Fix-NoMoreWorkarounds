namespace com.github.lhervier.ksp.nmw.ground.statics
{
    /// <summary>
    /// Reads, for the statics fix, the switches of the patches it installs in other mods, each from the node of its
    /// compatibility (the Settings of compat.kopernicuscompat, compat.kerbalkonstructscompat and
    /// compat.realsolarsystemcompat).
    /// </summary>
    internal static class ReadSwitch
    {
        public static bool Kopernicus()
        {
            compat.kopernicuscompat.Settings.Load();
            return compat.kopernicuscompat.Settings.Enabled;
        }

        public static bool KerbalKonstructs()
        {
            compat.kerbalkonstructscompat.Settings.Load();
            return compat.kerbalkonstructscompat.Settings.Enabled;
        }

        public static bool RealSolarSystem()
        {
            compat.realsolarsystemcompat.Settings.Load();
            return compat.realsolarsystemcompat.Settings.Enabled;
        }
    }
}
