using System.Collections.Generic;
using System.Text;
using UnityEngine;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.pieces;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui
{
    /// <summary>
    /// The state the suspension window shows, and the actions it offers: the pieces of the vessel being built or of the
    /// active vessel, read again twice a second while the window is open, and what the player ticked and picked. The
    /// controllers listen to its events and call its methods; the logic of the settings stays in
    /// <see cref="PieceChoices"/>.
    /// </summary>
    internal class SuspensionsViewModel : MonoBehaviour
    {
        /// <summary>The view model of the scene, for the MCP tools; null outside the editor and flight.</summary>
        public static SuspensionsViewModel Instance { get; private set; }

        private const float RefreshPeriod = 0.5f;

        /// <summary>The pieces of the vessel, the root first, each before its children.</summary>
        public List<Piece> Pieces { get; private set; } = new List<Piece>();

        /// <summary>The vessel's name.</summary>
        public string VesselName { get; private set; } = "";

        /// <summary>What the last levelling answered, or the levelling's own status while it runs; empty otherwise.
        /// </summary>
        public string Status { get; private set; } = "";

        /// <summary>The pieces changed: other parts, other separators. The tree is built again.</summary>
        public readonly EventVoid OnTreeChanged = new EventVoid("SuspensionsViewModel.OnTreeChanged");

        /// <summary>Something shown changed within the same tree: masses, settings, bars, ticks.</summary>
        public readonly EventVoid OnValuesChanged = new EventVoid("SuspensionsViewModel.OnValuesChanged");

        /// <summary>Whether the window is open: the pieces are read again only then.</summary>
        public bool WindowOpen;

        private string treeSignature = "";
        private float nextRefresh;

        // =========================================================
        // Life cycle
        // =========================================================

        private void Awake()
        {
            Instance = this;
        }

        private void Start()
        {
            GameEvents.onEditorShipModified.Add(OnShipModified);
            GameEvents.onVesselWasModified.Add(OnVesselModified);
            GameEvents.onVesselChange.Add(OnVesselModified);
            Refresh();
        }

        private void OnDestroy()
        {
            GameEvents.onEditorShipModified.Remove(OnShipModified);
            GameEvents.onVesselWasModified.Remove(OnVesselModified);
            GameEvents.onVesselChange.Remove(OnVesselModified);
            if (Instance == this)
            {
                Instance = null;
            }
        }

        private void Update()
        {
            if (WindowOpen && Time.unscaledTime >= nextRefresh)
            {
                Refresh();
            }
        }

        private void OnShipModified(ShipConstruct ship)
        {
            Refresh();
        }

        private void OnVesselModified(Vessel vessel)
        {
            Refresh();
        }

        // =========================================================
        // Reading the vessel
        // =========================================================

        /// <summary>Reads the pieces again, and tells whether the tree or only its values changed.</summary>
        public void Refresh()
        {
            nextRefresh = Time.unscaledTime + RefreshPeriod;
            TuningChoices.Defaults();
            VesselName = CurrentVesselName();
            Pieces = VesselPieces.Build(TuningChoices.Parts(), VesselName);
            if (Leveller.Current != null)
            {
                Status = Leveller.Current.Shown ?? "";
            }
            string signature = Signature(Pieces);
            if (signature != treeSignature)
            {
                treeSignature = signature;
                OnTreeChanged.Fire();
            }
            else
            {
                OnValuesChanged.Fire();
            }
        }

        /// <summary>The piece with id <paramref name="id"/>, as read last; null when it is gone.</summary>
        public Piece Find(uint id)
        {
            return Pieces.Find(p => p.Id == id);
        }

        public int SuspensionCount()
        {
            int count = 0;
            foreach (Piece p in Pieces)
            {
                count += p.Suspensions.Count;
            }
            return count;
        }

        private static string CurrentVesselName()
        {
            if (HighLogic.LoadedSceneIsEditor && EditorLogic.fetch != null && EditorLogic.fetch.ship != null)
            {
                return VesselPieces.DisplayName(EditorLogic.fetch.ship.shipName);
            }
            Vessel vessel = FlightGlobals.ActiveVessel;
            return vessel != null ? VesselPieces.DisplayName(vessel.vesselName) : "";
        }

        /// <summary>What tells one tree from another: the pieces, their places, and their suspensions.</summary>
        private static string Signature(List<Piece> pieces)
        {
            StringBuilder sb = new StringBuilder();
            foreach (Piece p in pieces)
            {
                sb.Append(p.Id).Append(':').Append(p.Depth).Append(':');
                foreach (ModuleSuspensionTuning t in p.Suspensions)
                {
                    sb.Append(t.part.persistentId).Append(',');
                }
                sb.Append(';');
            }
            return sb.ToString();
        }

        // =========================================================
        // Actions
        // =========================================================

        /// <summary>Hands the piece's suspensions to the fix, or to the player.</summary>
        public void SetAuto(uint pieceId, bool auto)
        {
            Piece piece = Find(pieceId);
            if (piece != null)
            {
                PieceChoices.SetAuto(piece, auto);
            }
            Refresh();
        }

        public void SetFor(uint pieceId, MassKind kind)
        {
            Piece piece = Find(pieceId);
            if (piece != null)
            {
                PieceChoices.SetFor(piece, kind);
            }
            Refresh();
        }

        public void SetSpring(uint pieceId, float spring)
        {
            Piece piece = Find(pieceId);
            if (piece != null)
            {
                PieceChoices.SetSpring(piece, spring);
            }
            Refresh();
        }

        public void Level(uint pieceId)
        {
            Piece piece = Find(pieceId);
            if (piece != null)
            {
                string refused = PieceChoices.Level(piece);
                Status = refused == null ? "" : Leveller.LastRefusalShown;
            }
            Refresh();
        }

        public void SetLink(uint pieceId, Link link)
        {
            Piece piece = Find(pieceId);
            if (piece != null)
            {
                PieceChoices.SetLink(piece, link);
            }
            Refresh();
        }

        public void SetTicked(ModuleSuspensionTuning tuning, bool value)
        {
            PieceChoices.SetTicked(tuning, value);
            Refresh();
        }

        public void SetAllTicked(uint pieceId, bool value)
        {
            Piece piece = Find(pieceId);
            if (piece != null)
            {
                PieceChoices.SetAllTicked(piece, value);
            }
            Refresh();
        }

        public bool IsCollapsed(uint pieceId)
        {
            return PieceChoices.Collapsed.Contains(pieceId);
        }

        public void SetCollapsed(uint pieceId, bool collapsed)
        {
            if (collapsed)
            {
                PieceChoices.Collapsed.Add(pieceId);
            }
            else
            {
                PieceChoices.Collapsed.Remove(pieceId);
            }
            OnTreeChanged.Fire();
        }

        /// <summary>Moves the body the piece is set for to the next (or previous) one a vessel can stand on.</summary>
        public void StepBody(uint pieceId, int step)
        {
            Piece piece = Find(pieceId);
            List<CelestialBody> bodies = TuningChoices.Bodies();
            if (piece != null && bodies.Count > 0)
            {
                int i = bodies.IndexOf(PieceChoices.BodyOf(piece));
                i = ((i < 0 ? 0 : i + step) % bodies.Count + bodies.Count) % bodies.Count;
                PieceChoices.SetBody(piece, bodies[i]);
            }
            Refresh();
        }

        /// <summary>Picks, for the piece, the body the active vessel is at.</summary>
        public void BodyHere(uint pieceId)
        {
            Piece piece = Find(pieceId);
            Vessel vessel = FlightGlobals.ActiveVessel;
            if (piece != null && vessel != null && vessel.mainBody.hasSolidSurface)
            {
                PieceChoices.SetBody(piece, vessel.mainBody);
            }
            Refresh();
        }

        /// <summary>Sets the compression aimed at, as a fraction of the travel, kept within 5 to 95 %.</summary>
        public void SetCompression(float compression)
        {
            TuningChoices.Compression = Mathf.Clamp(compression, 0.05f, 0.95f);
            Refresh();
        }

        /// <summary>Sets the damping ratio of the piece's ticked suspensions.</summary>
        public void SetDamping(uint pieceId, float damping)
        {
            Piece piece = Find(pieceId);
            if (piece != null)
            {
                PieceChoices.SetDamping(piece, damping);
            }
            Refresh();
        }
    }
}
