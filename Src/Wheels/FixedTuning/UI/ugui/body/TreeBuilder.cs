using UnityEngine;
using UnityEngine.UI;
using com.github.lhervier.ksp.shared.ugui;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.ugui.body
{
    /// <summary>The scrolled content of the window: the pieces of the vessel, one under the other.</summary>
    internal class TreeBuilder : IUGUIBuilder<TreeController>
    {
        private SuspensionsViewModel _viewModel;
        public TreeBuilder WithViewModel(SuspensionsViewModel viewModel)
        {
            this._viewModel = viewModel;
            return this;
        }

        public TreeController Build()
        {
            var go = new GameObject("Suspensions.Tree", typeof(RectTransform));
            var layout = go.AddComponent<VerticalLayoutGroup>();
            layout.padding = new RectOffset(0, 0, 0, 0);
            layout.spacing = 0f;
            layout.childAlignment = TextAnchor.UpperLeft;
            layout.childControlWidth = true;
            layout.childControlHeight = true;
            layout.childForceExpandWidth = true;
            layout.childForceExpandHeight = false;

            return go
                .AddComponent<TreeController>()
                .WithViewModel(_viewModel);
        }
    }
}
