using System;
using HarmonyLib;
using ModuleWheels;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.offrails.wheelclearance
{
    /// <summary>
    /// Counts the tyres of a vessel in its lowest point, when KSP puts it back onto the ground.
    /// <para>Stock: Vessel.CheckGroundCollision sets a vessel down by Vessel.getLowestPoint, how far its lowest
    /// collider reaches below its root along the ground's normal. A WheelCollider has empty bounds, so a wheel only
    /// counts by its centre, and any solid collider that reaches below that centre is taken instead. Its radius is
    /// made up for afterwards, by the name of the collider taken: the radius and 0.15 m for "WheelCollider", 0.15 m
    /// for "collisionEnhancer", nothing for any other name. A wheel whose solid collider has another name (the fixed
    /// landing gear, the wheels ReStock remodels) is set down with its tyre in the ground.</para>
    /// <para>Fix: once stock has its lowest point, the foot of each tyre is measured the same way, and the lower of
    /// the two is kept. A vessel is never set down lower than stock does, and a vessel whose tyres stock already
    /// clears is set down exactly where stock does.</para>
    /// </summary>
    internal static class LowestTyre
    {
        /// <summary>Applies the patch. Throws when it cannot be applied: nothing is patched then.</summary>
        public static void Install(Harmony harmony)
        {
            harmony.Patch(AccessTools.DeclaredMethod(typeof(Vessel), "getLowestPoint"),
                postfix: new HarmonyMethod(typeof(LowestTyre), nameof(GetLowestPointPostfix)));
        }

        /// <param name="__result">How far the vessel reaches below its root, along the ground's normal, in
        /// metres.</param>
        private static void GetLowestPointPostfix(Vessel __instance, RaycastHit ___groundCollisionHit, ref float __result)
        {
            try
            {
                float stock = __result;
                Part lowestPart = null;
                Vector3 normal = ___groundCollisionHit.normal;
                Vector3 root = __instance.transform.position;
                foreach (Part part in __instance.parts)
                {
                    foreach (ModuleWheelBase module in part.FindModulesImplementing<ModuleWheelBase>())
                    {
                        if (!HasTyreOut(part, module))
                        {
                            Log.Debug($"{part.partInfo.name}: retracted or broken, not measured");
                            continue;
                        }
                        float reach = Vector3.Dot(root - TyreFoot(part, module), normal);
                        Log.Debug($"{part.partInfo.name}: tyre {reach:F3} m below the root, stock's lowest point {stock:F3} m");
                        if (reach > __result)
                        {
                            __result = reach;
                            lowestPart = part;
                        }
                    }
                }
                if (lowestPart != null)
                {
                    Log.Info($"{__instance.GetDisplayName()}: set down {__result - stock:F3} m higher than stock, on the tyre of {lowestPart.partInfo.name}");
                }
            }
            catch (Exception e)
            {
                Log.Error($"Could not measure the tyres of {__instance.GetDisplayName()}, set down as stock does: {e}");
            }
        }

        /// <summary>Whether the wheel will stand on its tyre once KSP has built it: not while its gear is retracted, nor
        /// once it is broken.</summary>
        private static bool HasTyreOut(Part part, ModuleWheelBase module)
        {
            // The wheel is only built after the vessel is set down: the wheel's own switches are not set yet, so its
            // modules are asked, with the tests they set those switches by.
            if (module.wheelColliderHost == null || module.InopSystems.HasType(WheelSubsystem.SystemTypes.WheelCollider))
            {
                return false;
            }
            ModuleWheelDeployment deployment = part.FindModuleImplementing<ModuleWheelDeployment>();
            if (deployment != null && deployment.Position < deployment.TsubSys)
            {
                return false;
            }
            ModuleWheelDamage damage = part.FindModuleImplementing<ModuleWheelDamage>();
            return damage == null || !damage.isDamaged;
        }

        /// <summary>The foot of the tyre, in world space, as KSP will build the wheel (ModuleWheelBase.wheelSetup). The
        /// suspension casts a ray down its own axis, and the tyre meets the ground at the end of it: on a vessel lying
        /// on its side or its back, that point is not under the wheel, and does not make the vessel stand
        /// higher.</summary>
        private static Vector3 TyreFoot(Part part, ModuleWheelBase module)
        {
            Transform host = module.wheelColliderHost;
            // A gear or a leg that deploys has its wheel moved onto the target of its animation when it is built.
            ModuleWheelDeployment deployment = part.FindModuleImplementing<ModuleWheelDeployment>();
            if (deployment != null && !string.IsNullOrEmpty(deployment.deployTargetTransformName))
            {
                host = part.FindModelTransform(deployment.deployTargetTransformName) ?? host;
            }
            Vector3 centre = host.position + host.rotation * (module.center * part.rescaleFactor);
            return centre - host.up * (module.radius * part.rescaleFactor);
        }
    }
}
