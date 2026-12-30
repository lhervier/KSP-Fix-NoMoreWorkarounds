using System.Collections.Generic;
using com.github.lhervier.ksp.shared;
using ModuleWheels;
using UnityEngine;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.pieces;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning
{
    /// <summary>
    /// The spring and damping the player sets on a part's suspension, in place of the game's two multipliers and its
    /// automatic mode. Added by ModuleManager to every part with a <see cref="ModuleWheelSuspension"/>; saved with the
    /// craft and the vessel. Until the player sets it, a suspension is in automatic
    /// (<see cref="AutoTuning"/>).
    /// </summary>
    public class ModuleSuspensionTuning : PartModule
    {
        /// <summary>The spring rate, in kN/m. 0 until the suspension is set.</summary>
        [KSPField(isPersistant = true, guiActive = true, guiActiveEditor = true,
            guiName = Loc.Prefix + "suspensionTuning_spring", guiUnits = " kN/m", guiFormat = "0.##")]
        [UI_FloatRange(scene = UI_Scene.All, minValue = 1f, maxValue = 100f, stepIncrement = 1f,
            affectSymCounterparts = UI_Scene.All)]
        public float springRate = 0f;

        /// <summary>
        /// The damping ratio: 1 stops the wheel without a bounce, 0.7 lets it overshoot a little, below 0.3 it bounces.
        /// </summary>
        [KSPField(isPersistant = true, guiActive = true, guiActiveEditor = true,
            guiName = Loc.Prefix + "suspensionTuning_dampingRatio", guiFormat = "0.00")]
        [UI_FloatRange(scene = UI_Scene.All, minValue = 0.05f, maxValue = 1.5f, stepIncrement = 0.05f,
            affectSymCounterparts = UI_Scene.All)]
        public float dampingRatio = 0.7f;

        /// <summary>
        /// The mass the suspension was set to carry, in t, which turns the damping ratio into a damper; 0 when unknown
        /// (spring typed by hand on a suspension never set), the vessel's mass shared among its suspensions then.
        /// </summary>
        [KSPField(isPersistant = true)]
        public float tunedMass = 0f;

        /// <summary>What the last setting was made for, as the player reads it: the body, the mass, how.</summary>
        [KSPField(isPersistant = true)]
        public string tunedFor = "";

        /// <summary>
        /// How the last setting was made, for the suspension window: for the full, current or dry mass of its piece
        /// (<see cref="HowFull"/>, <see cref="HowCurrent"/>, <see cref="HowDry"/>), by levelling on the ground
        /// (<see cref="HowLevel"/>), with the window's common slider (<see cref="HowSlider"/>), for its mean mass, or left as automatic had
        /// set it (<see cref="HowMean"/>), by hand in the part's window (<see cref="HowManual"/>), by the test tools (<see cref="HowTool"/>); in automatic, <see cref="HowAuto"/>, or
        /// empty until it is worked out.
        /// </summary>
        [KSPField(isPersistant = true)]
        public string tunedHow = "";

        /// <summary>
        /// The compression the last levelling left the suspension at, in fraction of its travel: wheels mounted at
        /// different heights each have their own. Negative when its wheel did not touch; 0 when never levelled, or
        /// levelled before this field existed, every wheel at the compression asked for then.
        /// </summary>
        [KSPField(isPersistant = true)]
        public float levelledAt = 0f;

        /// <summary>The mean compression that levelling aimed at, in fraction of the travel.</summary>
        [KSPField(isPersistant = true)]
        public float levelledFor = 0f;

        /// <summary>The body the setting is made for, by name: the one an automatic setting was worked out for, or the one the
        /// player chose for the piece, which the window predicts for. Empty when unknown.</summary>
        [KSPField(isPersistant = true)]
        public string tunedBody = "";

        /// <summary>
        /// Whether the suspension is ticked in the window: in manual, it carries its share of its piece, and the window's
        /// buttons set it; unticked, it carries nothing, a leg off the ground. Automatic counts every suspension ticked.
        /// Kept by the craft and the save.
        /// </summary>
        [KSPField(isPersistant = true)]
        public bool ticked = true;

        /// <summary>Whether an automatic setting is to be worked out again at the next physics step.</summary>
        [KSPField(isPersistant = true)]
        public bool autoStale = true;

        public const string HowAuto = "auto";
        public const string HowMean = "mean";
        public const string HowTool = "tool";
        public const string HowFull = "full";
        public const string HowCurrent = "current";
        public const string HowDry = "dry";
        public const string HowLevel = "level";
        public const string HowSlider = "slider";
        public const string HowManual = "manual";

        /// <summary>The spring slider's ends, as factors of the spring predicted for the suspension.</summary>
        private const float SoftestFactor = 0.05f;
        private const float StiffestFactor = 2f;

        /// <summary>Whether the part's window shows the spring and the damping ratio.</summary>
        private bool shown;

        /// <summary>Whether that window shows the suspension in automatic.</summary>
        private bool shownAuto;

        private float nextRange;

        /// <summary>Whether the suspension has a setting of the fix's.</summary>
        public bool IsTuned => springRate > 0f;

        /// <summary>Whether the fix sets the suspension by itself, the player having left it to.</summary>
        public bool IsAuto => string.IsNullOrEmpty(tunedHow) || tunedHow == HowAuto;

        /// <summary>The part's suspension, which this module sets.</summary>
        public ModuleWheelSuspension Suspension { get; private set; }

        public override void OnStart(StartState state)
        {
            base.OnStart(state);
            Suspension = part.FindModuleImplementing<ModuleWheelSuspension>();
            shown = FixedTuning.Enabled && Suspension != null;
            ShowMode();
            if (!shown)
            {
                return;
            }
            UpdateSpringRange();
            // A spring or a damping ratio picked in the part's window is a setting by hand, of the part and of the
            // symmetry counterparts the game copies the value to (UIPartActionFieldItem.SetSymCounterpartValue).
            foreach (UI_Control control in new[] { Fields[nameof(springRate)].uiControlEditor,
                Fields[nameof(springRate)].uiControlFlight, Fields[nameof(dampingRatio)].uiControlEditor,
                Fields[nameof(dampingRatio)].uiControlFlight })
            {
                if (control != null)
                {
                    control.onFieldChanged += OnPickedByHand;
                    control.onSymmetryFieldChanged += OnPickedByHand;
                }
            }
            // The game's own multipliers and automatic mode no longer set anything.
            Suspension.Fields["springTweakable"].guiActive = false;
            Suspension.Fields["springTweakable"].guiActiveEditor = false;
            Suspension.Fields["damperTweakable"].guiActive = false;
            Suspension.Fields["damperTweakable"].guiActiveEditor = false;
            BaseEvent toggle = Suspension.Events["EvtAutoSpringDamperToggle"];
            if (toggle != null)
            {
                toggle.guiActive = false;
                toggle.guiActiveEditor = false;
            }
        }

        /// <summary>Has the vessel being built worked out when due, and keeps the spring slider's range up to date with the vessel while the part's window is open.</summary>
        private void Update()
        {
            if (shown && HighLogic.LoadedSceneIsEditor)
            {
                AutoTuning.StepEditor();
            }
            if (!shown || part.PartActionWindow == null)
            {
                return;
            }
            if (shownAuto != IsAuto)
            {
                ShowMode();
            }
            if (Time.unscaledTime >= nextRange)
            {
                nextRange = Time.unscaledTime + 0.5f;
                UpdateSpringRange();
            }
        }

        /// <summary>Shows in the part's window the mode, and the spring and the damping ratio only when the player sets
        /// them.</summary>
        private void ShowMode()
        {
            shownAuto = IsAuto;
            foreach (string name in new[] { nameof(springRate), nameof(dampingRatio) })
            {
                Fields[name].guiActive = shown && !shownAuto;
                Fields[name].guiActiveEditor = shown && !shownAuto;
            }
            BaseEvent mode = Events[nameof(ToggleAuto)];
            mode.guiActive = shown;
            mode.guiActiveEditor = shown;
            mode.guiName = ModLocalization.GetString(shownAuto ? "suspensionTuning_auto" : "suspensionTuning_manual");
        }

        /// <summary>The part's window's line: from automatic to set by the player and back, with the symmetry
        /// counterparts.</summary>
        [KSPEvent(active = true, guiActive = true, guiActiveEditor = true, guiName = "")]
        public void ToggleAuto()
        {
            bool auto = !IsAuto;
            List<Part> parts = new List<Part> { part };
            parts.AddRange(part.symmetryCounterparts);
            foreach (ModuleSuspensionTuning t in FixedTuning.TuningsOf(parts))
            {
                t.SetAuto(auto);
            }
            PieceChoices.Modified();
        }

        /// <summary>
        /// Hands the suspension to the fix, which works it out at the next physics step (in the editor, when told the ship
        /// is modified), or to the player, who starts from what automatic gave. Automatic writes over the player's setting,
        /// which is not kept.
        /// </summary>
        public void SetAuto(bool auto)
        {
            if (auto == IsAuto)
            {
                return;
            }
            if (!auto && !IsTuned)
            {
                // Never worked out yet: a vessel that has not met physics.
                Piece piece = PieceChoices.PieceOf(this);
                if (piece != null)
                {
                    AutoTuning.WorkOut(piece, PieceChoices.BodyOf(piece));
                }
            }
            tunedHow = auto ? HowAuto : HowMean;
            autoStale = auto;
            ShowMode();
        }

        /// <summary>Marks a value picked in the part's window as a setting by hand.</summary>
        private void OnPickedByHand(BaseField field, object previous)
        {
            tunedHow = HowManual;
        }

        /// <summary>Sets the suspension, and records what for and how (one of the <c>How</c> constants).</summary>
        public void Set(float spring, float damping, float mass, string what, string how, string body = "")
        {
            springRate = spring;
            dampingRatio = damping;
            tunedMass = mass;
            tunedFor = what;
            tunedHow = how ?? "";
            tunedBody = body;
            autoStale = string.IsNullOrEmpty(how);
            if (shown)
            {
                UpdateSpringRange();
            }
        }

        /// <summary>
        /// Sets the range of the spring's slider, from <see cref="SoftestFactor"/> to <see cref="StiffestFactor"/>
        /// times the spring predicted for the suspension, widened to hold the spring set: never down to 0 once the
        /// suspension is set.
        /// </summary>
        private void UpdateSpringRange()
        {
            float predicted = PredictedSpring();
            // About a hundred steps up to the prediction, on round values.
            float step = Round(predicted / 100f);
            float softest = Mathf.Max(step, Mathf.Floor(SoftestFactor * predicted / step) * step);
            float stiffest = Mathf.Ceil(StiffestFactor * predicted / step) * step;
            // The game's slider writes back into the field any value outside its range, as soon as the value changes
            // (UIPartActionFloatRange): the spring set must always lie within it. A suspension never set (0) opens the
            // range down to 0, and the first spring picked closes it again.
            softest = Mathf.Min(softest, springRate);
            stiffest = Mathf.Max(stiffest, springRate);
            BaseField field = Fields[nameof(springRate)];
            foreach (UI_Control control in new[] { field.uiControlEditor, field.uiControlFlight })
            {
                UI_FloatRange range = control as UI_FloatRange;
                if (range != null)
                {
                    range.minValue = softest;
                    range.maxValue = stiffest;
                    range.stepIncrement = step;
                }
            }
        }

        /// <summary>
        /// Returns the spring predicted for this suspension, in kN/m, as in automatic, on the body the vessel is at
        /// or the one chosen for its piece. Without a prediction (no mass yet, part not
        /// attached), the spring set, else a tenth of the one that holds the part's maximum load on Kerbin at the end
        /// of its travel.
        /// </summary>
        private float PredictedSpring()
        {
            Piece piece = PieceChoices.PieceOf(this);
            if (piece != null)
            {
                foreach (FixedTuning.Prediction p in AutoTuning.Predictions(piece, PieceChoices.BodyOf(piece)))
                {
                    if (p.Tuning == this && p.Spring > 0f)
                    {
                        return p.Spring;
                    }
                }
            }
            if (springRate > 0f)
            {
                return springRate;
            }
            float travel = Suspension.suspensionDistance * part.rescaleFactor;
            return Suspension.maximumLoad > 0f && travel > 0f
                ? Suspension.maximumLoad * (float)PhysicsGlobals.GravitationalAcceleration / travel / 10f : 50f;
        }

        /// <summary>Rounds a step to one significant figure, at least 0.01.</summary>
        private static float Round(float step)
        {
            if (step <= 0.01f)
            {
                return 0.01f;
            }
            float power = Mathf.Pow(10f, Mathf.Floor(Mathf.Log10(step)));
            return Mathf.Round(step / power) * power;
        }
    }
}
