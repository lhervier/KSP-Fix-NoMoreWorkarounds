using System;
using System.Collections.Generic;
using ModuleWheels;
using UnityEngine;
using VehiclePhysics;
using com.github.lhervier.ksp.nmw.common.vesselbodies;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.pieces
{
    /// <summary>
    /// What the suspension window reads and does, per piece: automatic or set by the player, who carries whom, the body,
    /// Dry, Mean, Current, Full, the common spring, the damping ratio, the levelling, and the bar of each suspension. The
    /// parts keep all of it (<see cref="ModuleSuspensionTuning"/>, <see cref="ModuleSuspensionLink"/>), but the ticks,
    /// kept for the session. The window's controllers only call these.
    /// </summary>
    internal static class PieceChoices
    {

        /// <summary>The pieces collapsed in the window, by piece id.</summary>
        public static readonly HashSet<uint> Collapsed = new HashSet<uint>();

        // ================================================================
        // Automatic, or set by the player
        // ================================================================

        /// <summary>The piece <paramref name="t"/> belongs to; null without one (a part held in the editor).</summary>
        public static Piece PieceOf(ModuleSuspensionTuning t)
        {
            List<Part> parts = HighLogic.LoadedSceneIsFlight && t.vessel != null ? t.vessel.parts : TuningChoices.Parts();
            return VesselPieces.Build(parts, "").Find(p => p.Suspensions.Contains(t));
        }

        /// <summary>Whether every suspension of <paramref name="piece"/> is in automatic.</summary>
        public static bool IsAuto(Piece piece)
        {
            return piece.Suspensions.TrueForAll(t => t.IsAuto);
        }

        /// <summary>Hands every suspension of <paramref name="piece"/> to the fix, all ticked again, or to the player.
        /// </summary>
        public static void SetAuto(Piece piece, bool auto)
        {
            foreach (ModuleSuspensionTuning t in piece.Suspensions)
            {
                t.SetAuto(auto);
            }
            if (auto)
            {
                SetAllTicked(piece, true);
            }
            Modified();
        }

        /// <summary>
        /// The body the settings of <paramref name="piece"/> are made and predicted for: the one the player chose, else the
        /// one its vessel is at, else the home body.
        /// </summary>
        public static CelestialBody BodyOf(Piece piece)
        {
            ModuleSuspensionTuning chosen = piece.Suspensions.Find(t => !t.IsAuto && t.tunedBody != "");
            CelestialBody body = chosen != null ? Body(chosen.tunedBody) : null;
            Vessel vessel = HighLogic.LoadedSceneIsFlight ? piece.Parts[0].vessel : null;
            if (body == null && vessel != null && vessel.mainBody != null)
            {
                body = vessel.mainBody.hasSolidSurface || !piece.HasSuspensions ? vessel.mainBody
                    : Body(piece.Suspensions[0].tunedBody);
            }
            return body ?? FlightGlobals.GetHomeBody();
        }

        private static CelestialBody Body(string name)
        {
            return FlightGlobals.Bodies.Find(b => b.bodyName == name && b.hasSolidSurface);
        }

        /// <summary>Chooses the body the player sets <paramref name="piece"/> for: what is predicted changes, no spring
        /// does.</summary>
        public static void SetBody(Piece piece, CelestialBody body)
        {
            foreach (ModuleSuspensionTuning t in piece.Suspensions)
            {
                // In automatic, the body is the one it was worked out for.
                if (!t.IsAuto)
                {
                    t.tunedBody = body.bodyName;
                }
            }
            Modified();
        }

        /// <summary>The damping ratio of the ticked suspensions of <paramref name="piece"/>; false when they differ, or none
        /// is ticked.</summary>
        public static bool Damping(Piece piece, out float damping)
        {
            List<ModuleSuspensionTuning> ticked = Ticked(piece);
            float first = ticked.Count > 0 ? ticked[0].dampingRatio : FixedTuning.Damping;
            damping = first;
            return ticked.Count > 0 && ticked.TrueForAll(t => Mathf.Abs(t.dampingRatio - first) < 1e-3f);
        }

        /// <summary>Gives the ticked suspensions of <paramref name="piece"/> a damping ratio, kept within the part's
        /// window's range.</summary>
        public static void SetDamping(Piece piece, float damping)
        {
            foreach (ModuleSuspensionTuning t in Ticked(piece))
            {
                t.SetAuto(false);
                t.dampingRatio = Mathf.Clamp(damping, 0.05f, 1.5f);
            }
            Modified();
        }

        // ================================================================
        // Links and ticks
        // ================================================================

        /// <summary>
        /// The choices offered for the link of <paramref name="piece"/> to its parent: standing on its parent when the
        /// parent has suspensions, carrying its parent when the piece has some, apart when either has; none for the root,
        /// or when neither has suspensions.
        /// </summary>
        public static List<Link> LinkChoices(Piece piece)
        {
            List<Link> choices = new List<Link>();
            if (piece.Parent == null || (!piece.Parent.HasSuspensions && !piece.HasSuspensions))
            {
                return choices;
            }
            if (piece.Parent.HasSuspensions)
            {
                choices.Add(Link.OnParent);
            }
            choices.Add(Link.Apart);
            if (piece.HasSuspensions)
            {
                choices.Add(Link.CarriesParent);
            }
            return choices;
        }

        /// <summary>
        /// Who stands on whom between <paramref name="piece"/> and its parent: as the player said it, else, across a
        /// decoupler, the one without suspensions on the one that has some; apart otherwise, across a docking port or a
        /// claw above all.
        /// </summary>
        public static Link LinkOf(Piece piece)
        {
            List<Link> choices = LinkChoices(piece);
            if (choices.Count == 0)
            {
                return Link.Apart;
            }
            string said = ModuleSuspensionLink.Of(piece.Parts[0], piece.Parts[0].parent);
            if (said != "")
            {
                Link chosen = said == ModuleSuspensionLink.Carries ? Link.CarriesParent
                    : said == ModuleSuspensionLink.Carried ? Link.OnParent : Link.Apart;
                if (choices.Contains(chosen))
                {
                    return chosen;
                }
            }
            if (piece.SeparatorKind != SeparatorKind.Decoupler || (piece.HasSuspensions && piece.Parent.HasSuspensions))
            {
                return Link.Apart;
            }
            return piece.HasSuspensions ? Link.CarriesParent : Link.OnParent;
        }

        /// <summary>Keeps what the player says of who stands on whom, on the separator's part, and has the suspensions in
        /// automatic worked out again with it.</summary>
        public static void SetLink(Piece piece, Link link)
        {
            Part first = piece.Parts[0];
            ModuleSuspensionLink.Declare(first, first.parent, link == Link.CarriesParent ? ModuleSuspensionLink.Carries
                : link == Link.OnParent ? ModuleSuspensionLink.Carried : ModuleSuspensionLink.Apart);
            AutoTuning.MarkStale(HighLogic.LoadedSceneIsFlight && first.vessel != null ? first.vessel.parts
                : TuningChoices.Parts());
            Modified();
        }

        /// <summary>Whether the mass of <paramref name="piece"/> counts in its parent's setting.</summary>
        public static bool IsCarried(Piece piece)
        {
            return LinkOf(piece) == Link.OnParent;
        }

        /// <summary>Whether the mass of the parent of <paramref name="piece"/>, and of what it carries, counts in its
        /// setting.</summary>
        public static bool IsCarryingParent(Piece piece)
        {
            return LinkOf(piece) == Link.CarriesParent;
        }

        public static bool IsTicked(ModuleSuspensionTuning t)
        {
            return t.ticked;
        }

        /// <summary>
        /// Ticks or unticks a suspension; in the editor, its symmetry counterparts with it, as the game sets them
        /// together.
        /// </summary>
        public static void SetTicked(ModuleSuspensionTuning t, bool value)
        {
            List<Part> parts = new List<Part> { t.part };
            if (HighLogic.LoadedSceneIsEditor)
            {
                parts.AddRange(t.part.symmetryCounterparts);
            }
            foreach (Part p in parts)
            {
                ModuleSuspensionTuning tuning = p.FindModuleImplementing<ModuleSuspensionTuning>();
                if (tuning != null)
                {
                    tuning.ticked = value;
                }
            }
        }

        public static void SetAllTicked(Piece piece, bool value)
        {
            foreach (ModuleSuspensionTuning t in piece.Suspensions)
            {
                t.ticked = value;
            }
        }

        /// <summary>The suspensions an action of the window acts on: those ticked, or all in automatic, where the ticks are
        /// not shown.</summary>
        public static List<ModuleSuspensionTuning> Ticked(Piece piece)
        {
            return IsAuto(piece) ? piece.Suspensions : piece.Suspensions.FindAll(IsTicked);
        }

        // ================================================================
        // Settings
        // ================================================================

        /// <summary>The gravity the settings of <paramref name="piece"/> are made for.</summary>
        private static double Gravity(Piece piece)
        {
            return FixedTuning.SurfaceGravity(BodyOf(piece));
        }

        /// <summary>
        /// The setting each suspension of <paramref name="piece"/> gets for its mass of that kind: the mass shared by
        /// the centre of mass (<see cref="PieceLoads.Shares"/>) among those that carry it (<see cref="Carrying"/>), broken
        /// or not as in automatic, at the compression aimed at.
        /// </summary>
        public static List<FixedTuning.Prediction> Predictions(Piece piece, MassKind kind)
        {
            TuningChoices.Defaults();
            List<ModuleSuspensionTuning> carrying = Carrying(piece);
            return FixedTuning.Predict(carrying, PieceLoads.RefMass(piece, kind), null, Gravity(piece),
                TuningChoices.Compression, true, PieceLoads.Standing(piece), PieceLoads.Shares(piece, carrying, kind));
        }

        /// <summary>
        /// The suspensions the piece's mass is shared among: in manual, the ticked ones, an unticked leg carrying
        /// nothing (Lionel); in automatic, or none ticked, all of them.
        /// </summary>
        public static List<ModuleSuspensionTuning> Carrying(Piece piece)
        {
            List<ModuleSuspensionTuning> ticked = Ticked(piece);
            return ticked.Count > 0 ? ticked : piece.Suspensions;
        }

        /// <summary>What a setting for a mass of that kind leaves in <see cref="ModuleSuspensionTuning.tunedHow"/>.
        /// </summary>
        private static string How(MassKind kind)
        {
            return kind == MassKind.Full ? ModuleSuspensionTuning.HowFull
                : kind == MassKind.Mean ? ModuleSuspensionTuning.HowMean
                : kind == MassKind.Current ? ModuleSuspensionTuning.HowCurrent : ModuleSuspensionTuning.HowDry;
        }

        /// <summary>Sets the ticked suspensions of <paramref name="piece"/> for its mass of that kind.</summary>
        public static void SetFor(Piece piece, MassKind kind)
        {
            string how = How(kind);
            double mass = PieceLoads.RefMass(piece, kind);
            CelestialBody body = BodyOf(piece);
            List<ModuleSuspensionTuning> ticked = Ticked(piece);
            List<FixedTuning.Prediction> predictions = Predictions(piece, kind);
            string what = $"{how} for {body.bodyName}, {mass:0.###} t over {predictions.Count}, " +
                "by the centre of mass";
            int set = 0;
            foreach (FixedTuning.Prediction p in predictions)
            {
                if (ticked.Contains(p.Tuning))
                {
                    p.Tuning.Set(p.Spring, p.Tuning.dampingRatio, p.Share, what, how, body.bodyName);
                    set++;
                }
            }
            Log.Info($"{piece.Name}: {set} suspensions set {what}{FixedTuning.Describe(predictions)}");
            Modified();
        }

        /// <summary>
        /// Whether the ticked suspensions of <paramref name="piece"/> all hold what Dry, Mean, Current or Full sets
        /// them to now: for the mass of now, and the body and compression chosen now (the spring a body gives is not
        /// another's). The button stays lit while they do: the mass of all of them tells a change of load, each share
        /// being read on a vessel that bends as it stands, within <see cref="SharePlay"/>.
        /// </summary>
        public static bool Holds(Piece piece, MassKind kind)
        {
            string how = How(kind);
            List<FixedTuning.Prediction> predictions = Predictions(piece, kind);
            int held = 0;
            double was = 0, now = 0;
            foreach (FixedTuning.Prediction p in predictions)
            {
                if (!IsTicked(p.Tuning))
                {
                    continue;
                }
                if (p.Tuning.tunedHow != how || Math.Abs(p.Tuning.tunedMass - p.Share) > SharePlay * Math.Max(1.0, p.Share) ||
                    Math.Abs(p.Tuning.springRate - p.Spring) > SharePlay * Math.Max(1.0, p.Spring))
                {
                    return false;
                }
                was += p.Tuning.tunedMass;
                now += p.Share;
                held++;
            }
            return held > 0 && Math.Abs(was - now) <= 1e-3 * Math.Max(1.0, now);
        }

        /// <summary>How far, as a fraction, a share or a spring may read from what was set and still be the same setting.
        /// </summary>
        private const double SharePlay = 0.02;

        /// <summary>
        /// Whether the ticked suspensions of <paramref name="piece"/> all hold what a levelling set them to, and, those
        /// on the ground, still sink to the compression it left them at: a load taken on or off since puts the button out,
        /// and so does another compression to aim at.
        /// </summary>
        public static bool HoldsLevel(Piece piece)
        {
            List<ModuleSuspensionTuning> ticked = Ticked(piece);
            if (ticked.Count == 0 || !ticked.TrueForAll(t => t.tunedHow == ModuleSuspensionTuning.HowLevel))
            {
                return false;
            }
            if (!HighLogic.LoadedSceneIsFlight || (Leveller.Current != null && Leveller.Current.Running))
            {
                return true;
            }
            TuningChoices.Defaults();
            // Half again the levelling's own tolerance: a wheel it left at its edge does not blink.
            float tolerance = 1.5f * Leveller.Tolerance;
            foreach (ModuleSuspensionTuning t in ticked)
            {
                if (t.levelledAt < 0f)
                {
                    continue;
                }
                if (t.levelledAt > 0f && Math.Abs(t.levelledFor - TuningChoices.Compression) > 1e-3f)
                {
                    return false;
                }
                float left = t.levelledAt > 0f ? t.levelledAt : TuningChoices.Compression;
                Bar bar = Bar(t, piece, 0.0);
                if (bar.State == BarState.Measured && Math.Abs(bar.Fraction - left) > tolerance)
                {
                    return false;
                }
            }
            return true;
        }

        /// <summary>Whether a suspension of <paramref name="piece"/> was set by hand.</summary>
        public static bool ByHand(Piece piece)
        {
            return piece.Suspensions.Exists(t => t.IsTuned && t.tunedHow == ModuleSuspensionTuning.HowManual);
        }

        /// <summary>
        /// Sets the ticked suspensions of <paramref name="piece"/> to <paramref name="spring"/> kN/m, with the window's
        /// common slider: each keeps its share of the mean mass for its damper.
        /// </summary>
        public static void SetSpring(Piece piece, float spring)
        {
            string what = $"with the window's slider, {spring:0.##} kN/m";
            string body = BodyOf(piece).bodyName;
            List<ModuleSuspensionTuning> ticked = Ticked(piece);
            foreach (FixedTuning.Prediction p in Predictions(piece, MassKind.Mean))
            {
                if (ticked.Contains(p.Tuning))
                {
                    p.Tuning.Set(spring, p.Tuning.dampingRatio, p.Share, what, ModuleSuspensionTuning.HowSlider, body);
                }
            }
            Modified();
        }

        /// <summary>The springs of the ticked suspensions of <paramref name="piece"/>: one value, none set, or several.
        /// </summary>
        public static SpringState Springs(Piece piece, out float spring)
        {
            spring = 0f;
            List<ModuleSuspensionTuning> ticked = Ticked(piece);
            if (ticked.Count == 0)
            {
                return SpringState.NoneTicked;
            }
            if (ticked.TrueForAll(t => !t.IsTuned))
            {
                return SpringState.NotSet;
            }
            float first = ticked[0].springRate;
            spring = first;
            // Springs set together differ in their last digits (each from its own pose): one value within 0.01 %.
            return ticked.TrueForAll(t => Mathf.Abs(t.springRate - first) <= 1e-4f * Mathf.Max(first, 1f))
                ? SpringState.One : SpringState.Mixed;
        }

        /// <summary>The spring of each ticked suspension of <paramref name="piece"/> that is set.</summary>
        public static List<float> SpringValues(Piece piece)
        {
            return Ticked(piece).FindAll(t => t.IsTuned).ConvertAll(t => t.springRate);
        }

        /// <summary>The range of the common spring: from 0.05 to 2 times the spring Full gives, as the part's window.
        /// </summary>
        public static void SpringRange(Piece piece, out float min, out float max)
        {
            float full = 0f;
            foreach (FixedTuning.Prediction p in Predictions(piece, MassKind.Full))
            {
                full = Mathf.Max(full, p.Spring);
            }
            if (full <= 0f)
            {
                full = 100f;
            }
            min = 0.05f * full;
            max = 2f * full;
        }

        /// <summary>
        /// Why <paramref name="piece"/> cannot be levelled now (outside flight, a ticked leg folded, or what the levelling
        /// itself refuses), or null when it can.
        /// </summary>
        public static string CannotLevel(Piece piece)
        {
            if (!HighLogic.LoadedSceneIsFlight)
            {
                return "flight";
            }
            List<ModuleSuspensionTuning> ticked = Ticked(piece);
            if (ticked.Count == 0)
            {
                return "none";
            }
            foreach (ModuleSuspensionTuning t in ticked)
            {
                if (Bar(t, piece, 0.0).State == BarState.Folded)
                {
                    return "folded";
                }
            }
            Vessel vessel = FlightGlobals.ActiveVessel;
            if (vessel == null || !vessel.Landed)
            {
                return "landed";
            }
            if (Leveller.Current != null && Leveller.Current.Running)
            {
                return "running";
            }
            return null;
        }

        /// <summary>Levels the ticked suspensions of <paramref name="piece"/> on the ground, set by the player from then on;
        /// null when started, else why
        /// not.</summary>
        public static string Level(Piece piece)
        {
            TuningChoices.Defaults();
            float damping;
            Damping(piece, out damping);
            return Leveller.Begin(FlightGlobals.ActiveVessel, Ticked(piece), TuningChoices.Compression, damping);
        }

        /// <summary>Tells the editor the ship changed: unsaved, and its suspensions in automatic to work out.</summary>
        public static void Modified()
        {
            if (HighLogic.LoadedSceneIsEditor && EditorLogic.fetch != null && EditorLogic.fetch.ship != null)
            {
                GameEvents.onEditorShipModified.Fire(EditorLogic.fetch.ship);
            }
        }

        // ================================================================
        // Bars
        // ================================================================

        /// <summary>
        /// The bar of suspension <paramref name="t"/> of <paramref name="piece"/>. In flight, a leg down shows what it
        /// measures, in the air or on the ground; a folded leg, in grey, the compression predicted for its piece's
        /// mass of now. In the editor, where the mass the piece lands with is not known, the band the leg would sink
        /// within, from its piece landing empty (<paramref name="predictedEmpty"/>) to landing full
        /// (<paramref name="predicted"/>), with what it carries, its mass shared by its centre of mass, with the spring
        /// it has (Lionel). Both from <see cref="PredictedCompressions"/>; a negative value leaves one out.
        /// </summary>
        public static Bar Bar(ModuleSuspensionTuning t, Piece piece, double predicted, double predictedEmpty = -1)
        {
            if (HighLogic.LoadedSceneIsFlight)
            {
                // A broken wheel is switched off as a folded leg is: tell them apart.
                ModuleWheelDamage damage = t.part.FindModuleImplementing<ModuleWheelDamage>();
                if (damage != null && damage.isDamaged)
                {
                    return new Bar { State = BarState.Broken, Fraction = 0f };
                }
                ModuleWheelSuspension s = t.Suspension;
                KSPWheelController wheel = s != null ? WheelContacts.Controller(s) : null;
                if (wheel == null || !wheel.enabled || wheel.wheelState == null || wheel.wheelState.Length == 0 ||
                    wheel.wheelState[0].wheelCol == null)
                {
                    return new Bar { State = BarState.Folded, Fraction = t.IsTuned ? (float)Math.Max(predicted, 0) : 0f,
                        Unset = !t.IsTuned };
                }
                WheelHit hit;
                float travel, compression;
                if (!WheelContacts.Read(wheel.wheelState[0].wheelCol, out hit, out travel, out compression) ||
                    travel <= 0f)
                {
                    return new Bar { State = BarState.InTheAir, Fraction = 0f };
                }
                return new Bar { State = BarState.Measured, Fraction = Mathf.Clamp01(compression) };
            }
            if (!t.IsTuned)
            {
                return new Bar { State = BarState.NotSet, Fraction = 0f };
            }
            float full = (float)Math.Max(predicted, 0);
            float empty = predictedEmpty >= 0 ? (float)Math.Min(predictedEmpty, full) : full;
            return new Bar { State = BarState.Predicted, Low = empty, Fraction = full };
        }

        /// <summary>
        /// The compression each suspension of <paramref name="piece"/> is predicted to sink to, for the bars: with its
        /// mass of that kind (with what it carries).
        /// </summary>
        public static Dictionary<ModuleSuspensionTuning, float> PredictedCompressions(Piece piece, MassKind kind)
        {
            List<ModuleSuspensionTuning> carrying = Carrying(piece);
            return FixedTuning.PredictedCompressions(carrying, PieceLoads.RefMass(piece, kind), Gravity(piece),
                PieceLoads.Standing(piece), PieceLoads.Shares(piece, carrying, kind));
        }

        /// <summary>The mass the bars are predicted for: tanks full in the editor, the bottom of the band; as they are now
        /// in flight, for a folded leg.</summary>
        public static MassKind BarMass => HighLogic.LoadedSceneIsEditor ? MassKind.Full : MassKind.Current;
    }

    /// <summary>Who stands on whom between a piece and its parent.</summary>
    internal enum Link
    {
        /// <summary>The piece stands on its parent's legs: its mass counts in its parent's setting.</summary>
        OnParent,
        /// <summary>Each stands on its own legs, set for its own mass.</summary>
        Apart,
        /// <summary>The parent stands on the piece's legs: its mass counts in the piece's setting.</summary>
        CarriesParent,
    }

    internal enum SpringState { NoneTicked, NotSet, One, Mixed }

    internal enum BarState
    {
        /// <summary>Editor: the band predicted, from landing empty (Low) to landing full (Fraction).</summary>
        Predicted,
        /// <summary>Editor: never set.</summary>
        NotSet,
        /// <summary>Flight: on the ground, the compression measured.</summary>
        Measured,
        /// <summary>Flight: down, off the ground.</summary>
        InTheAir,
        /// <summary>Flight: folded; the compression predicted, shown without alarm.</summary>
        Folded,
        /// <summary>Flight: broken; nothing to show.</summary>
        Broken,
    }

    internal struct Bar
    {
        public BarState State;
        /// <summary>The compression, from 0 to 1, the bar filled with what is left of the leg; landing full in the
        /// editor's band.</summary>
        public float Fraction;
        /// <summary>Where the fill starts: 0, or the compression landing empty in the editor's band.</summary>
        public float Low;
        /// <summary>A folded leg never set: nothing to predict, no figure to show.</summary>
        public bool Unset;

        /// <summary>The compression at which a suspension is on its end-stop.</summary>
        public const float EndStop = 0.98f;
        /// <summary>The compression past which a suspension is close to being too soft (<see
        /// cref="SuspensionWatch.SoftAbove"/>).</summary>
        public const float Warning = 0.75f;
        /// <summary>The compression under which a suspension is close to being too stiff (<see
        /// cref="SuspensionWatch.StiffBelow"/>).</summary>
        public const float StiffWarning = 0.2f;

        /// <summary>Whether the bar warns of the end-stop: in the editor, only when the suspension would be on it even
        /// landing empty; never for a folded leg.</summary>
        public bool OnEndStop => (State == BarState.Measured && Fraction >= EndStop) ||
            (State == BarState.Predicted && Low >= EndStop);
    }
}
