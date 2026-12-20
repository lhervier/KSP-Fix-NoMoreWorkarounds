using TMPro;
using UnityEngine;
using UnityEngine.UI;
using com.github.lhervier.ksp.shared.ugui;
using com.github.lhervier.ksp.shared.ugui.badge;
using com.github.lhervier.ksp.shared.ugui.styles;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.styles;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.ugui.titleBar
{
    /// <summary>
    /// The right of the shared title bar: the vessel's name, then the count of its suspensions in a badge.
    /// </summary>
    internal class TitleBarBuilder : IUGUIBuilder<TitleBarController>
    {
        private SuspensionsViewModel _viewModel;
        public TitleBarBuilder WithViewModel(SuspensionsViewModel viewModel)
        {
            this._viewModel = viewModel;
            return this;
        }

        public TitleBarController Build()
        {
            var go = new GameObject("Suspensions.TitleBar", typeof(RectTransform));
            var layout = go.AddComponent<HorizontalLayoutGroup>();
            layout.spacing = DefaultPalette.Spacing;
            layout.childAlignment = TextAnchor.MiddleLeft;
            layout.childControlWidth = true;
            layout.childControlHeight = true;
            layout.childForceExpandWidth = false;
            layout.childForceExpandHeight = false;

            var nameGo = new GameObject("VesselName", typeof(RectTransform));
            nameGo.transform.SetParent(go.transform, false);
            TextMeshProUGUI vesselName = UGUILabels.AddLabel(nameGo);
            vesselName.fontSize = SuspensionsPalette.HelpFontSize;
            vesselName.color = SuspensionsPalette.CountTextColor;
            vesselName.alignment = TextAlignmentOptions.MidlineLeft;
            vesselName.enableWordWrapping = false;
            vesselName.overflowMode = TextOverflowModes.Ellipsis;
            var nameLe = nameGo.AddComponent<LayoutElement>();
            nameLe.preferredWidth = 170f;

            BadgeController count = new BadgeBuilder()
                .WithObjectName("Count")
                .WithParent(go.transform)
                .WithText("")
                .WithFontSize(SuspensionsPalette.CountFontSize)
                .WithColors(SuspensionsPalette.CountTextColor, SuspensionsPalette.CountBgColor,
                    SuspensionsPalette.CountBorderColor)
                .WithPadding(SuspensionsPalette.CountPaddingH, 0)
                .WithContentSizeFitter()
                .Build();

            return go
                .AddComponent<TitleBarController>()
                .WithViewModel(_viewModel)
                .WithVesselNameLabel(vesselName)
                .WithCountBadge(count);
        }
    }
}
