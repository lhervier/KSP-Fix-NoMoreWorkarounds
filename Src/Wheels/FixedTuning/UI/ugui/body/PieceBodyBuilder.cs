using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.UI;
using com.github.lhervier.ksp.shared;
using com.github.lhervier.ksp.shared.ugui;
using com.github.lhervier.ksp.shared.ugui.button;
using com.github.lhervier.ksp.shared.ugui.slider;
using com.github.lhervier.ksp.shared.ugui.sprites;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.pieces;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.styles;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.ugui.body
{
    /// <summary>
    /// The body of a piece with suspensions: Dry, Current, Full (and Level in flight) for its ticked suspensions, the
    /// common spring, how many are ticked with All and None, a cell per suspension, and how they stand in symmetry.
    /// </summary>
    internal class PieceBodyBuilder : IUGUIBuilder<PieceBodyController>
    {
        private SuspensionsViewModel _viewModel;
        public PieceBodyBuilder WithViewModel(SuspensionsViewModel viewModel)
        {
            this._viewModel = viewModel;
            return this;
        }

        private Piece _piece;
        public PieceBodyBuilder WithPiece(Piece piece)
        {
            this._piece = piece;
            return this;
        }

        public PieceBodyController Build()
        {
            var go = new GameObject("PieceBody", typeof(RectTransform));
            var layout = go.AddComponent<VerticalLayoutGroup>();
            int padV = Mathf.RoundToInt(SuspensionsPalette.BodyPaddingV);
            layout.padding = new RectOffset(Mathf.RoundToInt(SuspensionsPalette.BodyPaddingLeft),
                Mathf.RoundToInt(SuspensionsPalette.BodyPaddingRight), padV, padV + 2);
            layout.spacing = SuspensionsPalette.BodySpacing;
            layout.childAlignment = TextAnchor.UpperLeft;
            layout.childControlWidth = true;
            layout.childControlHeight = true;
            layout.childForceExpandWidth = true;
            layout.childForceExpandHeight = false;

            // Set for: a mass, Dry, Current, Full; on a second line, Level and what the masses count.
            Transform setRow = Row(go.transform, "SetFor");
            Label(setRow, ModLocalization.GetString("suspensions_setFor"), SuspensionsPalette.LabelFontSize,
                SuspensionsPalette.LabelColor, SuspensionsPalette.RowLabelWidth);
            ButtonController dry = MassButton(setRow, "Dry", "suspensions_dryTip");
            ButtonController current = MassButton(setRow, "Current", "suspensions_currentTip");
            ButtonController full = MassButton(setRow, "Full", "suspensions_fullTip");
            Transform levelRow = Row(go.transform, "SetForMore");
            Label(levelRow, "", SuspensionsPalette.LabelFontSize, SuspensionsPalette.LabelColor,
                SuspensionsPalette.RowLabelWidth);
            ButtonController level = null;
            if (HighLogic.LoadedSceneIsFlight)
            {
                level = TextButton(levelRow, "Level", SuspensionsPalette.ButtonHeight, 11);
                level.SetLabel(ModLocalization.GetString("suspensions_level"));
                Tooltips.Attach(level.gameObject, ModLocalization.GetString("suspensions_levelTip"));
            }
            TextMeshProUGUI carries = Label(levelRow, ModLocalization.GetString("suspensions_withWhatItCarries"),
                SuspensionsPalette.SmallFontSize, SuspensionsPalette.SmallColor, -1f);

            // Spring: slider and value.
            Transform springRow = Row(go.transform, "Spring");
            Label(springRow, ModLocalization.GetString("suspensions_spring"), SuspensionsPalette.LabelFontSize,
                SuspensionsPalette.LabelColor, SuspensionsPalette.RowLabelWidth);
            SliderController slider = new SliderBuilder()
                .WithParent(springRow)
                .WithMin(0f)
                .WithMax(1f)
                .WithValue(0f)
                .Build();
            var sliderLe = slider.GetComponent<LayoutElement>() ?? slider.gameObject.AddComponent<LayoutElement>();
            sliderLe.flexibleWidth = 1f;
            TextMeshProUGUI springValue = Label(springRow, "", 12, SuspensionsPalette.ValueColor, 78f);
            springValue.alignment = TextAlignmentOptions.MidlineRight;

            // Ticked: count, All, None.
            Transform tickRow = Row(go.transform, "Ticked");
            TextMeshProUGUI tickedCount = Label(tickRow, "", SuspensionsPalette.SmallFontSize,
                SuspensionsPalette.SmallColor, -1f);
            ButtonController all = TextButton(tickRow, "All", SuspensionsPalette.SmallButtonHeight, 10);
            all.SetLabel(ModLocalization.GetString("suspensions_all"));
            ButtonController none = TextButton(tickRow, "None", SuspensionsPalette.SmallButtonHeight, 10);
            none.SetLabel(ModLocalization.GetString("suspensions_none"));

            // A cell per suspension, wrapped.
            var gridGo = new GameObject("Legs", typeof(RectTransform));
            gridGo.transform.SetParent(go.transform, false);
            var grid = gridGo.AddComponent<GridLayoutGroup>();
            grid.cellSize = new Vector2(SuspensionsPalette.CellWidth, SuspensionsPalette.CellHeight);
            grid.spacing = new Vector2(SuspensionsPalette.CellSpacing, SuspensionsPalette.CellSpacing);
            grid.startCorner = GridLayoutGroup.Corner.UpperLeft;
            grid.startAxis = GridLayoutGroup.Axis.Horizontal;
            grid.childAlignment = TextAnchor.UpperLeft;
            grid.constraint = GridLayoutGroup.Constraint.Flexible;
            List<LegCellController> cells = new List<LegCellController>();
            if (_piece != null)
            {
                for (int i = 0; i < _piece.Suspensions.Count; i++)
                {
                    ModuleSuspensionTuning t = _piece.Suspensions[i];
                    LegCellController cell = new LegCellBuilder()
                        .WithViewModel(_viewModel)
                        .WithTuning(t)
                        .WithLabel(ShortTitle(t.part) + " #" + (i + 1))
                        .Build();
                    cell.transform.SetParent(gridGo.transform, false);
                    cells.Add(cell);
                }
            }

            // How they stand in symmetry: a bracket under the cells, as wide as their row (set by the controller).
            string symmetryText = Symmetry(_piece);
            var bracketRowGo = new GameObject("SymmetryRow", typeof(RectTransform));
            bracketRowGo.transform.SetParent(go.transform, false);
            var bracketRow = bracketRowGo.AddComponent<HorizontalLayoutGroup>();
            bracketRow.childAlignment = TextAnchor.MiddleLeft;
            bracketRow.childControlWidth = true;
            bracketRow.childControlHeight = true;
            bracketRow.childForceExpandWidth = false;
            bracketRow.childForceExpandHeight = false;
            var bracketGo = new GameObject("SymmetryBracket", typeof(RectTransform));
            bracketGo.transform.SetParent(bracketRowGo.transform, false);
            var bracket = bracketGo.AddComponent<HorizontalLayoutGroup>();
            bracket.spacing = 6f;
            bracket.childAlignment = TextAnchor.MiddleCenter;
            bracket.childControlWidth = true;
            bracket.childControlHeight = true;
            bracket.childForceExpandWidth = false;
            bracket.childForceExpandHeight = false;
            LayoutElement bracketLe = bracketGo.AddComponent<LayoutElement>();
            // Its lines stretch within it; the bracket itself keeps the width of the cells.
            bracketLe.flexibleWidth = 0f;
            BracketLine(bracketGo.transform);
            TextMeshProUGUI symmetry = Label(bracketGo.transform, symmetryText, SuspensionsPalette.SmallFontSize,
                SuspensionsPalette.SmallColor, -1f);
            symmetry.alignment = TextAlignmentOptions.Center;
            BracketLine(bracketGo.transform);
            bracketRowGo.SetActive(!string.IsNullOrEmpty(symmetryText));

            return go
                .AddComponent<PieceBodyController>()
                .WithViewModel(_viewModel)
                .WithPieceId(_piece != null ? _piece.Id : 0)
                .WithFullButton(full)
                .WithCurrentButton(current)
                .WithDryButton(dry)
                .WithLevelButton(level)
                .WithCarriesLabel(carries)
                .WithSlider(slider)
                .WithSpringLabel(springValue)
                .WithTickedLabel(tickedCount)
                .WithAllButton(all)
                .WithNoneButton(none)
                .WithCells(cells)
                .WithSymmetryBracket(bracketLe, gridGo.GetComponent<RectTransform>(), cells.Count);
        }

        /// <summary>
        /// The model of the part, short enough for a cell: the first word of its title holding a letter and a digit (LT-2,
        /// TR-2L), in any language; else the first word.
        /// </summary>
        private static string ShortTitle(Part part)
        {
            string title = part.partInfo != null ? part.partInfo.title : part.name;
            string[] words = title.Split(' ');
            foreach (string word in words)
            {
                bool letter = false, digit = false;
                foreach (char c in word)
                {
                    letter |= char.IsLetter(c);
                    digit |= char.IsDigit(c);
                }
                if (letter && digit)
                {
                    return word;
                }
            }
            return words.Length > 0 ? words[0] : title;
        }

        /// <summary>The symmetry groups of the piece's suspensions, and whether they move together.</summary>
        private static string Symmetry(Piece piece)
        {
            if (piece == null)
            {
                return "";
            }
            List<string> groups = new List<string>();
            HashSet<Part> seen = new HashSet<Part>();
            foreach (ModuleSuspensionTuning t in piece.Suspensions)
            {
                if (seen.Contains(t.part))
                {
                    continue;
                }
                int count = 1;
                seen.Add(t.part);
                foreach (Part p in t.part.symmetryCounterparts)
                {
                    if (piece.Parts.Contains(p) && seen.Add(p))
                    {
                        count++;
                    }
                }
                if (count > 1)
                {
                    groups.Add("\u00D7" + count);
                }
            }
            if (groups.Count == 0)
            {
                return "";
            }
            string text = ModLocalization.GetString("suspensions_symmetry", string.Join(", ", groups));
            if (HighLogic.LoadedSceneIsFlight)
            {
                text += " \u00B7 " + ModLocalization.GetString("suspensions_symmetryFlight");
            }
            return text;
        }

        /// <summary>One side of the symmetry bracket: a thin line that takes the room the text leaves.</summary>
        private static void BracketLine(Transform parent)
        {
            var go = new GameObject("Line", typeof(RectTransform));
            go.transform.SetParent(parent, false);
            var image = go.AddComponent<Image>();
            image.sprite = SpritesGlobal.FillSprite;
            image.color = SuspensionsPalette.BracketColor;
            image.raycastTarget = false;
            var le = go.AddComponent<LayoutElement>();
            le.minHeight = le.preferredHeight = 1f;
            le.minWidth = 6f;
            le.flexibleWidth = 1f;
        }

        private static Transform Row(Transform parent, string name)
        {
            var go = new GameObject(name, typeof(RectTransform));
            go.transform.SetParent(parent, false);
            var layout = go.AddComponent<HorizontalLayoutGroup>();
            layout.spacing = 6f;
            layout.childAlignment = TextAnchor.MiddleLeft;
            layout.childControlWidth = true;
            layout.childControlHeight = true;
            layout.childForceExpandWidth = false;
            layout.childForceExpandHeight = false;
            return go.transform;
        }

        /// <summary>A label; of a fixed width when <paramref name="width"/> is positive.</summary>
        private static TextMeshProUGUI Label(Transform parent, string text, int size, Color color, float width)
        {
            var go = new GameObject("Label", typeof(RectTransform));
            go.transform.SetParent(parent, false);
            TextMeshProUGUI label = UGUILabels.AddLabel(go);
            label.text = text;
            label.fontSize = size;
            label.color = color;
            label.alignment = TextAlignmentOptions.MidlineLeft;
            label.enableWordWrapping = false;
            label.raycastTarget = false;
            if (width > 0f)
            {
                var le = go.AddComponent<LayoutElement>();
                le.minWidth = le.preferredWidth = width;
            }
            return label;
        }

        /// <summary>A button that sets the piece for a mass, which the controller writes on it.</summary>
        private static ButtonController MassButton(Transform parent, string name, string tipKey)
        {
            ButtonController button = TextButton(parent, name, SuspensionsPalette.ButtonHeight, 11);
            Tooltips.Attach(button.gameObject, ModLocalization.GetString(tipKey));
            return button;
        }

        private static ButtonController TextButton(Transform parent, string name, float height, int fontSize)
        {
            ButtonController button = new ButtonBuilder()
                .WithObjectName(name)
                .WithLabel(name)
                .WithSize(height)
                .WithFontSize(fontSize)
                .WithAutoWidth(SuspensionsPalette.ButtonPaddingH)
                .WithBackgroundColor(SuspensionsPalette.ButtonColor)
                .WithHoverColor(SuspensionsPalette.ButtonHoverColor)
                .WithTextColor(SuspensionsPalette.ButtonTextColor)
                .Build();
            button.transform.SetParent(parent, false);
            return button;
        }
    }
}
