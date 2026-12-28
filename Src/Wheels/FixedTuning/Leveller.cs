using System;
using System.Collections;
using System.Collections.Generic;
using System.Globalization;
using ModuleWheels;
using UnityEngine;
using VehiclePhysics;
using com.github.lhervier.ksp.shared;
using com.github.lhervier.ksp.nmw.common.vesselbodies;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning
{
    /// <summary>
    /// Levels a vessel standing still on the ground: turns its control point as close to parallel to the ground under the
    /// wheels as its suspensions can, the chosen ones sinking on average to the compression asked for and each within
    /// [<see cref="LeastSink"/>, <see cref="MostSink"/>] of its travel. On a flat ground, its navball then shows the
    /// horizon, wings level; on a slope, the slope: straightened there, it would need springs several times stiffer on
    /// one side, and lean once back on the flat. "Control from here" chooses the control point. A rigid vessel on the ground has three ways to move, up and down, pitch and
    /// roll: this asks for those three, which any number of wheels can give, where the same compression at every wheel
    /// cannot be reached as soon as one is mounted higher than the others.
    /// Each pass measures, over a second, the load and the compression of each chosen suspension whose wheel touches
    /// the ground; finds how far each should sink (<see cref="Posture"/>) and what it should carry, the load they carry
    /// together shared as evenly as its balance allows (<see cref="ShareLoads"/>); gives each the spring for both; and
    /// waits for the vessel to settle. It ends once every wheel is there, after <see cref="MaxPasses"/> passes, or when
    /// a pass no longer brings it closer: it then puts back the best springs it found. A suspension whose wheel does not
    /// touch is left as it is.
    /// </summary>
    internal class Leveller : MonoBehaviour
    {
        /// <summary>Physics steps a measure is averaged over.</summary>
        public static int SampleSteps = 50;

        /// <summary>Physics steps left for the vessel to settle after its springs change.</summary>
        public static int SettleSteps = 100;

        /// <summary>The most measures, and settings, a levelling makes.</summary>
        public static int MaxPasses = 5;

        /// <summary>How far from its target, in fraction of the travel, a wheel counts as levelled.</summary>
        public static float Tolerance = 0.03f;

        /// <summary>How far from the even share, in fraction of the mean load, a wheel may carry once levelled.</summary>
        private const double ShareTolerance = 0.2;

        /// <summary>The least and the most a wheel may sink to bring the control point parallel to the ground, in fraction of its travel.
        /// </summary>
        private const double LeastSink = 0.2;
        private const double MostSink = 0.6;

        /// <summary>The control point's angle to the ground, in degrees, up to which it counts as parallel to it.</summary>
        private const double AngleTolerance = 0.5;

        /// <summary>The slope of the ground, in degrees, from which the end of the levelling tells it: the navball shows it.
        /// </summary>
        private const float SlopeTold = 1f;

        /// <summary>A pass that leaves more than this part of the best error so far no longer brings the vessel closer.
        /// </summary>
        private const double Progress = 0.7;

        /// <summary>Compression from which a wheel is taken as on its end-stop, where the spring's force says little.
        /// </summary>
        private const float Bottomed = 0.97f;

        /// <summary>Slope, in degrees, and distance of a contact to the plane of the others, in m, from which the
        /// levelling warns that the vessel will not stand level on a flat ground.</summary>
        private const float SlopeWarning = 5f;
        private const float FlatnessWarning = 0.05f;

        /// <summary>The levelling running, or the last one of the scene; null before any.</summary>
        public static Leveller Current { get; private set; }

        /// <summary>Whether the levelling is still measuring or waiting.</summary>
        public bool Running { get; private set; }

        /// <summary>Where the levelling is, or how it ended, in English: for the log and the scripts.</summary>
        public string Status { get; private set; } = "";

        /// <summary>The same, in the game's language: for the window.</summary>
        public string Shown { get; private set; } = "";

        /// <summary>Why the last <see cref="Begin"/> refused, in the game's language: for the window.</summary>
        public static string LastRefusalShown { get; private set; } = "";

        /// <summary>One line per suspension, and the warnings, for the player.</summary>
        public List<string> Report { get; } = new List<string>();

        private Vessel vessel;
        private List<ModuleSuspensionTuning> tunings;
        private float target;
        private float damping;

        /// <summary>
        /// Starts levelling <paramref name="vessel"/>'s suspensions among <paramref name="chosen"/> to
        /// <paramref name="compression"/> of their travel, with the damping ratio <paramref name="dampingRatio"/>.
        /// Returns null when started, or why it cannot start.
        /// </summary>
        public static string Begin(Vessel vessel, List<ModuleSuspensionTuning> chosen, float compression,
            float dampingRatio)
        {
            if (Current != null && Current.Running)
            {
                return Refuse("A levelling is already running", "levelling_running");
            }
            if (vessel == null || !vessel.loaded || vessel.packed)
            {
                return Refuse("The vessel is not in physics", "levelling_notInPhysics");
            }
            if (!vessel.Landed)
            {
                return Refuse("The vessel is not landed", "levelling_notLanded");
            }
            if (vessel.srfSpeed > 0.2)
            {
                return Refuse($"The vessel is moving ({vessel.srfSpeed:0.##} m/s)", "levelling_moving",
                    vessel.srfSpeed.ToString("0.##"));
            }
            if (chosen.Count == 0)
            {
                return Refuse("No suspension chosen", "levelling_noneChosen");
            }
            if (compression <= 0.05f || compression >= 0.95f)
            {
                return Refuse("The compression must lie between 5 and 95 %", "levelling_compression");
            }
            if (Current != null)
            {
                Destroy(Current.gameObject);
            }
            Leveller leveller = new GameObject("KSPFixSuspensionBounce.Leveller").AddComponent<Leveller>();
            leveller.vessel = vessel;
            leveller.tunings = new List<ModuleSuspensionTuning>(chosen);
            // The suspensions levelled hold what the levelling sets them to, even those it leaves as they are.
            foreach (ModuleSuspensionTuning t in chosen)
            {
                t.tunedHow = ModuleSuspensionTuning.HowLevel;
                t.tunedBody = vessel.mainBody.bodyName;
            }
            leveller.target = compression;
            leveller.damping = dampingRatio;
            leveller.Running = true;
            Current = leveller;
            leveller.StartCoroutine(leveller.Run());
            return null;
        }

        /// <summary>The sums one suspension gathers over a measure.</summary>
        private class Measure
        {
            public ModuleSuspensionTuning Tuning;
            public int Grounded;
            public double Force;
            public double Compression;
            public Vector3 Point;
            public Vector3 Axis;
            /// <summary>The sum of the ground's normals at the contact.</summary>
            public Vector3 Normal;
            /// <summary>The spring the wheel collider has, the game's for a suspension never set.</summary>
            public float Spring;
            /// <summary>The travel of the suspension, in m, as the wheel collider runs it.</summary>
            public float Travel;
            /// <summary>The compression, in fraction of the travel, and the load, in kN, averaged over the measure.
            /// </summary>
            public double Sunk;
            public double Load;
            /// <summary>What they should be: see <see cref="Posture"/> and <see cref="ShareLoads"/>.</summary>
            public double AimedSink;
            public double AimedLoad;
        }

        private IEnumerator Run()
        {
            WaitForFixedUpdate wait = new WaitForFixedUpdate();
            for (int pass = 1; pass <= MaxPasses; pass++)
            {
                Say($"Pass {pass}: measuring", "levelling_measuring", pass);
                List<Measure> measures = new List<Measure>();
                foreach (ModuleSuspensionTuning t in tunings)
                {
                    measures.Add(new Measure { Tuning = t });
                }
                for (int step = 0; step < SampleSteps; step++)
                {
                    yield return wait;
                    if (vessel == null || vessel.packed)
                    {
                        Finish("Stopped: the vessel left physics", "levelling_stopped");
                        yield break;
                    }
                    foreach (Measure m in measures)
                    {
                        Read(m);
                    }
                }

                double gravity = FlightGlobals.getGeeForceAtPosition(vessel.CoM).magnitude;
                Report.Clear();
                Warn(measures);
                List<Measure> carrying = new List<Measure>();
                foreach (Measure m in measures)
                {
                    m.Tuning.levelledAt = -1f;
                    m.Tuning.levelledFor = target;
                    string name = m.Tuning.part.partInfo.title;
                    if (m.Tuning.Suspension == null || m.Grounded < SampleSteps)
                    {
                        Report.Add($"{name}: {(m.Grounded == 0 ? "not on the ground" : "touches now and then")}, left at " +
                            $"{Format(m.Tuning.springRate)} kN/m");
                        continue;
                    }
                    m.Sunk = m.Compression / m.Grounded;
                    m.Load = m.Force / m.Grounded;
                    m.Tuning.levelledAt = (float)m.Sunk;
                    carrying.Add(m);
                }
                if (carrying.Count == 0 || !carrying.Exists(m => m.Load > 0.001))
                {
                    Finish("Nothing levelled: no chosen wheel stays on the ground", "levelling_nothing");
                    yield break;
                }

                Vector3 up = FlightGlobals.getUpAxis(vessel.mainBody, vessel.CoM);
                Vector3 ground = Ground(carrying, up);
                slope = Vector3.Angle(ground, up);
                double angle = Vector3.Angle(ControlUp, ground);
                // On its end-stop a spring's force no longer tells the load: only stiffen those, and measure again.
                bool bottomed = carrying.Exists(m => m.Sunk >= Bottomed);
                double error = double.PositiveInfinity;
                if (!bottomed)
                {
                    Posture(carrying, ground);
                    ShareLoads(carrying, ground);
                    error = Error(carrying);
                }
                if (error <= 1.0)
                {
                    Describe(carrying);
                    End(pass, angle);
                    yield break;
                }
                if (error < bestError)
                {
                    stuck = error > Progress * bestError;
                    bestError = error;
                    bestAngle = angle;
                    best.Clear();
                    foreach (Measure m in carrying)
                    {
                        best.Add(m);
                    }
                }
                else
                {
                    stuck = !bottomed;
                }
                // Springs held back by the limit on a pass had no chance to get there yet.
                if (pass == MaxPasses || (stuck && !limited))
                {
                    break;
                }

                limited = bottomed;
                int changed = 0;
                foreach (Measure m in carrying)
                {
                    float spring = m.Sunk >= Bottomed ? Math.Max(m.Spring, 0.1f) * 2f
                        : bottomed ? m.Spring : SpringOf(m, gravity, ref limited);
                    Report.Add($"{m.Tuning.part.partInfo.title}: compression {100.0 * m.Sunk:0} %, load {m.Load:0.###} kN" +
                        (bottomed ? "" : $", aimed at {100.0 * m.AimedSink:0} %, {m.AimedLoad:0.###} kN") +
                        $", {Format(m.Spring)} -> {Format(spring)} kN/m");
                    if (spring != m.Tuning.springRate || m.Tuning.dampingRatio != damping)
                    {
                        Give(m, spring, bottomed ? m.Load : m.AimedLoad, gravity);
                        changed++;
                    }
                }
                Log.Info($"Levelling {vessel.vesselName}, pass {pass}: control point {angle:0.##}° off the ground, {changed} " +
                    "springs changed\n  " + string.Join("\n  ", Report));
                Say($"Pass {pass}: {changed} springs changed, settling", "levelling_settling", pass, changed);
                // The springs change along a ramp (FixedTuning): settle once they hold their new value.
                int settle = SettleSteps + Mathf.CeilToInt(FixedTuning.RampLeft(tunings) / Time.fixedDeltaTime);
                for (int step = 0; step < settle; step++)
                {
                    yield return wait;
                    if (vessel == null || vessel.packed)
                    {
                        Finish("Stopped: the vessel left physics", "levelling_stopped");
                        yield break;
                    }
                }
            }
            if (best.Count == 0)
            {
                Finish($"Not levelled after {MaxPasses} passes: see each wheel below", "levelling_notDone", MaxPasses);
                yield break;
            }
            // What the best pass measured was given by the springs it found, not by those it set.
            double pull = FlightGlobals.getGeeForceAtPosition(vessel.CoM).magnitude;
            foreach (Measure m in best)
            {
                Give(m, m.Spring, m.Load, pull);
                m.Tuning.levelledAt = (float)m.Sunk;
            }
            Describe(best);
            End(0, bestAngle);
        }

        /// <summary>The best pass so far: its measures, its error and the control point's angle to the ground; whether the last one brought
        /// the vessel no closer, and whether a spring was held back by the limit on a pass.</summary>
        private readonly List<Measure> best = new List<Measure>();
        private double bestError = double.PositiveInfinity;
        private double bestAngle;
        /// <summary>The slope of the ground under the wheels at the last measure, in degrees.</summary>
        private float slope;
        private bool stuck;
        private bool limited;

        /// <summary>Ends the levelling, <paramref name="passes"/> passes (0: as close as it could get), the control
        /// point <paramref name="angle"/> degrees off the ground, and says so.</summary>
        private void End(int passes, double angle)
        {
            string off = angle.ToString("0.0", CultureInfo.InvariantCulture);
            if (angle > AngleTolerance)
            {
                Finish($"As level as the suspensions can: control point {off}° off the ground", "levelling_best", off);
            }
            else if (passes == 0)
            {
                Finish("Levelled as close as it gets", "levelling_close");
            }
            else
            {
                Finish($"Levelled in {passes} pass{(passes > 1 ? "es" : "")}",
                    passes > 1 ? "levelling_doneMany" : "levelling_doneOne", passes);
            }
            if (slope >= SlopeTold)
            {
                string told = slope.ToString("0.#", CultureInfo.InvariantCulture);
                Status += $", on a slope of {told}°";
                Shown = Localized($"{Shown}, on a slope of {told}°", "levelling_slope", Shown, told);
            }
        }

        private void Describe(List<Measure> measures)
        {
            foreach (Measure m in measures)
            {
                Report.Add($"{m.Tuning.part.partInfo.title}: compression {100.0 * m.Sunk:0} %, load {m.Load:0.###} kN, kept at " +
                    $"{Format(m.Spring)} kN/m");
            }
        }

        private void Give(Measure m, float spring, double load, double gravity)
        {
            float carried = gravity > 0 ? (float)(load / gravity) : m.Tuning.tunedMass;
            m.Tuning.Set(spring, damping, carried, $"levelled on {vessel.mainBody.bodyName}", ModuleSuspensionTuning.HowLevel,
                vessel.mainBody.bodyName);
        }

        /// <summary>The up of the control point: the direction that points to the zenith when the navball shows the
        /// horizon, wings level.</summary>
        private Vector3 ControlUp => -vessel.ReferenceTransform.forward;

        /// <summary>
        /// The normal of the ground the wheels stand on: of the plane that fits their contacts best, or, when these lie in
        /// a line, the mean of the ground's normals under them.
        /// </summary>
        private static Vector3 Ground(List<Measure> measures, Vector3 up)
        {
            Vector3 centre = Centre(measures);
            Vector3 e1, e2;
            Horizontal(up, out e1, out e2);
            Vector3 normals = Vector3.zero;
            double suu = 0, svv = 0, suv = 0, suh = 0, svh = 0;
            foreach (Measure m in measures)
            {
                Vector3 r = m.Point - centre;
                double u = Vector3.Dot(r, e1), v = Vector3.Dot(r, e2), h = Vector3.Dot(r, up);
                suu += u * u; svv += v * v; suv += u * v; suh += u * h; svh += v * h;
                normals += m.Normal;
            }
            double det = suu * svv - suv * suv;
            if (det <= 0.01 * (suu + svv) * (suu + svv))
            {
                return normals.sqrMagnitude > 0f ? normals.normalized : up;
            }
            // Heights h = b u + c v above the plane across up, through the centre.
            double b = (suh * svv - svh * suv) / det, c = (svh * suu - suh * suv) / det;
            return (up - (float)b * e1 - (float)c * e2).normalized;
        }

        /// <summary>
        /// Sets how far each wheel should sink: as the vessel, turned as a rigid body so that its control point is level
        /// and moved up or down, would press it on the ground it stands on. The mean compression is the one asked for.
        /// Where a wheel would leave [<see cref="LeastSink"/>, <see cref="MostSink"/>], the vessel turns less: the least
        /// squares of the angle left, under those bounds.
        /// </summary>
        private void Posture(List<Measure> measures, Vector3 up)
        {
            int n = measures.Count;
            Vector3 centre = Centre(measures);
            Vector3 e1, e2;
            Horizontal(up, out e1, out e2);

            // The turn to a level control point. Past MostTurn the suspensions are far out of reach, and only its axis counts.
            Vector3 axis = Vector3.Cross(ControlUp, up);
            double angle = Math.Min(Vector3.Angle(ControlUp, up), MostTurn) * Math.PI / 180.0;
            Vector3 turn = axis.sqrMagnitude > 1e-12f ? axis.normalized * (float)angle : Vector3.zero;
            double[] wanted = { 0.0, Vector3.Dot(turn, e1), Vector3.Dot(turn, e2) };

            // Moved up by x0 and turned by x1 e1 + x2 e2, the vessel lifts the point r of the contact by
            // x0 + x1 (r.e2) - x2 (r.e1): the compression of its wheel, in fraction of its travel, is sunk + g.x.
            double[][] g = new double[n][];
            double lever = 0;
            for (int i = 0; i < n; i++)
            {
                Measure m = measures[i];
                Vector3 r = m.Point - centre;
                double per = -1.0 / (Math.Max(m.Travel, 0.01) * Math.Max(Vector3.Dot(m.Axis, up), 0.1f));
                g[i] = new[] { per, per * Vector3.Dot(r, e2), -per * Vector3.Dot(r, e1) };
                lever += (g[i][1] * g[i][1] + g[i][2] * g[i][2]) / n;
            }
            double least = Math.Min(LeastSink, target), most = Math.Max(MostSink, target);
            double[] x = { 0.0, wanted[1], wanted[2] };
            for (int step = 0; step < 50; step++)
            {
                // Newton on a convex function, quadratic by parts: the angle, far behind it the mean compression, far before
                // it the bounds.
                double[] slope = new double[3];
                double[,] curve = new double[3, 3];
                for (int k = 1; k < 3; k++)
                {
                    slope[k] = lever * (x[k] - wanted[k]);
                    curve[k, k] = lever + 1e-9;
                }
                for (int i = 0; i < n; i++)
                {
                    double sunk = Sunk(measures[i], g[i], x);
                    double bound = sunk < least ? least : sunk > most ? most : sunk;
                    for (int k = 0; k < 3; k++)
                    {
                        slope[k] += (MeanWeight * (sunk - target) + BoundWeight * (sunk - bound)) * g[i][k] / n;
                        for (int l = 0; l < 3; l++)
                        {
                            curve[k, l] += (MeanWeight + (sunk != bound ? BoundWeight : 0.0)) * g[i][k] * g[i][l] / n;
                        }
                    }
                }
                double[] move = Solve(curve, slope);
                double cost = Cost(measures, g, x, wanted, lever, least, most);
                double part = 1.0;
                double[] next;
                do
                {
                    next = new[] { x[0] - part * move[0], x[1] - part * move[1], x[2] - part * move[2] };
                    part /= 2.0;
                } while (part > 1e-4 && Cost(measures, g, next, wanted, lever, least, most) > cost);
                double gain = cost - Cost(measures, g, next, wanted, lever, least, most);
                if (gain > 0)
                {
                    x = next;
                }
                if (gain <= 1e-12 * cost)
                {
                    break;
                }
            }
            for (int i = 0; i < n; i++)
            {
                measures[i].AimedSink = Math.Min(Math.Max(Sunk(measures[i], g[i], x), least), most);
            }
        }

        /// <summary>The largest turn asked for at once, in degrees: well past what any suspension can give.</summary>
        private const double MostTurn = 10.0;

        /// <summary>What the mean compression and the bounds weigh in <see cref="Posture"/>, for 1 the angle.</summary>
        private const double MeanWeight = 1e-3;
        private const double BoundWeight = 1e3;

        private static double Sunk(Measure m, double[] g, double[] x)
        {
            return m.Sunk + g[0] * x[0] + g[1] * x[1] + g[2] * x[2];
        }

        private double Cost(List<Measure> measures, double[][] g, double[] x, double[] wanted, double lever, double least,
            double most)
        {
            double cost = lever * ((x[1] - wanted[1]) * (x[1] - wanted[1]) + (x[2] - wanted[2]) * (x[2] - wanted[2]));
            for (int i = 0; i < measures.Count; i++)
            {
                double sunk = Sunk(measures[i], g[i], x);
                double over = sunk < least ? least - sunk : sunk > most ? sunk - most : 0.0;
                cost += (MeanWeight * (sunk - target) * (sunk - target) + BoundWeight * over * over) / measures.Count;
            }
            return cost;
        }

        /// <summary>
        /// Shares the load the wheels carry together: the shares closest to equal that keep its sum and its moments, so
        /// that the vessel stays balanced. They vary linearly with the place of the wheel.
        /// </summary>
        private static void ShareLoads(List<Measure> measures, Vector3 up)
        {
            int n = measures.Count;
            Vector3 centre = Centre(measures);
            Vector3 e1, e2;
            Horizontal(up, out e1, out e2);
            double sum = 0, mu = 0, mv = 0, suu = 0, svv = 0, suv = 0;
            foreach (Measure m in measures)
            {
                double u = Vector3.Dot(m.Point - centre, e1), v = Vector3.Dot(m.Point - centre, e2);
                sum += m.Load; mu += m.Load * u; mv += m.Load * v;
                suu += u * u; svv += v * v; suv += u * v;
            }
            // Wheels in a line give no hold on the moment across it: the small term keeps that slope at 0.
            double small = 1e-4 * (suu + svv) + 1e-6;
            double det = (suu + small) * (svv + small) - suv * suv;
            double b = (mu * (svv + small) - mv * suv) / det, c = (mv * (suu + small) - mu * suv) / det;
            foreach (Measure m in measures)
            {
                double u = Vector3.Dot(m.Point - centre, e1), v = Vector3.Dot(m.Point - centre, e2);
                m.AimedLoad = Math.Max(sum / n + b * u + c * v, 0.1 * sum / n);
            }
        }

        /// <summary>How far the wheels are from what they should be: 1 at the edge of the tolerances, the worst wheel
        /// counting.</summary>
        private static double Error(List<Measure> measures)
        {
            double mean = 0, worst = 0;
            foreach (Measure m in measures)
            {
                mean += m.Load / measures.Count;
            }
            foreach (Measure m in measures)
            {
                worst = Math.Max(worst, Math.Abs(m.Sunk - m.AimedSink) / Tolerance);
                worst = Math.Max(worst, Math.Abs(m.Load - m.AimedLoad) / (ShareTolerance * mean));
            }
            return worst;
        }

        /// <summary>The spring that sinks a wheel as aimed at under the load aimed at, at most 4 times stiffer or softer
        /// than now: <paramref name="held"/> is set when that limit holds it back.</summary>
        private static float SpringOf(Measure m, double gravity, ref bool held)
        {
            // The sinking the spring gives under this load, as the prediction models it, and the one read: their
            // difference, a few cm on some legs, is carried over to the sinking aimed at.
            double travel = Math.Max(m.Travel, 0.01);
            double wheelWeight = FixedTuning.SprungMass(m.Tuning.Suspension) * gravity;
            double offset = FixedTuning.SinkingUnder(m.Load, wheelWeight, Math.Max(m.Spring, 0.1f), travel) - m.Sunk * travel;
            // However stiff the spring, VPWheelCollider keeps its rest point at 10 % of the travel at least.
            double aimed = Math.Max(m.AimedSink * travel + offset, (FixedTuning.RestFloor + 0.01) * travel);
            float spring = FixedTuning.SpringFor(m.AimedLoad, wheelWeight, aimed, travel);
            float kept = Mathf.Clamp(spring, m.Spring / 4f, m.Spring * 4f);
            held |= kept != spring;
            return kept;
        }

        private static Vector3 Centre(List<Measure> measures)
        {
            Vector3 centre = Vector3.zero;
            foreach (Measure m in measures)
            {
                centre += m.Point / measures.Count;
            }
            return centre;
        }

        /// <summary>Two directions across <paramref name="up"/>, with e2 = up x e1.</summary>
        private static void Horizontal(Vector3 up, out Vector3 e1, out Vector3 e2)
        {
            e1 = Vector3.Cross(up, Mathf.Abs(up.x) < 0.9f ? Vector3.right : Vector3.forward).normalized;
            e2 = Vector3.Cross(up, e1);
        }

        /// <summary>Solves the 3 x 3 system a x = b, a symmetric and positive.</summary>
        private static double[] Solve(double[,] a, double[] b)
        {
            double c00 = a[1, 1] * a[2, 2] - a[1, 2] * a[2, 1];
            double c01 = a[1, 2] * a[2, 0] - a[1, 0] * a[2, 2];
            double c02 = a[1, 0] * a[2, 1] - a[1, 1] * a[2, 0];
            double det = a[0, 0] * c00 + a[0, 1] * c01 + a[0, 2] * c02;
            double c11 = a[0, 0] * a[2, 2] - a[0, 2] * a[2, 0], c12 = a[0, 1] * a[2, 0] - a[0, 0] * a[2, 1];
            double c22 = a[0, 0] * a[1, 1] - a[0, 1] * a[1, 0];
            return new[]
            {
                (c00 * b[0] + c01 * b[1] + c02 * b[2]) / det,
                (c01 * b[0] + c11 * b[1] + c12 * b[2]) / det,
                (c02 * b[0] + c12 * b[1] + c22 * b[2]) / det
            };
        }

        /// <summary>Adds the suspension's contact at this step to its measure.</summary>
        private static void Read(Measure m)
        {
            ModuleWheelSuspension s = m.Tuning.Suspension;
            KSPWheelController wheel = s != null ? WheelContacts.Controller(s) : null;
            VehicleBase.WheelState state = wheel != null && wheel.enabled && wheel.wheelState != null &&
                wheel.wheelState.Length > 0 ? wheel.wheelState[0] : null;
            VPWheelCollider col = state != null ? state.wheelCol : null;
            if (col == null)
            {
                return;
            }
            WheelHit hit;
            float travel, compression;
            if (!WheelContacts.Read(col, out hit, out travel, out compression) || travel <= 0f)
            {
                return;
            }
            m.Grounded++;
            m.Force += hit.force;
            m.Compression += compression;
            m.Point = hit.point;
            m.Normal += hit.normal;
            m.Axis = col.cachedTransform.up;
            m.Spring = col.springRate;
            m.Travel = travel;
        }

        /// <summary>
        /// Warns when the ground the wheels stand on is not flat: a vessel levelled on a slope, or with a wheel on a
        /// bump, stands crooked once on a flat ground.
        /// </summary>
        private void Warn(List<Measure> measures)
        {
            List<Measure> grounded = measures.FindAll(m => m.Grounded == SampleSteps);
            if (grounded.Count == 0)
            {
                return;
            }
            Vector3 up = FlightGlobals.getUpAxis(vessel.mainBody, vessel.CoM);
            Vector3 ground = Ground(grounded, up);
            float slope = Vector3.Angle(ground, up);
            if (slope > SlopeWarning)
            {
                Report.Add($"Warning: the ground slopes by {slope:0.#}°: the downhill wheels carry more there, and get " +
                    "stiffer springs than on a flat ground");
            }
            if (grounded.Count < 4)
            {
                return;
            }
            Vector3 centre = Centre(grounded);
            double worst = 0;
            string worstName = "";
            foreach (Measure m in grounded)
            {
                double off = Math.Abs(Vector3.Dot(m.Point - centre, ground));
                if (off > worst)
                {
                    worst = off;
                    worstName = m.Tuning.part.partInfo.title;
                }
            }
            if (worst > FlatnessWarning)
            {
                Report.Add($"Warning: the ground is not flat, {worstName} stands {100 * worst:0} cm off the plane of " +
                    "the others: the vessel will stand crooked on a flat ground");
            }
        }

        /// <summary>Sets <see cref="Status"/> to <paramref name="english"/>, and <see cref="Shown"/> to the text of
        /// <paramref name="key"/> in the game's language, English when the key is missing.</summary>
        private void Say(string english, string key, params object[] args)
        {
            Status = english;
            Shown = Localized(english, key, args);
        }

        private static string Localized(string english, string key, params object[] args)
        {
            string text = ModLocalization.GetString(key, args);
            return string.IsNullOrEmpty(text) ? english : text;
        }

        /// <summary>Returns <paramref name="english"/>, Begin's refusal, and keeps it in the game's language for the
        /// window.</summary>
        private static string Refuse(string english, string key, params object[] args)
        {
            LastRefusalShown = Localized(english, key, args);
            return english;
        }

        private void Finish(string status, string key, params object[] args)
        {
            Say(status, key, args);
            Running = false;
            Log.Info($"Levelling {(vessel != null ? vessel.vesselName : "?")}: {status}\n  " + string.Join("\n  ", Report));
        }

        private static string Format(float value)
        {
            return value.ToString("0.##", CultureInfo.InvariantCulture);
        }
    }
}
