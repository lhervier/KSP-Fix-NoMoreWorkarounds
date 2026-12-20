using System.Collections.Generic;
using UnityEngine;
using VehiclePhysics;
using com.github.lhervier.ksp.nmw.common.vesselbodies;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.pieces
{
    /// <summary>
    /// Watches the suspensions of the active vessel once it stands still on the ground, and tells when some are set
    /// far off for what they carry: too stiff (they hardly sink) or too soft (they sink near or onto their end-stops).
    /// A leg folded or off the ground is left out; a wheel bumping while the vessel moves or touches down is not a
    /// warning: the vessel must stand still for <see cref="StillSeconds"/>, its springs done changing, and each leg is
    /// judged on its compression averaged over that time. One warning per landing: it is armed again when the vessel leaves the ground, another
    /// vessel becomes active, or a spring changes.
    /// </summary>
    internal class SuspensionWatch
    {
        /// <summary>
        /// Under this compression, a leg is too stiff: a spring set for a far heavier load or gravity. The wheel collider
        /// keeps its rest point at 10 % of the travel at least (VPWheelCollider): even a spring far too stiff reads 10 to
        /// 12 %, never under. A rover set on Kerbin for 33 % sinks about 14 % on the Mun.
        /// </summary>
        public const float StiffBelow = 0.15f;
        /// <summary>Over this compression, a leg is too soft: near or on its end-stop.</summary>
        public const float SoftAbove = 0.9f;
        /// <summary>The speed over the ground under which the vessel stands still, in m/s.</summary>
        public const double StillBelow = 0.3;
        /// <summary>How long the vessel must stand still before its legs are judged, in s.</summary>
        public const float StillSeconds = 3f;

        /// <summary>The legs found too stiff and too soft at the last judgement; both 0 when all is well or nothing is
        /// judged.</summary>
        public int Stiff { get; private set; }
        public int Soft { get; private set; }

        /// <summary>Whether a warning stands: some legs judged too stiff or too soft, and the vessel still on the
        /// ground.</summary>
        public bool Warning => Stiff + Soft > 0;

        private Vessel vessel;
        private float stillSince = -1f;
        private string springs = "";
        private bool told;
        private readonly Dictionary<ModuleSuspensionTuning, List<float>> samples =
            new Dictionary<ModuleSuspensionTuning, List<float>>();

        /// <summary>
        /// Reads the active vessel once, at a physics step; returns true the first time a warning is found for this
        /// landing, for the caller to tell the player.
        /// </summary>
        public bool Step(Vessel active)
        {
            if (active != vessel)
            {
                vessel = active;
                Rearm();
            }
            if (vessel == null || !vessel.loaded || vessel.packed || !vessel.Landed || vessel.srfSpeed > StillBelow)
            {
                // Off the ground, or moving: start again from the next stop.
                if (vessel == null || !vessel.Landed)
                {
                    Rearm();
                }
                stillSince = -1f;
                samples.Clear();
                Stiff = Soft = 0;
                return false;
            }
            List<ModuleSuspensionTuning> tunings = FixedTuning.TuningsOf(vessel.parts);
            string now = Springs(tunings);
            if (now != springs)
            {
                // A spring changed: judge the vessel afresh.
                springs = now;
                Rearm();
            }
            float time = Time.time;
            // A spring still on its ramp (FixedTuning): judge the legs once they hold their new spring, not on a mean
            // of the old and the new.
            if (FixedTuning.RampLeft(tunings) > 0f)
            {
                stillSince = -1f;
                samples.Clear();
                return false;
            }
            if (stillSince < 0f)
            {
                stillSince = time;
            }
            foreach (ModuleSuspensionTuning t in tunings)
            {
                float compression;
                if (!Grounded(t, out compression))
                {
                    continue;
                }
                List<float> list;
                if (!samples.TryGetValue(t, out list))
                {
                    list = new List<float>();
                    samples[t] = list;
                }
                list.Add(compression);
            }
            if (time - stillSince < StillSeconds)
            {
                return false;
            }
            Judge();
            stillSince = time;
            samples.Clear();
            if (Warning && !told)
            {
                told = true;
                return true;
            }
            return false;
        }

        private void Judge()
        {
            int stiff = 0, soft = 0;
            foreach (KeyValuePair<ModuleSuspensionTuning, List<float>> leg in samples)
            {
                if (leg.Value.Count == 0)
                {
                    continue;
                }
                float sum = 0f;
                foreach (float c in leg.Value)
                {
                    sum += c;
                }
                float mean = sum / leg.Value.Count;
                if (mean < StiffBelow)
                {
                    stiff++;
                }
                else if (mean > SoftAbove)
                {
                    soft++;
                }
            }
            Stiff = stiff;
            Soft = soft;
        }

        private void Rearm()
        {
            told = false;
            stillSince = -1f;
            samples.Clear();
            Stiff = Soft = 0;
        }

        /// <summary>Whether the suspension's wheel is down and on the ground, and how deep it sinks (0 to 1).</summary>
        private static bool Grounded(ModuleSuspensionTuning t, out float compression)
        {
            compression = 0f;
            ModuleWheels.ModuleWheelSuspension s = t.Suspension;
            KSPWheelController wheel = s != null ? WheelContacts.Controller(s) : null;
            if (wheel == null || !wheel.enabled || wheel.wheelState == null || wheel.wheelState.Length == 0 ||
                wheel.wheelState[0].wheelCol == null)
            {
                return false;
            }
            WheelHit hit;
            float travel;
            if (!WheelContacts.Read(wheel.wheelState[0].wheelCol, out hit, out travel, out compression) || travel <= 0f)
            {
                return false;
            }
            return true;
        }

        /// <summary>What tells one set of springs from another.</summary>
        private static string Springs(List<ModuleSuspensionTuning> tunings)
        {
            System.Text.StringBuilder sb = new System.Text.StringBuilder();
            foreach (ModuleSuspensionTuning t in tunings)
            {
                sb.Append(t.springRate.ToString("0.###")).Append(';');
            }
            return sb.ToString();
        }
    }
}
