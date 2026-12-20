using TMPro;
using UnityEngine;
using UnityEngine.UI;
using com.github.lhervier.ksp.shared;
using com.github.lhervier.ksp.shared.ugui;
using com.github.lhervier.ksp.shared.ugui.badge;
using com.github.lhervier.ksp.shared.ugui.button;
using com.github.lhervier.ksp.shared.ugui.segmented;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.pieces;
using com.github.lhervier.ksp.shared.ugui.sprites;
using com.github.lhervier.ksp.shared.ugui.styles;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.styles;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.ugui.body
{
    /// <summary>
    /// The header of a piece, on two lines: its type icon, its name, what splits it from its parent and a mark when a
    /// suspension was set by hand; then where its name comes from and its mass; then who stands on whom between it and
    /// its parent.
    /// </summary>
    internal class PieceHeaderBuilder : IUGUIBuilder<PieceHeaderController>
    {
        private SuspensionsViewModel _viewModel;
        public PieceHeaderBuilder WithViewModel(SuspensionsViewModel viewModel)
        {
            this._viewModel = viewModel;
            return this;
        }

        private uint _pieceId;
        public PieceHeaderBuilder WithPieceId(uint pieceId)
        {
            this._pieceId = pieceId;
            return this;
        }

        public PieceHeaderController Build()
        {
            var go = new GameObject("PieceHeader", typeof(RectTransform));
            var bg = go.AddComponent<Image>();
            bg.sprite = SpritesGlobal.HorizontalBorders(SuspensionsPalette.HeaderBgColor,
                SuspensionsPalette.HeaderBorderColor, 1);
            bg.type = Image.Type.Sliced;
            var layout = go.AddComponent<VerticalLayoutGroup>();
            int padH = Mathf.RoundToInt(SuspensionsPalette.HeaderPaddingH);
            int padV = Mathf.RoundToInt(SuspensionsPalette.HeaderPaddingV);
            layout.padding = new RectOffset(0, padH + 2, padV, padV);
            layout.spacing = 1f;
            layout.childAlignment = TextAnchor.UpperLeft;
            layout.childControlWidth = true;
            layout.childControlHeight = true;
            layout.childForceExpandWidth = true;
            layout.childForceExpandHeight = false;

            // First line: icon, name, separator, by hand.
            Transform line1 = Line(go.transform, "Line1", 0);
            Image icon = BuildIcon(line1);
            // The name and its gear, one block: hovering it highlights the part that names the piece, the gear opens it.
            var namedGo = new GameObject("Named", typeof(RectTransform));
            namedGo.transform.SetParent(line1, false);
            var namedBg = namedGo.AddComponent<Image>();
            namedBg.sprite = SpritesGlobal.FillSprite;
            namedBg.color = Color.clear;
            namedBg.raycastTarget = true;
            var namedLayout = namedGo.AddComponent<HorizontalLayoutGroup>();
            namedLayout.spacing = 4f;
            namedLayout.childAlignment = TextAnchor.MiddleLeft;
            namedLayout.childControlWidth = true;
            namedLayout.childControlHeight = true;
            namedLayout.childForceExpandWidth = false;
            namedLayout.childForceExpandHeight = false;
            var namedLe = namedGo.AddComponent<LayoutElement>();
            namedLe.minWidth = 60f;
            namedLe.flexibleWidth = 1f;
            PointerHandler namedHover = namedGo.AddComponent<PointerHandler>();
            TextMeshProUGUI name = Label(namedGo.transform, "Name", SuspensionsPalette.NameFontSize, SuspensionsPalette.NameColor);
            name.fontStyle = FontStyles.Bold;
            Shrinkable(name);
            ButtonController namePaw = new ButtonBuilder()
                .WithObjectName("NamePaw")
                .WithLabel(SpritesIcons.SpriteOrGlyph("paw", "\u2699", "*"))
                .WithSize(SuspensionsPalette.GearHeight)
                .WithFontSize(11)
                .WithBackgroundColor(SuspensionsPalette.ButtonColor)
                .WithHoverColor(SuspensionsPalette.ButtonHoverColor)
                .WithTextColor(SuspensionsPalette.LabelColor)
                .Build();
            namePaw.transform.SetParent(namedGo.transform, false);
            var namePawLe = namePaw.GetComponent<LayoutElement>();
            namePawLe.minWidth = namePawLe.preferredWidth = SuspensionsPalette.GearWidth;
            Tooltips.Attach(namePaw.gameObject, ModLocalization.GetString("suspensions_namePawTip"));

            // Room between the name and the separator: they are two parts, each with its own button.
            var gapGo = new GameObject("Gap", typeof(RectTransform));
            gapGo.transform.SetParent(line1, false);
            var gapLe = gapGo.AddComponent<LayoutElement>();
            gapLe.minWidth = gapLe.preferredWidth = 4f;

            // The separator's badge is a button: hovering it highlights the separator, a click opens its window.
            BadgeController separator = new BadgeBuilder()
                .WithObjectName("Separator")
                .WithParent(line1)
                .WithText("")
                .WithFontSize(SuspensionsPalette.ChipValueFontSize)
                .WithColors(SuspensionsPalette.ChipValueColor, DefaultPalette.AccentBgColor, DefaultPalette.AccentBorderColor)
                .WithClickable(SuspensionsPalette.ChipHoverTextColor, SuspensionsPalette.ChipHoverBgColor,
                    DefaultPalette.AccentColor)
                .WithPadding(5f, 1)
                .WithContentSizeFitter()
                .WithTooltip(ModLocalization.GetString("suspensions_separatorTip"))
                .Build();
            BadgeController byHand = new BadgeBuilder()
                .WithObjectName("ByHand")
                .WithParent(line1)
                .WithText(ModLocalization.GetString("suspensions_byHand"))
                .WithFontSize(SuspensionsPalette.ChipKeyFontSize)
                .WithColors(SuspensionsPalette.ByHandTextColor, Color.clear, SuspensionsPalette.ByHandBorderColor)
                .WithPadding(4f, 1)
                .WithContentSizeFitter()
                .WithTooltip(ModLocalization.GetString("suspensions_byHandTip"))
                .Build();
            Spacer(line1);

            // Second line: source, ticks, mass.
            Transform line2 = Line(go.transform, "Line2", 20);
            TextMeshProUGUI source = Label(line2, "Source", SuspensionsPalette.SourceFontSize, SuspensionsPalette.SourceColor);
            Shrinkable(source);
            TextMeshProUGUI mass = Label(line2, "Mass", SuspensionsPalette.MassFontSize, SuspensionsPalette.MassColor);

            // Third line: who stands on whom, on its own line (three choices do not fit beside the source).
            Transform line3 = Line(go.transform, "Line3", 20);
            SegmentedController link = new SegmentedBuilder()
                .WithObjectName("Link")
                .WithParent(line3)
                .WithOption(Link.OnParent.ToString(), ModLocalization.GetString("suspensions_linkOnParent"),
                    ModLocalization.GetString("suspensions_linkOnParentTip"))
                .WithOption(Link.Apart.ToString(), ModLocalization.GetString("suspensions_linkApart"),
                    ModLocalization.GetString("suspensions_linkApartTip"))
                .WithOption(Link.CarriesParent.ToString(), ModLocalization.GetString("suspensions_linkCarriesParent"),
                    ModLocalization.GetString("suspensions_linkCarriesParentTip"))
                .WithTooltip(ModLocalization.GetString("suspensions_linkTip"))
                .Build();

            return go
                .AddComponent<PieceHeaderController>()
                .WithViewModel(_viewModel)
                .WithPieceId(_pieceId)
                .WithIcon(icon)
                .WithNameLabel(name)
                .WithNamePawButton(namePaw)
                .WithNamedHover(namedHover)
                .WithSeparatorBadge(separator)
                .WithByHandBadge(byHand)
                .WithSourceLabel(source)
                .WithLinkChoice(link)
                .WithLinkLine(line3.gameObject)
                .WithMassLabel(mass);
        }

        private static Transform Line(Transform parent, string name, int paddingLeft)
        {
            var go = new GameObject(name, typeof(RectTransform));
            go.transform.SetParent(parent, false);
            var layout = go.AddComponent<HorizontalLayoutGroup>();
            layout.padding = new RectOffset(paddingLeft, 0, 0, 0);
            layout.spacing = DefaultPalette.Spacing;
            layout.childAlignment = TextAnchor.MiddleLeft;
            layout.childControlWidth = true;
            layout.childControlHeight = true;
            layout.childForceExpandWidth = false;
            layout.childForceExpandHeight = false;
            var le = go.AddComponent<LayoutElement>();
            le.minHeight = 18f;
            return go.transform;
        }

        private static TextMeshProUGUI Label(Transform parent, string name, int size, Color color)
        {
            var go = new GameObject(name, typeof(RectTransform));
            go.transform.SetParent(parent, false);
            TextMeshProUGUI label = UGUILabels.AddLabel(go);
            label.fontSize = size;
            label.color = color;
            label.alignment = TextAlignmentOptions.MidlineLeft;
            label.enableWordWrapping = false;
            label.raycastTarget = false;
            return label;
        }

        /// <summary>
        /// Lets a label give way to its neighbours when the line is too narrow: the layout shrinks it down to a few
        /// characters, its end replaced by an ellipsis.
        /// </summary>
        private static void Shrinkable(TextMeshProUGUI label)
        {
            label.overflowMode = TextOverflowModes.Ellipsis;
            var le = label.gameObject.GetComponent<LayoutElement>() ?? label.gameObject.AddComponent<LayoutElement>();
            le.minWidth = 40f;
            le.flexibleWidth = 1f;
        }

        private static void Spacer(Transform parent)
        {
            var go = new GameObject("Spacer", typeof(RectTransform));
            go.transform.SetParent(parent, false);
            go.AddComponent<LayoutElement>().flexibleWidth = 1f;
        }

        /// <summary>The square of the type icon: framed, dashed-looking (grey border) when the piece has no type.</summary>
        private static Image BuildIcon(Transform parent)
        {
            var frame = new GameObject("TypeIcon", typeof(RectTransform));
            frame.transform.SetParent(parent, false);
            var le = frame.AddComponent<LayoutElement>();
            le.minWidth = le.preferredWidth = DefaultPalette.IconSize;
            le.minHeight = le.preferredHeight = DefaultPalette.IconSize;
            var bg = frame.AddComponent<Image>();
            bg.sprite = SpritesGlobal.Border(SuspensionsPalette.HeaderBgColor, SuspensionsPalette.CountBorderColor, 1);
            bg.type = Image.Type.Sliced;
            bg.raycastTarget = false;

            var iconGo = new GameObject("Icon", typeof(RectTransform));
            iconGo.transform.SetParent(frame.transform, false);
            var rect = iconGo.GetComponent<RectTransform>();
            rect.anchorMin = Vector2.zero;
            rect.anchorMax = Vector2.one;
            rect.offsetMin = new Vector2(3f, 3f);
            rect.offsetMax = new Vector2(-3f, -3f);
            var icon = iconGo.AddComponent<Image>();
            icon.preserveAspect = true;
            icon.raycastTarget = false;
            icon.color = DefaultPalette.LabelColor;
            return icon;
        }
    }
}
