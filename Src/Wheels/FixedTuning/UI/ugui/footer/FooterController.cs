using System.Globalization;
using TMPro;
using UnityEngine;
using com.github.lhervier.ksp.shared;
using com.github.lhervier.ksp.shared.ugui.button;
using com.github.lhervier.ksp.shared.ugui.textfield;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.ugui.footer
{
    /// <summary>Shows the chosen body, the compression and the damping ratio, and sends the player's changes.</summary>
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

        private ButtonController _previous;
        private ButtonController _next;
        private ButtonController _here;
        public FooterController WithBodyButtons(ButtonController previous, ButtonController next, ButtonController here)
        {
            this._previous = previous;
            this._next = next;
            this._here = here;
            return this;
        }

        private TextMeshProUGUI _body;
        public FooterController WithBodyLabel(TextMeshProUGUI label)
        {
            this._body = label;
            return this;
        }

        private TextFieldController _target;
        public FooterController WithTargetField(TextFieldController field)
        {
            this._target = field;
            return this;
        }

        private TextFieldController _damping;
        public FooterController WithDampingField(TextFieldController field)
        {
            this._damping = field;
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
            _previous.OnClick.Add(OnPrevious);
            _next.OnClick.Add(OnNext);
            if (_here != null)
            {
                _here.OnClick.Add(OnHere);
            }
            _target.OnEndEdit.Add(OnTargetEdited);
            _damping.OnEndEdit.Add(OnDampingEdited);
            if (_viewModel != null)
            {
                _viewModel.OnTreeChanged.Add(Refresh);
                _viewModel.OnValuesChanged.Add(Refresh);
            }
            Refresh();
        }

        public void OnDestroy()
        {
            _previous.OnClick.Remove(OnPrevious);
            _next.OnClick.Remove(OnNext);
            if (_here != null)
            {
                _here.OnClick.Remove(OnHere);
            }
            _target.OnEndEdit.Remove(OnTargetEdited);
            _damping.OnEndEdit.Remove(OnDampingEdited);
            if (_viewModel != null)
            {
                _viewModel.OnTreeChanged.Remove(Refresh);
                _viewModel.OnValuesChanged.Remove(Refresh);
            }
        }

        // ============================================
        // Methods bound to events
        // ============================================

        private void OnPrevious() => _viewModel.StepBody(-1);
        private void OnNext() => _viewModel.StepBody(1);
        private void OnHere() => _viewModel.BodyHere();

        private void OnTargetEdited(string text)
        {
            float value;
            if (Parse(text, out value))
            {
                _viewModel.SetCompression(value / 100f);
            }
            Refresh();
        }

        private void OnDampingEdited(string text)
        {
            float value;
            if (Parse(text, out value))
            {
                _viewModel.SetDamping(value);
            }
            Refresh();
        }

        // ============================================
        // Internal helpers
        // ============================================

        private void Refresh()
        {
            TuningChoices.Defaults();
            _body.text = TuningChoices.Body != null ? TuningChoices.Body.displayName.LocalizeRemoveGender() : "";
            if (_here != null)
            {
                _here.SetInteractable(!_viewModel.IsBodyHere());
            }
            // A field being typed in keeps what the player types.
            if (!_target.IsFocused())
            {
                _target.SetText((100f * TuningChoices.Compression).ToString("0", CultureInfo.InvariantCulture));
            }
            if (!_damping.IsFocused())
            {
                _damping.SetText(TuningChoices.Damping.ToString("0.00", CultureInfo.InvariantCulture));
            }
            _status.text = _viewModel.Status ?? "";
            _status.gameObject.SetActive(!string.IsNullOrEmpty(_status.text));
        }

        /// <summary>Reads a number typed with a dot or a comma.</summary>
        private static bool Parse(string text, out float value)
        {
            return float.TryParse((text ?? "").Trim().Replace(',', '.'), NumberStyles.Float, CultureInfo.InvariantCulture,
                out value);
        }
    }
}
