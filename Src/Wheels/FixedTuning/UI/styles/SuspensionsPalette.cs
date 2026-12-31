using UnityEngine;
using com.github.lhervier.ksp.shared.ugui.styles;
using static com.github.lhervier.ksp.shared.ugui.styles.Utils;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.styles
{
    /// <summary>
    /// The colors and metrics of the suspension window, after VesselBookmark's: a #141414 window, #1a1a1a section headers,
    /// the accent green, text from 9 to 13 px.
    /// </summary>
    internal static class SuspensionsPalette
    {
        public const float WindowWidth = 460f;
        public const float WindowHeight = 560f;

        // Title bar
        public const int CountFontSize = 10;
        public const float CountPaddingH = 6f;
        public static readonly Color CountTextColor = Rgb(119, 119, 119);       // #777
        public static readonly Color CountBgColor = Rgba(255, 255, 255, 0.03f);
        public static readonly Color CountBorderColor = Rgb(68, 68, 68);        // #444

        // Help line under the title bar
        public const int HelpFontSize = 11;
        public static readonly Color HelpBgColor = Rgb(18, 18, 18);             // #121212
        public static readonly Color HelpTextColor = Rgb(119, 119, 119);        // #777

        // Piece header
        public const float HeaderPaddingH = 8f;
        public const float HeaderPaddingV = 4f;
        public const int NameFontSize = 13;
        public const int SourceFontSize = 10;
        public const int TickFontSize = 11;
        public const int MassFontSize = 11;
        public static readonly Color HeaderBgColor = Rgb(26, 26, 26);           // #1a1a1a
        public static readonly Color HeaderBorderColor = Rgb(34, 34, 34);       // #222
        public static readonly Color NameColor = Rgb(221, 221, 221);            // #ddd
        public static readonly Color NameGreyColor = Rgb(136, 136, 136);        // #888
        public static readonly Color SourceColor = Rgb(102, 102, 102);          // #666
        public static readonly Color MassColor = Rgb(136, 136, 136);            // #888
        public static readonly Color ByHandTextColor = Rgb(169, 138, 74);       // warm
        public static readonly Color ByHandBorderColor = Rgb(110, 90, 48);

        // Separator chip, as VesselBookmark's filter chips
        public const int ChipKeyFontSize = 9;
        public const int ChipValueFontSize = 10;
        public static readonly Color ChipKeyColor = Rgb(109, 143, 69);          // #6d8f45
        public static readonly Color ChipValueColor = Rgb(166, 214, 94);        // #a6d65e

        // Piece body
        public const float BodyPaddingLeft = 28f;
        public const float BodyPaddingRight = 10f;
        public const float BodyPaddingV = 8f;
        public const float BodySpacing = 8f;
        public const int LabelFontSize = 11;
        public const int SmallFontSize = 10;
        public static readonly Color LabelColor = Rgb(153, 153, 153);           // #999
        public static readonly Color SmallColor = Rgb(119, 119, 119);           // #777
        public static readonly Color ValueColor = Rgb(232, 232, 232);           // #e8e8e8

        // The spring's frame, in manual
        public const float BodyButtonHeight = 20f;
        // Shorter than the marks of the springs, which show above and below it.
        public const float SpringHandleHeight = 16f;
        public const float SpringValueWidth = 104f;
        public const float SpringWarningSize = 14f;
        public static readonly Color FrameBgColor = Rgb(24, 24, 24);            // #181818
        public static readonly Color FrameBorderColor = Rgb(51, 51, 51);        // #333

        // Buttons: Dry, Mean, Current, Full, Level, All, None
        public const float ButtonHeight = 22f;
        public const float SmallButtonHeight = 16f;
        public const float ButtonPaddingH = 9f;
        public static readonly Color ButtonColor = Rgb(42, 42, 42);             // #2a2a2a
        public static readonly Color ButtonHoverColor = Rgb(56, 56, 56);        // #383838
        public static readonly Color ButtonTextColor = Rgb(187, 187, 187);      // #bbb
        public static readonly Color LitColor = Rgb(36, 48, 24);                // accent at 10 % on #141414
        public static readonly Color LitHoverColor = Rgb(48, 64, 30);
        public static readonly Color LitTextColor = DefaultPalette.AccentColor;

        // Leg cells
        public const float CellWidth = 44f;
        // Padding 4 + 4, tick 12, state 12, bar 44, percent 14, spring 12, name 13, gear 18, seven gaps of 3.
        public const float CellHeight = 151f;
        // Without the tick and its gap, in automatic.
        public const float CellHeightAuto = 136f;
        public const float CellSpacing = 4f;
        public const float GaugeLength = 44f;
        public const float GaugeThickness = 14f;
        public const float Target = 0.33f;
        public const int StateFontSize = 9;
        public const int PercentFontSize = 11;
        public const int LegSpringFontSize = 9;
        public const int LegNameFontSize = 10;
        public const float GearWidth = 22f;
        public const float GearHeight = 18f;
        public static readonly Color FineColor = DefaultPalette.AccentColor;
        public static readonly Color WarningColor = DefaultPalette.WarmColor;
        public static readonly Color EndStopColor = DefaultPalette.DangerColor;
        public static readonly Color FoldedColor = Rgb(90, 90, 90);             // #5a5a5a
        public static readonly Color StateGreyColor = Rgb(119, 119, 119);       // #777
        public static readonly Color PercentColor = Rgb(221, 221, 221);         // #ddd
        public static readonly Color PercentGreyColor = Rgb(153, 153, 153);     // #999
        public static readonly Color CellTickedColor = Rgba(141, 190, 69, 0.06f);
        public const float UntickedAlpha = 0.45f;

        // Footer
        public const float FooterHeight = 36f;
        public const float FieldWidth = 44f;
        public const float FieldHeight = 20f;
        public static readonly Color FooterBgColor = Rgb(24, 24, 24);           // #181818

        // The parts highlighted on the vessel while a piece's name, or a suspension's bar, is hovered
        public static readonly Color HighlightColor = DefaultPalette.AccentColor;

        // Symmetry bracket under the cells
        public static readonly Color BracketColor = Rgb(85, 85, 85);            // #555
    }
}
