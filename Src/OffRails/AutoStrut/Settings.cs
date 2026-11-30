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

    internal sealed class Settings : SettingsBase<Settings, Log>
    {
        /// <summary>How rebuilt autostruts are fixed.</summary>
        public static FixMode Mode { get; private set; } = FixMode.TwistLimit;

        protected override void Read(FixNode node)
        {
            Mode = node.Enum("mode", Mode);
        }
    }
}
