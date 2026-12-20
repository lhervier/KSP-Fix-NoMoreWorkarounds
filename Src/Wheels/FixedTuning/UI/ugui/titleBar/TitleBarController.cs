using TMPro;
using UnityEngine;
using com.github.lhervier.ksp.shared;
using com.github.lhervier.ksp.shared.ugui.badge;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.ugui.titleBar
{
    /// <summary>Keeps the vessel's name and the count of its suspensions up to date.</summary>
    internal class TitleBarController : MonoBehaviour
    {
        private SuspensionsViewModel _viewModel;
        public TitleBarController WithViewModel(SuspensionsViewModel viewModel)
        {
            this._viewModel = viewModel;
            return this;
        }

        private TextMeshProUGUI _vesselName;
        public TitleBarController WithVesselNameLabel(TextMeshProUGUI label)
        {
            this._vesselName = label;
            return this;
        }

        private BadgeController _count;
        public TitleBarController WithCountBadge(BadgeController badge)
        {
            this._count = badge;
            return this;
        }

        public void Start()
        {
            if (_viewModel != null)
            {
                _viewModel.OnTreeChanged.Add(Refresh);
                _viewModel.OnValuesChanged.Add(Refresh);
            }
            Refresh();
        }

        public void OnDestroy()
        {
            if (_viewModel != null)
            {
                _viewModel.OnTreeChanged.Remove(Refresh);
                _viewModel.OnValuesChanged.Remove(Refresh);
            }
        }

        private void Refresh()
        {
            if (_viewModel == null)
            {
                return;
            }
            if (_vesselName != null)
            {
                _vesselName.text = "\u00B7 " + _viewModel.VesselName;
            }
            if (_count != null)
            {
                _count.SetText(ModLocalization.GetString("suspensions_count", _viewModel.SuspensionCount()));
            }
        }
    }
}
