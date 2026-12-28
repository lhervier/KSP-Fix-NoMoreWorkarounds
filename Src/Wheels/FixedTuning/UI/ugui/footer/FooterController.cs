using System.Globalization;
using TMPro;
using UnityEngine;
using com.github.lhervier.ksp.shared.ugui.textfield;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.ugui.footer
{
    /// <summary>Shows the compression aimed at and the levelling's answer, and sends the player's changes.</summary>
    internal class FooterController : MonoBehaviour
    {
        // ============================================
        // Life cycle
        // ============================================

        private SuspensionsViewModel _viewModel;
        public FooterController WithViewModel(SuspensionsViewModel viewModel)
        {
            this._viewModel = viewModel;
            return this;
        }

        private TextFieldController _target;
        public FooterController WithTargetField(TextFieldController field)
        {
            this._target = field;
            return this;
        }

        private TextMeshProUGUI _status;
        public FooterController WithStatusLabel(TextMeshProUGUI label)
        {
            this._status = label;
            return this;
        }

        public void Start()
        {
            _target.OnEndEdit.Add(OnTargetEdited);
            if (_viewModel != null)
            {
                _viewModel.OnTreeChanged.Add(Refresh);
                _viewModel.OnValuesChanged.Add(Refresh);
            }
            Refresh();
        }

        public void OnDestroy()
        {
            _target.OnEndEdit.Remove(OnTargetEdited);
            if (_viewModel != null)
            {
                _viewModel.OnTreeChanged.Remove(Refresh);
                _viewModel.OnValuesChanged.Remove(Refresh);
            }
        }

        // ============================================
        // Methods bound to events
        // ============================================

        private void OnTargetEdited(string text)
        {
            float value;
            if (Numbers.Parse(text, out value))
            {
                _viewModel.SetCompression(value / 100f);
            }
            Refresh();
        }

        // ============================================
        // Internal helpers
        // ============================================

        private void Refresh()
        {
            TuningChoices.Defaults();
            // A field being typed in keeps what the player types.
            if (!_target.IsFocused())
            {
                _target.SetText((100f * TuningChoices.Compression).ToString("0", CultureInfo.InvariantCulture));
            }
            _status.text = _viewModel.Status ?? "";
            _status.gameObject.SetActive(!string.IsNullOrEmpty(_status.text));
        }
    }
}
