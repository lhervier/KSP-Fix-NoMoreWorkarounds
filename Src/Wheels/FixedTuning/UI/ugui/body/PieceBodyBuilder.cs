using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.UI;
using com.github.lhervier.ksp.shared;
using com.github.lhervier.ksp.shared.ugui;
using com.github.lhervier.ksp.shared.ugui.button;
using com.github.lhervier.ksp.shared.ugui.segmented;
using com.github.lhervier.ksp.shared.ugui.slider;
using com.github.lhervier.ksp.shared.ugui.sprites;
using com.github.lhervier.ksp.shared.ugui.textfield;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.pieces;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.styles;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.ugui.body
{
    /// <summary>
    /// The body of a piece with suspensions: automatic or manual, and a cell per suspension. In manual, between them, the
    /// spring's frame (its slider, the masses it can be set for, Level in flight, on which body), the damping ratio, how
    /// many suspensions are ticked with All and None; and under them, how they stand in symmetry.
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

            // Automatic or manual.
            Transform modeRow = Row(go.transform, "Mode");
            SegmentedController mode = new SegmentedBuilder()
                .WithObjectName("Mode")
                .WithParent(modeRow)
                .WithOption(PieceBodyController.Auto, ModLocalization.GetString("suspensions_auto"),
                    ModLocalization.GetString("suspensions_autoTip"))
                .WithOption(PieceBodyController.Manual, ModLocalization.GetString("suspensions_manual"),
                    ModLocalization.GetString("suspensions_manualTip"))
                .Build();
            TextMeshProUGUI carries = Label(modeRow, ModLocalization.GetString("suspensions_withWhatItCarries"),
                SuspensionsPalette.SmallFontSize, SuspensionsPalette.SmallColor, -1f);

            // In automatic, what it is set for: the mass counted and the body.
            Transform autoRow = Row(go.transform, "AutoSetFor");
            TextMeshProUGUI autoSetFor = Label(autoRow, "", SuspensionsPalette.SmallFontSize,
                SuspensionsPalette.SmallColor, -1f);

            // Spring, in a frame: slider and value; the masses it can be set for; Level, in flight; the body.
            Transform spring = Frame(go.transform, "Spring");
            Transform springRow = Row(spring, "Slider");
            Label(springRow, ModLocalization.GetString("suspensions_spring"), SuspensionsPalette.LabelFontSize,
                SuspensionsPalette.LabelColor, -1f);
            SliderController slider = new SliderBuilder()
                .WithParent(springRow)
                .WithMin(0f)
                .WithMax(1f)
                .WithValue(0f)
                .WithHandleHeight(SuspensionsPalette.SpringHandleHeight)
                .Build();
            var sliderLe = slider.GetComponent<LayoutElement>() ?? slider.gameObject.AddComponent<LayoutElement>();
            sliderLe.flexibleWidth = 1f;
            TextMeshProUGUI springValue = Label(springRow, "", 12, SuspensionsPalette.ValueColor,
                SuspensionsPalette.SpringValueWidth);
            springValue.alignment = TextAlignmentOptions.MidlineRight;
            Image springWarning = Warning(springRow, ModLocalization.GetString("suspensions_mixedTip"));
            Transform setRow = Row(spring, "SetFor");
            ButtonController dry = MassButton(setRow, "Dry", "suspensions_dryTip");
            ButtonController mean = MassButton(setRow, "Mean", "suspensions_meanTip");
            ButtonController current = MassButton(setRow, "Current", "suspensions_currentTip");
            ButtonController full = MassButton(setRow, "Full", "suspensions_fullTip");
            ButtonController level = null;
            if (HighLogic.LoadedSceneIsFlight)
            {
                // A row of its own: the four masses fill theirs.
                Transform levelRow = Row(spring, "LevelRow");
                level = TextButton(levelRow, "Level", SuspensionsPalette.ButtonHeight, 11);
                level.SetLabel(ModLocalization.GetString("suspensions_level"));
                Tooltips.Attach(level.gameObject, ModLocalization.GetString("suspensions_levelTip"));
            }
            Transform bodyRow = Row(spring, "Body");
            Label(bodyRow, ModLocalization.GetString("suspensions_gravityOf"), SuspensionsPalette.LabelFontSize,
                SuspensionsPalette.LabelColor, -1f);
            ButtonController previous = TextButton(bodyRow, "PreviousBody", SuspensionsPalette.BodyButtonHeight, 12);
            previous.SetLabel("\u2039");
            TextMeshProUGUI body = Label(bodyRow, "", 12, SuspensionsPalette.ValueColor, 60f);
            body.alignment = TextAlignmentOptions.Center;
            ButtonController next = TextButton(bodyRow, "NextBody", SuspensionsPalette.BodyButtonHeight, 12);
            next.SetLabel("\u203A");
            ButtonController here = null;
            if (HighLogic.LoadedSceneIsFlight)
            {
                here = TextButton(bodyRow, "Here", SuspensionsPalette.SmallButtonHeight, 9);
                here.SetLabel(ModLocalization.GetString("suspensions_here"));
            }

            // Damping ratio.
            Transform dampingRow = Row(go.transform, "Damping");
            Label(dampingRow, ModLocalization.GetString("suspensions_damping"), SuspensionsPalette.LabelFontSize,
                SuspensionsPalette.LabelColor, -1f);
            TextFieldController damping = new TextFieldBuilder()
                .WithParent(dampingRow)
                .WithHeight(SuspensionsPalette.FieldHeight)
                .WithFontSize(12)
                .Build();
            var dampingLe = damping.GetComponent<LayoutElement>() ?? damping.gameObject.AddComponent<LayoutElement>();
            dampingLe.minWidth = dampingLe.preferredWidth = SuspensionsPalette.FieldWidth;
            dampingLe.flexibleWidth = 0f;
            Tooltips.Attach(damping.gameObject, ModLocalization.GetString("suspensions_dampingTip"));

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
            bool symmetric = !string.IsNullOrEmpty(symmetryText);
            bracketRowGo.SetActive(symmetric);

            // What only shows in manual.
            List<GameObject> manual = new List<GameObject> { spring.gameObject, dampingRow.gameObject, tickRow.gameObject };
            if (symmetric)
            {
                manual.Add(bracketRowGo);
            }

            return go
                .AddComponent<PieceBodyController>()
                .WithViewModel(_viewModel)
                .WithPieceId(_piece != null ? _piece.Id : 0)
                .WithModeChoice(mode)
                .WithManualRows(manual)
                .WithBodyChoice(previous, body, next, here)
                .WithDampingField(damping)
                .WithMeanButton(mean)
                .WithFullButton(full)
                .WithCurrentButton(current)
                .WithDryButton(dry)
                .WithLevelButton(level)
                .WithCarriesLabel(carries)
                .WithAutoSetFor(autoRow.gameObject, autoSetFor)
                .WithSlider(slider)
                .WithSpringLabel(springValue)
                .WithSpringWarning(springWarning)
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

        /// <summary>A bordered frame, its rows one under the other.</summary>
        private static Transform Frame(Transform parent, string name)
        {
            var go = new GameObject(name, typeof(RectTransform));
            go.transform.SetParent(parent, false);
            var image = go.AddComponent<Image>();
            image.sprite = SpritesGlobal.Border(SuspensionsPalette.FrameBgColor, SuspensionsPalette.FrameBorderColor, 1);
            image.type = Image.Type.Sliced;
            image.raycastTarget = false;
            var layout = go.AddComponent<VerticalLayoutGroup>();
            layout.padding = new RectOffset(8, 8, 6, 6);
            layout.spacing = 6f;
            layout.childAlignment = TextAnchor.UpperLeft;
            layout.childControlWidth = true;
            layout.childControlHeight = true;
            layout.childForceExpandWidth = true;
            layout.childForceExpandHeight = false;
            return go.transform;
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

        /// <summary>A warning triangle and its tooltip; hidden, it keeps its place, and the slider its width.</summary>
        private static Image Warning(Transform parent, string tip)
        {
            var go = new GameObject("Warning", typeof(RectTransform));
            go.transform.SetParent(parent, false);
            Image image = go.AddComponent<Image>();
            image.sprite = WarningSprite.Get();
            image.color = SuspensionsPalette.WarningColor;
            image.raycastTarget = true;
            var le = go.AddComponent<LayoutElement>();
            le.minWidth = le.preferredWidth = SuspensionsPalette.SpringWarningSize;
            le.minHeight = le.preferredHeight = SuspensionsPalette.SpringWarningSize;
            Tooltips.Attach(go, tip);
            return image;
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
