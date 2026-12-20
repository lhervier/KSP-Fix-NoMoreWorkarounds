using System.Collections.Generic;
using UnityEngine;
using com.github.lhervier.ksp.shared.ugui.collapsible;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.pieces;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.ugui.body
{
    /// <summary>
    /// Lays the pieces out as a tree, a shared collapsible section each, and builds it again when the pieces change. A
    /// collapsed piece hides its body and its children. The rows do not listen to the view model themselves (a collapsed
    /// body is inactive and would never start): this refreshes them.
    /// </summary>
    internal class TreeController : MonoBehaviour
    {
        private readonly List<PieceHeaderController> _headers = new List<PieceHeaderController>();
        private readonly List<PieceBodyController> _bodies = new List<PieceBodyController>();

        // ========================================
        // Life cycle
        // ========================================

        private SuspensionsViewModel _viewModel;
        public TreeController WithViewModel(SuspensionsViewModel viewModel)
        {
            this._viewModel = viewModel;
            return this;
        }

        public void Start()
        {
            if (_viewModel != null)
            {
                _viewModel.OnTreeChanged.Add(Rebuild);
                _viewModel.OnValuesChanged.Add(RefreshAll);
            }
            Rebuild();
        }

        public void OnDestroy()
        {
            if (_viewModel != null)
            {
                _viewModel.OnTreeChanged.Remove(Rebuild);
                _viewModel.OnValuesChanged.Remove(RefreshAll);
            }
        }

        // ========================================
        // Methods bound to events
        // ========================================

        private void Rebuild()
        {
            _headers.Clear();
            _bodies.Clear();
            for (int i = transform.childCount - 1; i >= 0; i--)
            {
                GameObject child = transform.GetChild(i).gameObject;
                // Out of the layout at once: Destroy only happens at the end of the frame.
                child.SetActive(false);
                Destroy(child);
            }
            if (_viewModel == null)
            {
                return;
            }
            foreach (Piece piece in _viewModel.Pieces)
            {
                if (!piece.Shown || HiddenByCollapse(piece))
                {
                    continue;
                }
                uint id = piece.Id;
                bool collapsed = _viewModel.IsCollapsed(id);
                var builder = new CollapsibleBuilder<PieceHeaderController, PieceBodyController>()
                    .WithParent(transform)
                    .WithObjectName("Piece." + id)
                    .WithDepth(piece.Depth)
                    .WithHeaderBuilder(new PieceHeaderBuilder().WithViewModel(_viewModel).WithPieceId(id))
                    .WithExpandedState(!collapsed)
                    .WithChevronVisible(piece.Children.Exists(c => c.Shown) || piece.HasSuspensions);
                if (piece.HasSuspensions)
                {
                    builder.WithBodyBuilder(new PieceBodyBuilder().WithViewModel(_viewModel).WithPiece(piece));
                }
                CollapsibleController row = builder.Build();
                row.OnExpandedChanged.Add(expanded => _viewModel.SetCollapsed(id, !expanded));
                _headers.Add((PieceHeaderController)row.GetHeaderController());
                if (row.GetBodyController() != null)
                {
                    _bodies.Add((PieceBodyController)row.GetBodyController());
                }
            }
            RefreshAll();
        }

        private void RefreshAll()
        {
            if (_viewModel == null)
            {
                return;
            }
            foreach (PieceHeaderController header in _headers)
            {
                if (header != null)
                {
                    header.Refresh();
                }
            }
            foreach (PieceBodyController body in _bodies)
            {
                if (body != null && body.gameObject.activeSelf)
                {
                    body.Refresh();
                }
            }
        }

        // ========================================
        // Internal helpers
        // ========================================

        private bool HiddenByCollapse(Piece piece)
        {
            for (Piece p = piece.Parent; p != null; p = p.Parent)
            {
                if (_viewModel.IsCollapsed(p.Id))
                {
                    return true;
                }
            }
            return false;
        }
    }
}
