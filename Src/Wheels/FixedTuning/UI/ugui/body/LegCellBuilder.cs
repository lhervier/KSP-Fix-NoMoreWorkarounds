using TMPro;
using UnityEngine;
using UnityEngine.UI;
using com.github.lhervier.ksp.shared;
using com.github.lhervier.ksp.shared.ugui;
using com.github.lhervier.ksp.shared.ugui.button;
using com.github.lhervier.ksp.shared.ugui.checkbox;
using com.github.lhervier.ksp.shared.ugui.gauge;
using com.github.lhervier.ksp.shared.ugui.sprites;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.styles;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.ugui.body
{
    /// <summary>
    /// The cell of one suspension: its tick, its state (end-stop, folded), its bar with the target line, its compression,
    /// its spring, its name, and a gear that opens the part's window to set it by hand.
    /// The part is highlighted on the vessel while the mouse is over the cell.
    /// </summary>
    internal class LegCellBuilder : IUGUIBuilder<LegCellController>
    {
        private SuspensionsViewModel _viewModel;
        public LegCellBuilder WithViewModel(SuspensionsViewModel viewModel)
        {
            this._viewModel = viewModel;
            return this;
        }

        private ModuleSuspensionTuning _tuning;
        public LegCellBuilder WithTuning(ModuleSuspensionTuning tuning)
        {
            this._tuning = tuning;
            return this;
        }

        private string _label = "";
        public LegCellBuilder WithLabel(string label)
        {
            this._label = label ?? "";
            return this;
        }

        public LegCellController Build()
        {
            var go = new GameObject("LegCell", typeof(RectTransform));
            var bg = go.AddComponent<Image>();
            bg.sprite = SpritesGlobal.Border(Color.white, Color.white, 1);
            bg.type = Image.Type.Sliced;
            bg.color = Color.clear;
            // Clear or not, it catches the mouse: the whole cell is hovered, gaps between its lines included.
            bg.raycastTarget = true;
            PointerHandler hover = go.AddComponent<PointerHandler>();
            var layout = go.AddComponent<VerticalLayoutGroup>();
            layout.padding = new RectOffset(0, 0, 4, 4);
            layout.spacing = 3f;
            layout.childAlignment = TextAnchor.UpperCenter;
            layout.childControlWidth = true;
            layout.childControlHeight = true;
            layout.childForceExpandWidth = false;
            layout.childForceExpandHeight = false;

            CheckboxController tick = new CheckboxBuilder().Build();
            tick.transform.SetParent(go.transform, false);
            Tooltips.Attach(tick.gameObject, ModLocalization.GetString("suspensions_tickTip"));

            // What fades when the suspension is unticked: everything but the tick, the spring and the gear.
            var faded = new GameObject("Shown", typeof(RectTransform));
            faded.transform.SetParent(go.transform, false);
            var fadedLayout = faded.AddComponent<VerticalLayoutGroup>();
            fadedLayout.spacing = 3f;
            fadedLayout.childAlignment = TextAnchor.UpperCenter;
            fadedLayout.childControlWidth = true;
            fadedLayout.childControlHeight = true;
            fadedLayout.childForceExpandWidth = false;
            fadedLayout.childForceExpandHeight = false;
            CanvasGroup fade = faded.AddComponent<CanvasGroup>();

            TextMeshProUGUI state = Label(faded.transform, "State", SuspensionsPalette.StateFontSize,
                SuspensionsPalette.EndStopColor, 12f);
            GaugeController gauge = new GaugeBuilder()
                .WithParent(faded.transform)
                .WithSize(SuspensionsPalette.GaugeLength, SuspensionsPalette.GaugeThickness)
                // The whole bar is the leg stretched out, the fill what is left of it: the target, from the bottom.
                .WithMarker(1f - SuspensionsPalette.Target)
                .Build();
            TextMeshProUGUI percent = Label(faded.transform, "Percent", SuspensionsPalette.PercentFontSize,
                SuspensionsPalette.PercentColor, 14f);
            TextMeshProUGUI spring = Label(faded.transform, "Spring", SuspensionsPalette.LegSpringFontSize,
                SuspensionsPalette.PercentGreyColor, 12f);
            // Unticked, the spring stays readable: it is what the suspension keeps.
            spring.gameObject.AddComponent<CanvasGroup>().ignoreParentGroups = true;
            TextMeshProUGUI name = Label(faded.transform, "Name", SuspensionsPalette.LegNameFontSize,
                SuspensionsPalette.MassColor, 13f);
            name.text = _label;

            ButtonController gear = new ButtonBuilder()
                .WithObjectName("Gear")
                .WithLabel(SpritesIcons.SpriteOrGlyph("paw", "\u2699", "*"))
                .WithSize(SuspensionsPalette.GearHeight)
                .WithFontSize(11)
                .WithBackgroundColor(SuspensionsPalette.ButtonColor)
                .WithHoverColor(SuspensionsPalette.ButtonHoverColor)
                .WithTextColor(SuspensionsPalette.LabelColor)
                .Build();
            gear.transform.SetParent(go.transform, false);
            var gearLe = gear.GetComponent<LayoutElement>();
            gearLe.minWidth = gearLe.preferredWidth = SuspensionsPalette.GearWidth;
            Tooltips.Attach(gear.gameObject, ModLocalization.GetString("suspensions_pawTip"));

            return go
                .AddComponent<LegCellController>()
                .WithViewModel(_viewModel)
                .WithTuning(_tuning)
                .WithBackground(bg)
                .WithHover(hover)
                .WithTick(tick)
                .WithFade(fade)
                .WithStateLabel(state)
                .WithGauge(gauge)
                .WithPercentLabel(percent)
                .WithSpringLabel(spring)
                .WithGearButton(gear);
        }

        private static TextMeshProUGUI Label(Transform parent, string name, int size, Color color, float height)
        {
            var go = new GameObject(name, typeof(RectTransform));
            go.transform.SetParent(parent, false);
            TextMeshProUGUI label = UGUILabels.AddLabel(go);
            label.fontSize = size;
            label.color = color;
            label.alignment = TextAlignmentOptions.Center;
            label.enableWordWrapping = false;
            label.overflowMode = TextOverflowModes.Overflow;
            label.raycastTarget = false;
            var le = go.AddComponent<LayoutElement>();
            le.minHeight = le.preferredHeight = height;
            le.preferredWidth = SuspensionsPalette.CellWidth;
            return label;
        }
    }
}
