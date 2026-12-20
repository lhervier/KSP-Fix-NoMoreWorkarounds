using System.Collections.Generic;
using System.Globalization;
using TMPro;
using UnityEngine;
using UnityEngine.UI;
using com.github.lhervier.ksp.shared;
using com.github.lhervier.ksp.shared.ugui.button;
using com.github.lhervier.ksp.shared.ugui.slider;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.pieces;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.styles;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.ugui.body
{
    /// <summary>
    /// Shows a piece's settings as the view model reads them (the buttons lit while their setting holds, the common
    /// spring, the ticks, the bars) and sends the player's clicks to it.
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

        private ButtonController _full;
        public PieceBodyController WithFullButton(ButtonController button)
        {
            this._full = button;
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
            _full.OnClick.Add(OnFullClicked);
            _dry.OnClick.Add(OnDryClicked);
            if (_level != null)
            {
                _level.OnClick.Add(OnLevelClicked);
            }
            _all.OnClick.Add(OnAllClicked);
            _none.OnClick.Add(OnNoneClicked);
            _slider.OnValueChanged.Add(OnSliderChanged);
        }

        public void OnDestroy()
        {
            _full.OnClick.Remove(OnFullClicked);
            _dry.OnClick.Remove(OnDryClicked);
            if (_level != null)
            {
                _level.OnClick.Remove(OnLevelClicked);
            }
            _all.OnClick.Remove(OnAllClicked);
            _none.OnClick.Remove(OnNoneClicked);
            _slider.OnValueChanged.Remove(OnSliderChanged);
        }

        // ============================================
        // Methods bound to events
        // ============================================

        private void OnFullClicked() => _viewModel.SetFor(_pieceId, true);
        private void OnDryClicked() => _viewModel.SetFor(_pieceId, false);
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
                int ticked = PieceChoices.Ticked(piece).Count;
                bool any = ticked > 0;

                _full.SetLabel(ModLocalization.GetString("suspensions_full", Mass(PieceChoices.RefMass(piece, true))));
                _dry.SetLabel(ModLocalization.GetString("suspensions_dry", Mass(PieceChoices.RefMass(piece, false))));
                Light(_full, any && PieceChoices.Holds(piece, true));
                Light(_dry, any && PieceChoices.Holds(piece, false));
                _full.SetInteractable(any);
                _dry.SetInteractable(any);
                if (_level != null)
                {
                    Light(_level, PieceChoices.HoldsLevel(piece));
                    _level.SetInteractable(PieceChoices.CannotLevel(piece) == null);
                }
                _carries.gameObject.SetActive(CarriesAnything(piece));

                float min, max, spring;
                PieceChoices.SpringRange(piece, out min, out max);
                SpringState state = PieceChoices.Springs(piece, out spring);
                _slider.SetRange(Mathf.Min(min, state == SpringState.NotSet ? min : spring),
                    Mathf.Max(max, spring));
                if (state == SpringState.One || state == SpringState.Mixed)
                {
                    _slider.SetValue(spring);
                }
                _spring.text = state == SpringState.NoneTicked ? "\u2014"
                    : state == SpringState.NotSet ? ModLocalization.GetString("suspensions_notSet")
                    : state == SpringState.Mixed ? ModLocalization.GetString("suspensions_mixed")
                    : Spring(spring);

                _ticked.text = ModLocalization.GetString("suspensions_ticked", ticked, piece.Suspensions.Count);

                Dictionary<ModuleSuspensionTuning, float> predicted = PieceChoices.PredictedCompressions(piece);
                Dictionary<ModuleSuspensionTuning, float> predictedEmpty = HighLogic.LoadedSceneIsEditor
                    ? PieceChoices.PredictedCompressions(piece, false) : new Dictionary<ModuleSuspensionTuning, float>();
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
                    cell.Refresh(PieceChoices.Bar(cell.Tuning, piece, p, e), PieceChoices.IsTicked(cell.Tuning));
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

        private static bool CarriesAnything(Piece piece)
        {
            return PieceChoices.IsCarryingParent(piece) || piece.Children.Exists(PieceChoices.IsCarried);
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

        private static string Mass(double mass)
        {
            return mass.ToString("0.0", CultureInfo.InvariantCulture) + " t";
        }

        private static string Spring(float spring)
        {
            return spring.ToString(spring >= 100f ? "0" : "0.0", CultureInfo.InvariantCulture) + " kN/m";
        }
    }
}
