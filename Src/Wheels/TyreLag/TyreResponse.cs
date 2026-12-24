using System.Reflection;
using HarmonyLib;

namespace com.github.lhervier.ksp.nmw.wheels.tyrelag
{
    /// <summary>
    /// Makes the tyre of every wheel answer a slide as fast as the stock wheels do.
    /// <para>
    /// Vehicle Physics Pro smooths the tyre force before applying it (VehicleBase.ApplyTireForce): at each step, the force
    /// applied only goes tireForceSharpness x step of the way towards the force the tyre worked out, which lags it by
    /// about 1 / tireForceSharpness seconds. KSP hands every wheel the smoothing of its part (ModuleWheelBase.wheelSetup):
    /// 10 by default, about 0.1 s, but 1 for the LT-05 landing leg, whose config sets it, about a second. A tyre that
    /// answers a slide a second late keeps pushing a vessel that already stopped: a probe on three LT-05 shoved sideways
    /// slides away, then is thrown back, and the static grip of Wheel Creep (<see cref="wheelcreep.TyreStaticGrip"/>), a spring
    /// acting that late, would feed energy into a vessel instead of taking it out.
    /// </para>
    /// <para>
    /// The fix gives every wheel whose smoothing is slower than <see cref="LeastSharpness"/> that smoothing, before KSP
    /// hands it to VPP. tireForceSharpness is read from the part's config and never saved: the change lasts as long as
    /// the part.
    /// </para>
    /// </summary>
    public static class TyreResponse
    {
        /// <summary>Whether the fix runs at all (settings.cfg, enabled of the TyreLag node).</summary>
        public static bool Enabled = true;

        /// <summary>
        /// The least tyre force smoothing the fix leaves a wheel: the default of ModuleWheelBase, which every stock wheel
        /// keeps but the LT-05 leg.
        /// </summary>
        public const float LeastSharpness = 10f;

        private static readonly MethodInfo WheelSetup =
            AccessTools.DeclaredMethod(typeof(ModuleWheelBase), "wheelSetup");

        /// <summary>Patches the step where KSP hands a wheel's settings to VPP.</summary>
        /// <exception cref="System.MissingMemberException">ModuleWheelBase.wheelSetup is missing from the game.</exception>
        public static void Install(Harmony harmony)
        {
            if (WheelSetup == null)
            {
                throw new System.MissingMemberException("ModuleWheelBase.wheelSetup");
            }
            harmony.Patch(WheelSetup, prefix: new HarmonyMethod(typeof(TyreResponse), nameof(WheelSetupPrefix)));
        }

        /// <summary>
        /// Gives a wheel whose tyre force smoothing is slower than <see cref="LeastSharpness"/> that smoothing, before
        /// KSP hands it to VPP.
        /// </summary>
        private static void WheelSetupPrefix(ModuleWheelBase __instance)
        {
            if (__instance.tireForceSharpness < LeastSharpness)
            {
                __instance.tireForceSharpness = LeastSharpness;
            }
        }
    }
}
