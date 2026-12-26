using System;
using System.Collections.Generic;
using ModuleWheels;
using UnityEngine;
using VehiclePhysics;
using com.github.lhervier.ksp.nmw.common.vesselbodies;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.pieces
{
    /// <summary>
    /// What the player ticked in the suspension window, per piece and per suspension, kept for the session, and what the
    /// window does with it: the mass a piece is set for, Dry, Current, Full, the common spring, the levelling, and
    /// the bar of each suspension. The window's controllers only call these.
    /// </summary>
    internal static class PieceChoices
    {
        /// <summary>The links to their parent the player chose, by piece id; the others keep their default.</summary>
        private static readonly Dictionary<uint, Link> links = new Dictionary<uint, Link>();

        /// <summary>The suspensions unticked, by persistent id of their part: the others are ticked.</summary>
        private static readonly HashSet<uint> unticked = new HashSet<uint>();

        /// <summary>The pieces collapsed in the window, by piece id.</summary>
        public static readonly HashSet<uint> Collapsed = new HashSet<uint>();

        // ================================================================
        // Ticks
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
        /// Who stands on whom between <paramref name="piece"/> and its parent: as chosen, else on its parent when it has
        /// no suspension, apart when it has (in the editor and in flight alike, Lionel).
        /// </summary>
        public static Link LinkOf(Piece piece)
        {
            List<Link> choices = LinkChoices(piece);
            if (choices.Count == 0)
            {
                return Link.Apart;
            }
            Link chosen;
            if (links.TryGetValue(piece.Id, out chosen) && choices.Contains(chosen))
            {
                return chosen;
            }
            return !piece.HasSuspensions && choices.Contains(Link.OnParent) ? Link.OnParent : Link.Apart;
        }

        public static void SetLink(Piece piece, Link link)
        {
            links[piece.Id] = link;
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
            return !unticked.Contains(t.part.persistentId);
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
                if (value)
                {
                    unticked.Remove(p.persistentId);
                }
                else
                {
                    unticked.Add(p.persistentId);
                }
            }
        }

        public static void SetAllTicked(Piece piece, bool value)
        {
            foreach (ModuleSuspensionTuning t in piece.Suspensions)
            {
                if (value)
                {
                    unticked.Remove(t.part.persistentId);
                }
                else
                {
                    unticked.Add(t.part.persistentId);
                }
            }
        }

        public static List<ModuleSuspensionTuning> Ticked(Piece piece)
        {
            return piece.Suspensions.FindAll(IsTicked);
        }

        // ================================================================
        // Masses
        // ================================================================

        /// <summary>
        /// The mass <paramref name="piece"/> is set for, in t: its own, of the kind asked, plus that of each child it
        /// carries, plus that of its parent (and what the parent carries) when it carries its parent.
        /// </summary>
        public static double RefMass(Piece piece, MassKind kind)
        {
            return RefMass(piece, kind, null);
        }

        private static double RefMass(Piece piece, MassKind kind, Piece from)
        {
            double mass = kind == MassKind.Full ? piece.FullMass
                : kind == MassKind.Current ? piece.CurrentMass : piece.DryMass;
            foreach (Piece child in piece.Children)
            {
                if (child != from && IsCarried(child))
                {
                    mass += RefMass(child, kind, piece);
                }
            }
            if (piece.Parent != null && piece.Parent != from && IsCarryingParent(piece))
            {
                mass += RefMass(piece.Parent, kind, piece);
            }
            return mass;
        }

        // ================================================================
        // Settings
        // ================================================================

        /// <summary>The gravity the settings are made for: the chosen body's.</summary>
        public static double Gravity()
        {
            TuningChoices.Defaults();
            return FixedTuning.SurfaceGravity(TuningChoices.Body);
        }

        /// <summary>
        /// The setting each suspension of <paramref name="piece"/> gets for its mass of that kind: the mass shared
        /// equally among all its suspensions, ticked or not, at the compression aimed at.
        /// </summary>
        public static List<FixedTuning.Prediction> Predictions(Piece piece, MassKind kind)
        {
            TuningChoices.Defaults();
            return FixedTuning.Predict(piece.Suspensions, RefMass(piece, kind), null, Gravity(),
                TuningChoices.Compression);
        }

        /// <summary>What a setting for a mass of that kind leaves in <see cref="ModuleSuspensionTuning.tunedHow"/>.
        /// </summary>
        private static string How(MassKind kind)
        {
            return kind == MassKind.Full ? ModuleSuspensionTuning.HowFull
                : kind == MassKind.Current ? ModuleSuspensionTuning.HowCurrent : ModuleSuspensionTuning.HowDry;
        }

        /// <summary>Sets the ticked suspensions of <paramref name="piece"/> for its mass of that kind.</summary>
        public static void SetFor(Piece piece, MassKind kind)
        {
            string how = How(kind);
            double mass = RefMass(piece, kind);
            List<FixedTuning.Prediction> predictions = Predictions(piece, kind);
            string what = $"{how} for {TuningChoices.Body.bodyName}, {mass:0.###} t over {predictions.Count}, " +
                "shared equally";
            int set = 0;
            foreach (FixedTuning.Prediction p in predictions)
            {
                if (IsTicked(p.Tuning))
                {
                    p.Tuning.Set(p.Spring, TuningChoices.Damping, p.Share, what, how);
                    set++;
                }
            }
            Log.Info($"{piece.Name}: {set} suspensions set {what}{FixedTuning.Describe(predictions)}");
            Modified();
        }

        /// <summary>
        /// Whether the ticked suspensions of <paramref name="piece"/> all hold what Dry, Current or Full sets them to
        /// now: for the mass of now, and the body, compression and damping ratio chosen now (the spring a body gives is not
        /// another's). The button stays lit while they do.
        /// </summary>
        public static bool Holds(Piece piece, MassKind kind)
        {
            string how = How(kind);
            List<FixedTuning.Prediction> predictions = Predictions(piece, kind);
            int held = 0;
            foreach (FixedTuning.Prediction p in predictions)
            {
                if (!IsTicked(p.Tuning))
                {
                    continue;
                }
                if (p.Tuning.tunedHow != how || Math.Abs(p.Tuning.tunedMass - p.Share) > 1e-3 * Math.Max(1.0, p.Share) ||
                    Math.Abs(p.Tuning.springRate - p.Spring) > 1e-3 * Math.Max(1.0, p.Spring) ||
                    Math.Abs(p.Tuning.dampingRatio - TuningChoices.Damping) > 1e-3)
                {
                    return false;
                }
                held++;
            }
            return held > 0;
        }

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
        /// common slider: each keeps its share of the full mass for its damper.
        /// </summary>
        public static void SetSpring(Piece piece, float spring)
        {
            string what = $"with the window's slider, {spring:0.##} kN/m";
            foreach (FixedTuning.Prediction p in Predictions(piece, MassKind.Full))
            {
                if (IsTicked(p.Tuning))
                {
                    p.Tuning.Set(spring, TuningChoices.Damping, p.Share, what, ModuleSuspensionTuning.HowSlider);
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

        /// <summary>Levels the ticked suspensions of <paramref name="piece"/> on the ground; null when started, else why
        /// not.</summary>
        public static string Level(Piece piece)
        {
            TuningChoices.Defaults();
            return Leveller.Begin(FlightGlobals.ActiveVessel, Ticked(piece), TuningChoices.Compression,
                TuningChoices.Damping);
        }

        private static void Modified()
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
        /// (<paramref name="predicted"/>), with what it carries, its mass shared equally among its legs, with the spring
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
            return FixedTuning.PredictedCompressions(piece.Suspensions, RefMass(piece, kind), Gravity());
        }

        /// <summary>The mass the bars are predicted for: tanks full in the editor, the top of the band; as they are now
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
        /// <summary>The top of the bar's fill, from 0 to 1: the compression, or full in the editor's band.</summary>
        public float Fraction;
        /// <summary>The bottom of the fill: 0, or the compression landing empty in the editor's band.</summary>
        public float Low;
        /// <summary>A folded leg never set: nothing to predict, no figure to show.</summary>
        public bool Unset;

        /// <summary>The compression at which a suspension is on its end-stop.</summary>
        public const float EndStop = 0.98f;
        /// <summary>The compression past which a suspension is close to its end-stop.</summary>
        public const float Warning = 0.75f;

        /// <summary>Whether the bar warns of the end-stop: never for a folded leg.</summary>
        public bool OnEndStop => (State == BarState.Measured || State == BarState.Predicted) && Fraction >= EndStop;
    }
}
