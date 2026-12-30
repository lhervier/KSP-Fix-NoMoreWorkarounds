using TMPro;
using UnityEngine;
using UnityEngine.UI;
using com.github.lhervier.ksp.shared;
using com.github.lhervier.ksp.shared.ugui;
using com.github.lhervier.ksp.shared.ugui.sprites;
using com.github.lhervier.ksp.shared.ugui.textfield;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.styles;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.ugui.footer
{
    /// <summary>
    /// The footer: the compression aimed at, and under it what the last levelling answered.
    /// </summary>
    internal class FooterBuilder : IUGUIBuilder<FooterController>
    {
        private SuspensionsViewModel _viewModel;
        public FooterBuilder WithViewModel(SuspensionsViewModel viewModel)
        {
            this._viewModel = viewModel;
            return this;
        }

        public FooterController Build()
        {
            var go = new GameObject("Suspensions.Footer", typeof(RectTransform));
            var bg = go.AddComponent<Image>();
            bg.sprite = SpritesGlobal.FillSprite;
            bg.color = SuspensionsPalette.FooterBgColor;
            var layout = go.AddComponent<VerticalLayoutGroup>();
            layout.padding = new RectOffset(10, 10, 8, 8);
            layout.spacing = 4f;
            layout.childAlignment = TextAnchor.UpperLeft;
            layout.childControlWidth = true;
            layout.childControlHeight = true;
            layout.childForceExpandWidth = true;
            layout.childForceExpandHeight = false;

            var rowGo = new GameObject("Row", typeof(RectTransform));
            rowGo.transform.SetParent(go.transform, false);
            var row = rowGo.AddComponent<HorizontalLayoutGroup>();
            row.spacing = 6f;
            row.childAlignment = TextAnchor.MiddleLeft;
            row.childControlWidth = true;
            row.childControlHeight = true;
            row.childForceExpandWidth = false;
            row.childForceExpandHeight = false;
            Transform r = rowGo.transform;

            Label(r, ModLocalization.GetString("suspensions_target"), SuspensionsPalette.LabelColor, 11, -1f);
            TextFieldController target = Field(r);
            Label(r, "%", SuspensionsPalette.LabelColor, 11, -1f);

            TextMeshProUGUI status = Label(go.transform, "", SuspensionsPalette.SmallColor, 10, -1f);
            status.enableWordWrapping = true;

            return go
                .AddComponent<FooterController>()
                .WithViewModel(_viewModel)
                .WithTargetField(target)
                .WithStatusLabel(status);
        }

        private static TextMeshProUGUI Label(Transform parent, string text, Color color, int size, float width)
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

        private static TextFieldController Field(Transform parent)
        {
            TextFieldController field = new TextFieldBuilder()
                .WithParent(parent)
                .WithHeight(SuspensionsPalette.FieldHeight)
                .WithFontSize(12)
                .Build();
            var le = field.GetComponent<LayoutElement>() ?? field.gameObject.AddComponent<LayoutElement>();
            le.minWidth = le.preferredWidth = SuspensionsPalette.FieldWidth;
            le.flexibleWidth = 0f;
            return field;
        }
    }
}
