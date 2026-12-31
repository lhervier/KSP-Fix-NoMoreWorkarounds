using TMPro;
using UnityEngine;
using UnityEngine.UI;
using com.github.lhervier.ksp.shared;
using com.github.lhervier.ksp.shared.ugui;
using com.github.lhervier.ksp.shared.ugui.button;
using com.github.lhervier.ksp.shared.ugui.checkbox;
using com.github.lhervier.ksp.shared.ugui.gauge;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.pieces;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.styles;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.ugui.body
{
    /// <summary>
    /// Shows one suspension's spring, and its bar as its piece's body hands it over, sends its tick to the view model, and opens the
    /// part's window from its gear. Highlights the part on the vessel while the cell is hovered.
    /// </summary>
    internal class LegCellController : MonoBehaviour
    {
        private bool _refreshing;

        // ============================================
        // Life cycle
        // ============================================

        private SuspensionsViewModel _viewModel;
        public LegCellController WithViewModel(SuspensionsViewModel viewModel)
        {
            this._viewModel = viewModel;
            return this;
        }

        private ModuleSuspensionTuning _tuning;
        public LegCellController WithTuning(ModuleSuspensionTuning tuning)
        {
            this._tuning = tuning;
            return this;
        }

        private Image _background;
        public LegCellController WithBackground(Image background)
        {
            this._background = background;
            return this;
        }

        private PointerHandler _hover;
        public LegCellController WithHover(PointerHandler hover)
        {
            this._hover = hover;
            return this;
        }

        private readonly PartHighlight _highlight = new PartHighlight();

        private CheckboxController _tick;
        public LegCellController WithTick(CheckboxController tick)
        {
            this._tick = tick;
            return this;
        }

        private CanvasGroup _fade;
        public LegCellController WithFade(CanvasGroup fade)
        {
            this._fade = fade;
            return this;
        }

        private TextMeshProUGUI _state;
        public LegCellController WithStateLabel(TextMeshProUGUI label)
        {
            this._state = label;
            return this;
        }

        private GaugeController _gauge;
        public LegCellController WithGauge(GaugeController gauge)
        {
            this._gauge = gauge;
            return this;
        }

        private TextMeshProUGUI _percent;
        public LegCellController WithPercentLabel(TextMeshProUGUI label)
        {
            this._percent = label;
            return this;
        }

        private TextMeshProUGUI _spring;
        public LegCellController WithSpringLabel(TextMeshProUGUI label)
        {
            this._spring = label;
            return this;
        }

        private ButtonController _gear;
        public LegCellController WithGearButton(ButtonController gear)
        {
            this._gear = gear;
            return this;
        }

        public void Start()
        {
            if (_tick != null)
            {
                _tick.OnToggled.Add(OnTickToggled);
            }
            if (_gear != null)
            {
                _gear.OnClick.Add(OnGearClicked);
            }
            if (_hover != null)
            {
                _hover.OnEnter = OnCellEnter;
                _hover.OnExit = _highlight.Clear;
            }
        }

        public void OnDestroy()
        {
            if (_tick != null)
            {
                _tick.OnToggled.Remove(OnTickToggled);
            }
            if (_gear != null)
            {
                _gear.OnClick.Remove(OnGearClicked);
            }
            if (_hover != null)
            {
                _hover.OnEnter = null;
                _hover.OnExit = null;
            }
            _highlight.Clear();
        }

        // ============================================
        // Methods bound to events
        // ============================================

        /// <summary>A closed window, or a tree built again, leaves no part highlighted.</summary>
        public void OnDisable()
        {
            _highlight.Clear();
        }

        private void OnCellEnter()
        {
            _highlight.Add(_tuning != null ? _tuning.part : null);
        }

        private void OnTickToggled(bool value)
        {
            if (!_refreshing && _viewModel != null && _tuning != null)
            {
                _viewModel.SetTicked(_tuning, value);
            }
        }

        private void OnGearClicked()
        {
            if (_tuning != null && UIPartActionController.Instance != null)
            {
                UIPartActionController.Instance.SpawnPartActionWindow(_tuning.part);
            }
        }

        // ============================================
        // Public API
        // ============================================

        /// <summary>The least height of the editor's band, as a fraction of the bar.</summary>
        private const float MinBand = 0.03f;

        /// <summary>
        /// Red where the flight warns (too stiff, too soft or on the end-stop: <see cref="SuspensionWatch"/>), amber as a
        /// compression comes near either, green in between.
        /// </summary>
        private static Color Shade(float compression)
        {
            return compression < SuspensionWatch.StiffBelow || compression > SuspensionWatch.SoftAbove
                    ? SuspensionsPalette.EndStopColor
                : compression < Bar.StiffWarning || compression > Bar.Warning ? SuspensionsPalette.WarningColor
                : SuspensionsPalette.FineColor;
        }

        public ModuleSuspensionTuning Tuning => _tuning;

        /// <summary>Shows <paramref name="bar"/>, and whether the suspension is ticked; without its tick in automatic, where
        /// there is nothing to choose.</summary>
        public void Refresh(Bar bar, bool ticked, bool auto)
        {
            _refreshing = true;
            try
            {
                _tick.SetChecked(ticked);
                if (_tick.gameObject.activeSelf == auto)
                {
                    _tick.gameObject.SetActive(!auto);
                }
                _fade.alpha = ticked ? 1f : SuspensionsPalette.UntickedAlpha;
                _background.color = ticked && !auto ? SuspensionsPalette.CellTickedColor : Color.clear;

                Color fill;
                string state = "";
                Color stateColor = SuspensionsPalette.EndStopColor;
                bool grey = false;
                switch (bar.State)
                {
                    case BarState.Folded:
                        fill = SuspensionsPalette.FoldedColor;
                        state = ModLocalization.GetString("suspensions_folded");
                        stateColor = SuspensionsPalette.StateGreyColor;
                        grey = true;
                        break;
                    case BarState.Broken:
                        // No spring left: the leg stretched out, its whole bar, in red.
                        fill = SuspensionsPalette.EndStopColor;
                        state = ModLocalization.GetString("suspensions_broken");
                        grey = true;
                        break;
                    case BarState.InTheAir:
                    case BarState.NotSet:
                        fill = SuspensionsPalette.FoldedColor;
                        grey = true;
                        break;
                    default:
                        fill = Shade(bar.Fraction);
                        if (bar.OnEndStop)
                        {
                            state = ModLocalization.GetString("suspensions_endStop");
                        }
                        break;
                }
                if (bar.State == BarState.Predicted)
                {
                    // The editor's band, from landing empty to landing full: a little height kept so a narrow band shows.
                    float high = Mathf.Max(bar.Fraction, Mathf.Min(bar.Low + MinBand, 1f));
                    // What is left of the leg: the deepest compression at the bottom of the band.
                    _gauge.SetBand(1f - high, 1f - Mathf.Min(bar.Low, high - MinBand));
                    _gauge.SetFillGradient(Shade(bar.Fraction), Shade(bar.Low));
                }
                else
                {
                    // The whole bar is the leg stretched out, the fill what is left of it once pushed in.
                    _gauge.SetValue(1f - bar.Fraction);
                    _gauge.SetFillColor(fill);
                }
                float target = TuningChoices.Compression > 0f ? TuningChoices.Compression : FixedTuning.Compression;
                _gauge.SetMarker(1f - target);
                _state.text = state;
                _state.color = stateColor;
                _percent.text = bar.State == BarState.NotSet || bar.State == BarState.InTheAir ||
                    bar.State == BarState.Broken || bar.Unset ? "\u2014"
                    : bar.State == BarState.Predicted
                        ? Mathf.RoundToInt(bar.Low * 100f) + "\u2013" + Mathf.RoundToInt(bar.Fraction * 100f)
                        : Mathf.RoundToInt(bar.Fraction * 100f) + " %";
                _spring.text = _tuning.IsTuned ? PieceBodyController.Spring(_tuning.springRate) : "\u2014";
                _percent.color = grey ? SuspensionsPalette.PercentGreyColor : SuspensionsPalette.PercentColor;
            }
            finally
            {
                _refreshing = false;
            }
        }
    }
}
