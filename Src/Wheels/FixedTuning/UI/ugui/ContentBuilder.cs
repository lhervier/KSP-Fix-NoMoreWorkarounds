using TMPro;
using UnityEngine;
using UnityEngine.UI;
using com.github.lhervier.ksp.shared;
using com.github.lhervier.ksp.shared.ugui;
using com.github.lhervier.ksp.shared.ugui.scrollableview;
using com.github.lhervier.ksp.shared.ugui.sprites;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.styles;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.ugui.body;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.ugui.footer;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.ugui
{
    /// <summary>
    /// Everything under the title bar: a line of help, the tree of the pieces in a scrollable body that takes the
    /// remaining height, and the footer.
    /// </summary>
    internal class ContentBuilder : IUGUIBuilder<ContentController>
    {
        private SuspensionsViewModel _viewModel;
        public ContentBuilder WithViewModel(SuspensionsViewModel viewModel)
        {
            this._viewModel = viewModel;
            return this;
        }

        public ContentController Build()
        {
            var go = new GameObject("Suspensions.Content", typeof(RectTransform));
            var layout = go.AddComponent<VerticalLayoutGroup>();
            layout.padding = new RectOffset(0, 0, 0, 0);
            layout.spacing = 0f;
            layout.childAlignment = TextAnchor.UpperLeft;
            layout.childControlWidth = true;
            layout.childControlHeight = true;
            layout.childForceExpandWidth = true;
            layout.childForceExpandHeight = false;

            BuildHelp(go.transform);

            ScrollableViewController body = new ScrollableViewBuilder<TreeController>()
                .WithObjectName("Suspensions.Body")
                .WithContentBuilder(new TreeBuilder().WithViewModel(_viewModel))
                .Build();
            body.transform.SetParent(go.transform, false);
            var bodyLe = body.gameObject.AddComponent<LayoutElement>();
            bodyLe.flexibleHeight = 1f;
            bodyLe.minHeight = 0f;

            FooterController footer = new FooterBuilder()
                .WithViewModel(_viewModel)
                .Build();
            footer.transform.SetParent(go.transform, false);

            return go.AddComponent<ContentController>();
        }

        /// <summary>One line saying what the bars show, in this scene.</summary>
        private static void BuildHelp(Transform parent)
        {
            var go = new GameObject("Help", typeof(RectTransform));
            go.transform.SetParent(parent, false);
            var bg = go.AddComponent<Image>();
            bg.sprite = SpritesGlobal.FillSprite;
            bg.color = SuspensionsPalette.HelpBgColor;
            var layout = go.AddComponent<HorizontalLayoutGroup>();
            layout.padding = new RectOffset(10, 10, 5, 5);
            layout.childControlWidth = true;
            layout.childControlHeight = true;
            layout.childForceExpandWidth = true;
            layout.childForceExpandHeight = false;

            var labelGo = new GameObject("Label", typeof(RectTransform));
            labelGo.transform.SetParent(go.transform, false);
            TextMeshProUGUI label = UGUILabels.AddLabel(labelGo);
            label.fontSize = SuspensionsPalette.HelpFontSize;
            label.color = SuspensionsPalette.HelpTextColor;
            label.enableWordWrapping = true;
            label.text = ModLocalization.GetString(HighLogic.LoadedSceneIsEditor
                ? "suspensions_helpEditor" : "suspensions_helpFlight",
                FlightGlobals.GetHomeBody().displayName.LocalizeRemoveGender());
        }
    }
}
