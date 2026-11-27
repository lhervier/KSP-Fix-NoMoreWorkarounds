using System;

namespace com.github.lhervier.ksp.nmw.offrails.autostrut
{
    /// <summary>How the mod makes a rebuilt autostrut hold the vessel's original shape.</summary>
    internal enum FixMode
    {
        /// <summary>
        /// The autostrut is set up on the original pose; the stock joint is left as it is. AutoStrutDrift of
        /// KSP Community Fixes, which this replaces, is turned off.
        /// </summary>
        OriginalPose,

        /// <summary>
        /// The lower twist limit of the autostrut is set to its negative, so that AutoStrutDrift of KSP
        /// Community Fixes, left on, can turn the joint back to the original pose. The twist of every autostrut
        /// is then held by its spring, as its bending is, instead of by the limit.
        /// </summary>
        TwistLimitKSPCF,

        /// <summary>
        /// As <see cref="TwistLimitKSPCF"/>, but for every part joint KSP sets up (PartJoint.SetJointLimits): attach
        /// joints and every autostrut, those AutoStrutDrift leaves alone included. Every joint of every vessel
        /// then twists as easily as it bends.
        /// </summary>
        TwistLimit
    }

    /// <summary>
    /// What the player can set in the AutoStrut node of PluginData/settings.cfg. Read once, when KSP starts.
    /// </summary>
    internal static class Settings
    {
        public const string Name = "AutoStrut";

        /// <summary>Whether the fix is on: when off, no patch is installed and KSP Community Fixes is left alone.</summary>
        public static bool Enabled { get; private set; } = true;

        /// <summary>How rebuilt autostruts are fixed.</summary>
        public static FixMode Mode { get; private set; } = FixMode.TwistLimit;

        /// <summary>
        /// Reads the fix's node and applies its log level. A missing node, a missing value or an unknown value
        /// leaves the default: the fix on, the twist limit of every joint fixed, logging at Info.
        /// </summary>
        public static void Load()
        {
            ConfigNode node = SettingsFile.Node(Name);
            Enabled = SettingsFile.ReadFix(node, Name, Log.Instance);
            string mode = node?.GetValue("mode");
            if (mode == null)
            {
                return;
            }
            FixMode parsedMode;
            if (Enum.TryParse(mode, true, out parsedMode) && Enum.IsDefined(typeof(FixMode), parsedMode))
            {
                Mode = parsedMode;
            }
            else
            {
                Log.Warning($"Unknown mode '{mode}' in the {Name} node of {SettingsFile.Path}, using {Mode}");
            }
        }
    }
}
