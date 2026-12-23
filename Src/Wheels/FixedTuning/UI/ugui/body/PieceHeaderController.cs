using System.Collections.Generic;
using System.Globalization;
using TMPro;
using UnityEngine;
using UnityEngine.UI;
using com.github.lhervier.ksp.shared;
using com.github.lhervier.ksp.shared.ugui;
using com.github.lhervier.ksp.shared.ugui.badge;
using com.github.lhervier.ksp.shared.ugui.button;
using com.github.lhervier.ksp.shared.ugui.segmented;
using com.github.lhervier.ksp.shared.ugui.sprites;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.pieces;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.styles;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.ugui.body
{
    /// <summary>Shows a piece's header as the view model reads it, and sends its ticks to it.</summary>
    internal class PieceHeaderController : MonoBehaviour
    {
        /// <summary>True while the header writes the ticks itself: their events are then not the player's.</summary>
        private bool _refreshing;

        // ============================================
        // Life cycle
        // ============================================

        private SuspensionsViewModel _viewModel;
        public PieceHeaderController WithViewModel(SuspensionsViewModel viewModel)
        {
            this._viewModel = viewModel;
            return this;
        }

        private uint _pieceId;
        public PieceHeaderController WithPieceId(uint pieceId)
        {
            this._pieceId = pieceId;
            return this;
        }

        private Image _icon;
        private Image _iconFrame;
        public PieceHeaderController WithIcon(Image icon)
        {
            this._icon = icon;
            this._iconFrame = icon.transform.parent.GetComponent<Image>();
            return this;
        }

        private TextMeshProUGUI _name;
        public PieceHeaderController WithNameLabel(TextMeshProUGUI label)
        {
            this._name = label;
            return this;
        }

        private ButtonController _namePaw;
        public PieceHeaderController WithNamePawButton(ButtonController button)
        {
            this._namePaw = button;
            return this;
        }

        private BadgeController _separator;
        public PieceHeaderController WithSeparatorBadge(BadgeController badge)
        {
            this._separator = badge;
            return this;
        }

        private PointerHandler _namedHover;
        public PieceHeaderController WithNamedHover(PointerHandler hover)
        {
            this._namedHover = hover;
            return this;
        }

        /// <summary>The part highlighted while the separator badge is hovered; null otherwise.</summary>
        private Part _highlighted;

        private BadgeController _byHand;
        public PieceHeaderController WithByHandBadge(BadgeController badge)
        {
            this._byHand = badge;
            return this;
        }

        private TextMeshProUGUI _source;
        public PieceHeaderController WithSourceLabel(TextMeshProUGUI label)
        {
            this._source = label;
            return this;
        }

        private GameObject _linkLine;
        public PieceHeaderController WithLinkLine(GameObject line)
        {
            this._linkLine = line;
            return this;
        }

        private SegmentedController _link;
        public PieceHeaderController WithLinkChoice(SegmentedController link)
        {
            this._link = link;
            return this;
        }

        private TextMeshProUGUI _mass;
        public PieceHeaderController WithMassLabel(TextMeshProUGUI label)
        {
            this._mass = label;
            return this;
        }

        public void Start()
        {
            if (_namePaw != null)
            {
                _namePaw.OnClick.Add(OnNamePawClicked);
            }
            if (_separator != null)
            {
                _separator.OnEnter.Add(OnSeparatorEnter);
                _separator.OnExit.Add(Unhighlight);
                _separator.OnClick.Add(OnSeparatorClicked);
            }
            if (_namedHover != null)
            {
                _namedHover.OnEnter = OnNamedEnter;
                _namedHover.OnExit = Unhighlight;
            }
            if (_link != null)
            {
                _link.OnSelected.Add(OnLinkSelected);
            }
        }

        public void OnDestroy()
        {
            if (_namePaw != null)
            {
                _namePaw.OnClick.Remove(OnNamePawClicked);
            }
            if (_separator != null)
            {
                _separator.OnEnter.Remove(OnSeparatorEnter);
                _separator.OnExit.Remove(Unhighlight);
                _separator.OnClick.Remove(OnSeparatorClicked);
            }
            if (_namedHover != null)
            {
                _namedHover.OnEnter = null;
                _namedHover.OnExit = null;
            }
            Unhighlight();
            if (_link != null)
            {
                _link.OnSelected.Remove(OnLinkSelected);
            }
        }

        // ============================================
        // Methods bound to events
        // ============================================

        /// <summary>A closed window, or a tree built again, leaves no part highlighted.</summary>
        public void OnDisable()
        {
            Unhighlight();
        }

        /// <summary>
        /// Highlights the separator on the vessel, in the window's green, as the game highlights the parts picked for an
        /// action group (EditorActionPartSelector): always on, until the mouse leaves.
        /// </summary>
        private void OnSeparatorEnter()
        {
            Piece piece = _viewModel != null ? _viewModel.Find(_pieceId) : null;
            Highlight(piece != null ? piece.Separator : null);
        }

        /// <summary>Highlights the part that names the piece, while its name or its gear is hovered.</summary>
        private void OnNamedEnter()
        {
            Piece piece = _viewModel != null ? _viewModel.Find(_pieceId) : null;
            Highlight(piece != null ? piece.NamePart : null);
        }

        /// <summary>Opens the window of the separator.</summary>
        private void OnSeparatorClicked()
        {
            Piece piece = _viewModel != null ? _viewModel.Find(_pieceId) : null;
            if (piece != null && piece.Separator != null && UIPartActionController.Instance != null)
            {
                UIPartActionController.Instance.SpawnPartActionWindow(piece.Separator);
            }
        }

        private void Highlight(Part part)
        {
            if (part == null || part == _highlighted)
            {
                return;
            }
            Unhighlight();
            _highlighted = part;
            part.SetHighlightType(Part.HighlightType.AlwaysOn);
            part.SetHighlightColor(SuspensionsPalette.HighlightColor);
            part.SetHighlight(true, false);
        }

        /// <summary>Gives the highlighted part back to the game's own highlighting.</summary>
        private void Unhighlight()
        {
            if (_highlighted != null)
            {
                _highlighted.SetHighlightDefault();
                _highlighted = null;
            }
        }

        /// <summary>Opens the window of the part the piece is named after.</summary>
        private void OnNamePawClicked()
        {
            Piece piece = _viewModel != null ? _viewModel.Find(_pieceId) : null;
            if (piece != null && piece.NamePart != null && UIPartActionController.Instance != null)
            {
                UIPartActionController.Instance.SpawnPartActionWindow(piece.NamePart);
            }
        }

        private void OnLinkSelected(string key)
        {
            Link link;
            if (!_refreshing && _viewModel != null && System.Enum.TryParse(key, out link))
            {
                _viewModel.SetLink(_pieceId, link);
            }
        }

        // ============================================
        // Public API
        // ============================================

        public void Refresh()
        {
            Piece piece = _viewModel != null ? _viewModel.Find(_pieceId) : null;
            if (piece == null)
            {
                return;
            }
            _refreshing = true;
            try
            {
                bool grey = piece.NameSource == NameSource.Separator ||
                    (piece.NameSource == NameSource.Vessel && piece.Type == null);
                _name.text = piece.NameSource == NameSource.Separator
                    ? ModLocalization.GetString("suspensions_under", piece.Name) : piece.Name;
                _name.color = grey ? SuspensionsPalette.NameGreyColor : SuspensionsPalette.NameColor;
                // Named after its separator: the badge already opens that part.
                _namePaw.gameObject.SetActive(piece.NamePart != null && piece.NamePart != piece.Separator);

                // Without a type, the frame stays for the alignment but shows nothing: an empty square would read as a tick.
                _iconFrame.enabled = piece.Type.HasValue;
                _icon.enabled = piece.Type.HasValue && VesselTypeIcons.Available;
                if (_icon.enabled)
                {
                    _icon.sprite = VesselTypeIcons.Get(piece.Type.Value);
                }

                bool hasSeparator = piece.Separator != null;
                _separator.SetVisible(hasSeparator);
                if (hasSeparator)
                {
                    string key = ModLocalization.GetString("suspensions_sep" + piece.SeparatorKind);
                    string color = ColorUtility.ToHtmlStringRGB(SuspensionsPalette.ChipKeyColor);
                    _separator.SetText($"<size={SuspensionsPalette.ChipKeyFontSize}><color=#{color}>{key}</color></size> " +
                        piece.Separator.partInfo.title + " " + SpritesIcons.SpriteOrGlyph("paw", "\u2699", "*"));
                }
                _byHand.SetVisible(PieceChoices.ByHand(piece));

                string source = ModLocalization.GetString("suspensions_src" + piece.NameSource);
                if (piece.OtherCommands > 0)
                {
                    source += " " + ModLocalization.GetString("suspensions_moreCommands", piece.OtherCommands);
                }
                _source.text = source;

                List<Link> choices = PieceChoices.LinkChoices(piece);
                _linkLine.SetActive(choices.Count > 0);
                foreach (Link l in new[] { Link.OnParent, Link.Apart, Link.CarriesParent })
                {
                    _link.SetOptionVisible(l.ToString(), choices.Contains(l));
                }
                _link.SetSelected(PieceChoices.LinkOf(piece).ToString());

                _mass.text = piece.CurrentMass.ToString("0.0", CultureInfo.InvariantCulture) + " t";
            }
            finally
            {
                _refreshing = false;
            }
        }
    }
}
