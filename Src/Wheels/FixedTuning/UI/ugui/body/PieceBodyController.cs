using System.Collections.Generic;
using System.Globalization;
using TMPro;
using UnityEngine;
using UnityEngine.UI;
using com.github.lhervier.ksp.shared;
using com.github.lhervier.ksp.shared.ugui.button;
using com.github.lhervier.ksp.shared.ugui.segmented;
using com.github.lhervier.ksp.shared.ugui.slider;
using com.github.lhervier.ksp.shared.ugui.textfield;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.pieces;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.styles;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.ugui.body
{
    /// <summary>
    /// Shows a piece's settings as the view model reads them (automatic or manual, the buttons lit while their setting
    /// holds, the common spring, the body, the damping ratio, the ticks, the bars) and sends the player's clicks to it.
    /// </summary>
    internal class PieceBodyController : MonoBehaviour
    {
        private bool _refreshing;

        // ============================================
        // Life cycle
        // ============================================

        private SuspensionsViewModel _viewModel;
        public PieceBodyController WithViewModel(SuspensionsViewModel viewModel)
        {
            this._viewModel = viewModel;
            return this;
        }

        private uint _pieceId;
        public PieceBodyController WithPieceId(uint pieceId)
        {
            this._pieceId = pieceId;
            return this;
        }

        /// <summary>The two options of the mode.</summary>
        public const string Auto = "auto";
        public const string Manual = "manual";

        private SegmentedController _mode;
        public PieceBodyController WithModeChoice(SegmentedController mode)
        {
            this._mode = mode;
            return this;
        }

        private List<GameObject> _manualRows = new List<GameObject>();
        public PieceBodyController WithManualRows(List<GameObject> rows)
        {
            this._manualRows = rows;
            return this;
        }

        private ButtonController _previous;
        private TextMeshProUGUI _body;
        private ButtonController _next;
        private ButtonController _here;
        public PieceBodyController WithBodyChoice(ButtonController previous, TextMeshProUGUI body, ButtonController next,
            ButtonController here)
        {
            this._previous = previous;
            this._body = body;
            this._next = next;
            this._here = here;
            return this;
        }

        private TextFieldController _damping;
        public PieceBodyController WithDampingField(TextFieldController field)
        {
            this._damping = field;
            return this;
        }

        private ButtonController _mean;
        public PieceBodyController WithMeanButton(ButtonController button)
        {
            this._mean = button;
            return this;
        }

        private ButtonController _full;
        public PieceBodyController WithFullButton(ButtonController button)
        {
            this._full = button;
            return this;
        }

        private ButtonController _current;
        public PieceBodyController WithCurrentButton(ButtonController button)
        {
            this._current = button;
            return this;
        }

        private ButtonController _dry;
        public PieceBodyController WithDryButton(ButtonController button)
        {
            this._dry = button;
            return this;
        }

        private ButtonController _level;
        public PieceBodyController WithLevelButton(ButtonController button)
        {
            this._level = button;
            return this;
        }

        private TextMeshProUGUI _carries;
        public PieceBodyController WithCarriesLabel(TextMeshProUGUI label)
        {
            this._carries = label;
            return this;
        }

        private GameObject _autoRow;
        private TextMeshProUGUI _autoSetFor;
        public PieceBodyController WithAutoSetFor(GameObject row, TextMeshProUGUI label)
        {
            this._autoRow = row;
            this._autoSetFor = label;
            return this;
        }

        private SliderController _slider;
        public PieceBodyController WithSlider(SliderController slider)
        {
            this._slider = slider;
            return this;
        }

        private TextMeshProUGUI _spring;
        public PieceBodyController WithSpringLabel(TextMeshProUGUI label)
        {
            this._spring = label;
            return this;
        }

        private Image _springWarning;
        public PieceBodyController WithSpringWarning(Image warning)
        {
            this._springWarning = warning;
            return this;
        }

        private TextMeshProUGUI _ticked;
        public PieceBodyController WithTickedLabel(TextMeshProUGUI label)
        {
            this._ticked = label;
            return this;
        }

        private ButtonController _all;
        public PieceBodyController WithAllButton(ButtonController button)
        {
            this._all = button;
            return this;
        }

        private ButtonController _none;
        public PieceBodyController WithNoneButton(ButtonController button)
        {
            this._none = button;
            return this;
        }

        private List<LegCellController> _cells = new List<LegCellController>();
        public PieceBodyController WithCells(List<LegCellController> cells)
        {
            this._cells = cells ?? new List<LegCellController>();
            return this;
        }

        private LayoutElement _bracket;
        private RectTransform _grid;
        private int _cellCount;
        public PieceBodyController WithSymmetryBracket(LayoutElement bracket, RectTransform grid, int cellCount)
        {
            this._bracket = bracket;
            this._grid = grid;
            this._cellCount = cellCount;
            return this;
        }

        public void Start()
        {
            _mode.OnSelected.Add(OnModeSelected);
            _previous.OnClick.Add(OnPreviousClicked);
            _next.OnClick.Add(OnNextClicked);
            if (_here != null)
            {
                _here.OnClick.Add(OnHereClicked);
            }
            _damping.OnEndEdit.Add(OnDampingEdited);
            _mean.OnClick.Add(OnMeanClicked);
            _full.OnClick.Add(OnFullClicked);
            _current.OnClick.Add(OnCurrentClicked);
            _dry.OnClick.Add(OnDryClicked);
            if (_level != null)
            {
                _level.OnClick.Add(OnLevelClicked);
            }
            _all.OnClick.Add(OnAllClicked);
            _none.OnClick.Add(OnNoneClicked);
            _slider.OnValueChanged.Add(OnSliderChanged);
            _slider.OnPressed.Add(OnSliderPressed);
        }

        public void OnDestroy()
        {
            _mode.OnSelected.Remove(OnModeSelected);
            _previous.OnClick.Remove(OnPreviousClicked);
            _next.OnClick.Remove(OnNextClicked);
            if (_here != null)
            {
                _here.OnClick.Remove(OnHereClicked);
            }
            _damping.OnEndEdit.Remove(OnDampingEdited);
            _mean.OnClick.Remove(OnMeanClicked);
            _full.OnClick.Remove(OnFullClicked);
            _current.OnClick.Remove(OnCurrentClicked);
            _dry.OnClick.Remove(OnDryClicked);
            if (_level != null)
            {
                _level.OnClick.Remove(OnLevelClicked);
            }
            _all.OnClick.Remove(OnAllClicked);
            _none.OnClick.Remove(OnNoneClicked);
            _slider.OnValueChanged.Remove(OnSliderChanged);
            _slider.OnPressed.Remove(OnSliderPressed);
        }

        // ============================================
        // Methods bound to events
        // ============================================

        private void OnModeSelected(string mode)
        {
            if (!_refreshing)
            {
                _viewModel.SetAuto(_pieceId, mode == Auto);
            }
        }

        private void OnDampingEdited(string text)
        {
            float value;
            if (Numbers.Parse(text, out value))
            {
                _viewModel.SetDamping(_pieceId, value);
            }
            else
            {
                Refresh();
            }
        }

        private void OnPreviousClicked() => _viewModel.StepBody(_pieceId, -1);
        private void OnNextClicked() => _viewModel.StepBody(_pieceId, 1);
        private void OnHereClicked() => _viewModel.BodyHere(_pieceId);
        private void OnMeanClicked() => _viewModel.SetFor(_pieceId, MassKind.Mean);
        private void OnFullClicked() => _viewModel.SetFor(_pieceId, MassKind.Full);
        private void OnCurrentClicked() => _viewModel.SetFor(_pieceId, MassKind.Current);
        private void OnDryClicked() => _viewModel.SetFor(_pieceId, MassKind.Dry);
        private void OnLevelClicked() => _viewModel.Level(_pieceId);
        private void OnAllClicked() => _viewModel.SetAllTicked(_pieceId, true);
        private void OnNoneClicked() => _viewModel.SetAllTicked(_pieceId, false);

        private void OnSliderChanged(float value)
        {
            if (!_refreshing)
            {
                _viewModel.SetSpring(_pieceId, value);
            }
        }

        /// <summary>Pressing the handle, without moving it, sets different springs to the value it stands at, their mean.
        /// </summary>
        private void OnSliderPressed()
        {
            Piece piece = _viewModel.Find(_pieceId);
            float spring;
            if (piece != null && PieceChoices.Springs(piece, out spring) == SpringState.Mixed)
            {
                _viewModel.SetSpring(_pieceId, _slider.GetValue());
            }
        }

        // ============================================
        // Public API
        // ============================================

        public void Refresh()
        {
            Piece piece = _viewModel != null ? _viewModel.Find(_pieceId) : null;
            if (piece == null)
            {
                return;
            }
            _refreshing = true;
            try
            {
                bool auto = PieceChoices.IsAuto(piece);
                _mode.SetSelected(auto ? Auto : Manual);
                foreach (GameObject row in _manualRows)
                {
                    if (row.activeSelf == auto)
                    {
                        row.SetActive(!auto);
                    }
                }

                _grid.GetComponent<GridLayoutGroup>().cellSize = new Vector2(SuspensionsPalette.CellWidth,
                    auto ? SuspensionsPalette.CellHeightAuto : SuspensionsPalette.CellHeight);

                CelestialBody body = PieceChoices.BodyOf(piece);
                _body.text = body.displayName.LocalizeRemoveGender();
                if (_here != null)
                {
                    CelestialBody at = FlightGlobals.ActiveVessel != null ? FlightGlobals.ActiveVessel.mainBody : null;
                    _here.SetInteractable(at != null && at.hasSolidSurface && at != body);
                }
                // A field being typed in keeps what the player types.
                float damping;
                bool oneDamping = PieceChoices.Damping(piece, out damping);
                if (!_damping.IsFocused())
                {
                    _damping.SetText(oneDamping ? damping.ToString("0.00", CultureInfo.InvariantCulture) : "");
                }

                int ticked = PieceChoices.Ticked(piece).Count;
                bool any = ticked > 0;

                RefreshMassButton(_dry, "suspensions_dry", piece, MassKind.Dry, any);
                RefreshMassButton(_mean, "suspensions_mean", piece, MassKind.Mean, any);
                RefreshMassButton(_current, "suspensions_current", piece, MassKind.Current, any);
                RefreshMassButton(_full, "suspensions_full", piece, MassKind.Full, any);
                if (_level != null)
                {
                    Light(_level, PieceChoices.HoldsLevel(piece));
                    _level.SetInteractable(PieceChoices.CannotLevel(piece) == null);
                }
                _carries.gameObject.SetActive(PieceLoads.CarriesAnything(piece));
                if (_autoRow.activeSelf != auto)
                {
                    _autoRow.SetActive(auto);
                }
                if (auto)
                {
                    _autoSetFor.text = ModLocalization.GetString("suspensions_autoSetFor",
                        Mass(PieceLoads.RefMass(piece, MassKind.Mean)),
                        Mass(PieceLoads.RefMass(piece, MassKind.Current)),
                        AutoBody(piece).displayName.LocalizeRemoveGender());
                }

                float min, max, spring;
                PieceChoices.SpringRange(piece, out min, out max);
                SpringState state = PieceChoices.Springs(piece, out spring);
                List<float> springs = PieceChoices.SpringValues(piece);
                bool mixed = state == SpringState.Mixed && springs.Count > 0;
                float softest = springs.Count > 0 ? Mathf.Min(springs.ToArray()) : min;
                float stiffest = springs.Count > 0 ? Mathf.Max(springs.ToArray()) : min;
                _slider.SetRange(Mathf.Min(min, softest), Mathf.Max(max, stiffest));
                // Different springs: a line at each, and the handle at their mean, without the fill that reads as a value.
                _slider.SetMarks(mixed ? springs : null);
                _slider.SetFillVisible(!mixed);
                if (springs.Count > 0)
                {
                    _slider.SetValue(mixed ? Mean(springs) : spring);
                }
                _springWarning.enabled = mixed;
                _spring.text = state == SpringState.NoneTicked ? "\u2014"
                    : state == SpringState.NotSet ? ModLocalization.GetString("suspensions_notSet")
                    : mixed ? SpringSpan(softest, stiffest)
                    : Spring(spring);

                _ticked.text = ModLocalization.GetString("suspensions_ticked", ticked, piece.Suspensions.Count);

                Dictionary<ModuleSuspensionTuning, float> predicted = PieceChoices.PredictedCompressions(piece,
                    PieceChoices.BarMass);
                Dictionary<ModuleSuspensionTuning, float> predictedEmpty = HighLogic.LoadedSceneIsEditor
                    ? PieceChoices.PredictedCompressions(piece, MassKind.Dry)
                    : new Dictionary<ModuleSuspensionTuning, float>();
                foreach (LegCellController cell in _cells)
                {
                    if (cell == null || cell.Tuning == null)
                    {
                        continue;
                    }
                    float p, e;
                    if (!predicted.TryGetValue(cell.Tuning, out p))
                    {
                        p = -1f;
                    }
                    if (!predictedEmpty.TryGetValue(cell.Tuning, out e))
                    {
                        e = -1f;
                    }
                    cell.Refresh(PieceChoices.Bar(cell.Tuning, piece, p, e), auto || PieceChoices.IsTicked(cell.Tuning),
                        auto);
                }
            }
            finally
            {
                _refreshing = false;
            }
        }

        /// <summary>
        /// Keeps the symmetry bracket as wide as the first row of cells, once the layout has given the grid its width.
        /// </summary>
        public void LateUpdate()
        {
            if (_bracket == null || _grid == null || _cellCount == 0)
            {
                return;
            }
            float step = SuspensionsPalette.CellWidth + SuspensionsPalette.CellSpacing;
            int perRow = Mathf.Max(1, Mathf.FloorToInt((_grid.rect.width + SuspensionsPalette.CellSpacing) / step));
            float width = Mathf.Min(_cellCount, perRow) * step - SuspensionsPalette.CellSpacing;
            if (!Mathf.Approximately(_bracket.preferredWidth, width))
            {
                _bracket.minWidth = _bracket.preferredWidth = width;
            }
        }

        // ============================================
        // Internal helpers
        // ============================================

        /// <summary>Writes on a button the mass it sets the piece for, and lights it while its setting holds.</summary>
        private static void RefreshMassButton(ButtonController button, string key, Piece piece, MassKind kind, bool any)
        {
            button.SetLabel(ModLocalization.GetString(key, Mass(PieceLoads.RefMass(piece, kind))));
            Light(button, any && PieceChoices.Holds(piece, kind));
            button.SetInteractable(any);
        }

        private static void Light(ButtonController button, bool lit)
        {
            if (lit)
            {
                button.SetColors(SuspensionsPalette.LitColor, SuspensionsPalette.LitHoverColor,
                    SuspensionsPalette.LitTextColor);
            }
            else
            {
                button.SetColors(SuspensionsPalette.ButtonColor, SuspensionsPalette.ButtonHoverColor,
                    SuspensionsPalette.ButtonTextColor);
            }
        }

        /// <summary>The body automatic set the piece for: the one its suspensions keep, else the window's.</summary>
        internal static CelestialBody AutoBody(Piece piece)
        {
            ModuleSuspensionTuning tuned = piece.Suspensions.Find(t => t.IsAuto && t.tunedBody != "");
            CelestialBody body = tuned != null ? FlightGlobals.Bodies.Find(b => b.bodyName == tuned.tunedBody) : null;
            return body ?? PieceChoices.BodyOf(piece);
        }

        internal static string Mass(double mass)
        {
            return mass.ToString("0.0", CultureInfo.InvariantCulture) + " t";
        }

        internal static string Spring(float spring)
        {
            return SpringFigure(spring) + " kN/m";
        }

        private static string SpringFigure(float spring)
        {
            return spring.ToString(spring >= 100f ? "0" : "0.0", CultureInfo.InvariantCulture);
        }

        /// <summary>The softest and the stiffest; one figure when they read the same.</summary>
        private static string SpringSpan(float softest, float stiffest)
        {
            string low = SpringFigure(softest);
            return (low != SpringFigure(stiffest) ? low + " \u2013 " : "") + Spring(stiffest);
        }

        private static float Mean(List<float> values)
        {
            float sum = 0f;
            foreach (float value in values)
            {
                sum += value;
            }
            return sum / values.Count;
        }
    }
}
