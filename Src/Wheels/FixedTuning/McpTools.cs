using System.Collections.Generic;
using UnityEngine;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.pieces;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.ui.ugui.body;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning
{
    /// <summary>
    /// What the suspension window offers, as tools of KSP-Util-MCPServer when it is installed: reading the settings,
    /// and its buttons Auto and Level on the ground with every suspension of the vessel being built or of the active
    /// vessel chosen, with the same choices and the same bounds as the window.
    /// </summary>
    internal static class McpTools
    {
        [McpTool("suspension_tuning_read",
            "Reads the suspensions as the Suspensions window of Suspension Bounce Fix lists them, for the vessel being " +
            "built or the active vessel: per suspension, part, id, spring kN/m, damping ratio, mass set for, what for; " +
            "the window's choices; the levelling.")]
        internal static object Read()
        {
            if (!FixedTuning.Enabled)
            {
                return Off();
            }
            TuningChoices.Defaults();
            List<object> suspensions = new List<object>();
            foreach (ModuleSuspensionTuning t in FixedTuning.TuningsOf(TuningChoices.Parts()))
            {
                suspensions.Add(new Dictionary<string, object>
                {
                    { "part", t.part.partInfo.title },
                    { "partId", (double)t.part.flightID },
                    { "set", t.IsTuned },
                    { "spring", (double)t.springRate },
                    { "dampingRatio", (double)t.dampingRatio },
                    { "tunedMass", (double)t.tunedMass },
                    { "tunedFor", t.tunedFor },
                    { "tunedHow", t.tunedHow }
                });
            }
            Leveller levelling = Leveller.Current;
            return new Dictionary<string, object>
            {
                { "active", FixedTuning.IsActive },
                { "body", TuningChoices.Body != null ? TuningChoices.Body.bodyName : "" },
                { "massTyped", TuningChoices.CustomMass ? (object)(double)TuningChoices.Mass : null },
                { "vesselMass", TuningChoices.VesselMass() },
                { "byCentre", TuningChoices.UseCentre },
                { "compressionPct", 100.0 * TuningChoices.Compression },
                { "dampingRatio", (double)TuningChoices.Damping },
                { "suspensions", suspensions },
                { "levelling", levelling == null ? "none" : (levelling.Running ? "running: " : "done: ") + levelling.Status },
                { "levellingReport", levelling == null ? new List<string>() : new List<string>(levelling.Report) }
            };
        }

        [McpTool("suspension_tuning_auto",
            "Sets every suspension as the Suspensions window's All then Auto do: body (name; empty: kept), mass typed in t " +
            "(0: the vessel's), byCentre (false: shared equally), compressionPct (0 to 100 excluded; 0: kept), " +
            "dampingRatio (0: kept). Returns what was done, then the read.")]
        internal static object Auto(string body = "", double mass = 0, bool byCentre = true, double compressionPct = 0,
            double dampingRatio = 0)
        {
            if (!FixedTuning.Enabled)
            {
                return Off();
            }
            string refused = Choose(body, mass, byCentre, compressionPct, dampingRatio);
            if (refused != null)
            {
                return Done(refused);
            }
            return Done(TuningChoices.Auto(FixedTuning.TuningsOf(TuningChoices.Parts()),
                TuningChoices.CustomMass ? TuningChoices.Mass : 0));
        }

        [McpTool("suspension_tuning_level",
            "Starts levelling every suspension of the active vessel on the ground, as the Suspensions window's All then " +
            "Level on the ground do: compressionPct (0 to 100 excluded; 0: kept), dampingRatio (0: kept). Returns whether it " +
            "started, then the read; read again until it is done.")]
        internal static object Level(double compressionPct = 0, double dampingRatio = 0)
        {
            if (!FixedTuning.Enabled)
            {
                return Off();
            }
            if (!HighLogic.LoadedSceneIsFlight || FlightGlobals.ActiveVessel == null)
            {
                return Done("Levelling needs a vessel in flight");
            }
            string refused = Choose("", TuningChoices.CustomMass ? TuningChoices.Mass : 0, TuningChoices.UseCentre,
                compressionPct, dampingRatio);
            if (refused != null)
            {
                return Done(refused);
            }
            return Done(Leveller.Begin(FlightGlobals.ActiveVessel, FixedTuning.TuningsOf(TuningChoices.Parts()),
                TuningChoices.Compression, TuningChoices.Damping) ?? "Levelling started");
        }

        /// <summary>
        /// Makes the window's choices those given, as the player would type them, and shows them in the window if it is
        /// open. Returns why they are refused, the choices left unchanged, or null.
        /// </summary>
        private static string Choose(string body, double mass, bool byCentre, double compressionPct, double dampingRatio)
        {
            TuningChoices.Defaults();
            CelestialBody found = null;
            if (!string.IsNullOrEmpty(body))
            {
                found = FlightGlobals.GetBodyByName(body);
                if (found == null || !found.hasSolidSurface)
                {
                    return $"No body with a surface named {body}";
                }
            }
            // The window's own bounds: it ignores a compression outside them, and a mass or a damping ratio not above 0.
            if (compressionPct < 0 || compressionPct >= 100)
            {
                return "compressionPct must be above 0 and below 100, as in the window";
            }
            if (mass < 0 || dampingRatio < 0)
            {
                return "mass and dampingRatio must be above 0, or 0 to keep them";
            }
            if (found != null)
            {
                TuningChoices.Body = found;
            }
            TuningChoices.CustomMass = mass > 0;
            if (mass > 0)
            {
                TuningChoices.Mass = (float)mass;
            }
            TuningChoices.UseCentre = byCentre;
            if (compressionPct > 0)
            {
                TuningChoices.Compression = (float)(compressionPct / 100.0);
            }
            if (dampingRatio > 0)
            {
                TuningChoices.Damping = (float)dampingRatio;
            }
            // Every suspension chosen, as the window's All button does.
            TuningChoices.LeftOut.Clear();
            if (SuspensionsViewModel.Instance != null)
            {
                SuspensionsViewModel.Instance.Refresh();
            }
            return null;
        }

        [McpTool("suspension_pieces_read",
            "Reads the Suspensions window as it shows the vessel being built or the active vessel: per piece (root first, " +
            "each before its children), id, depth, name and where it comes from, separator, dry, current and " +
            "full mass, the mass Dry, Mean, Current and Full set for, the link to its parent, automatic or not, its body " +
            "and damping ratio (null: they differ), whether the masses and Level are lit, by hand, " +
            "and per suspension its tick, spring, how it was set and its bar (state, percent).")]
        internal static object PiecesRead()
        {
            if (!FixedTuning.Enabled)
            {
                return Off();
            }
            TuningChoices.Defaults();
            List<object> pieces = new List<object>();
            foreach (Piece piece in VesselPieces.Build(TuningChoices.Parts(), VesselName()))
            {
                Dictionary<ModuleSuspensionTuning, float> predicted = PieceChoices.PredictedCompressions(piece,
                    PieceChoices.BarMass);
                Dictionary<ModuleSuspensionTuning, float> predictedEmpty = PieceChoices.PredictedCompressions(piece,
                    MassKind.Dry);
                List<object> legs = new List<object>();
                foreach (ModuleSuspensionTuning t in piece.Suspensions)
                {
                    float p, e;
                    Bar bar = PieceChoices.Bar(t, piece, predicted.TryGetValue(t, out p) ? p : -1f,
                        predictedEmpty.TryGetValue(t, out e) ? e : -1f);
                    legs.Add(new Dictionary<string, object>
                    {
                        { "part", t.part.partInfo.title },
                        { "partId", (double)t.part.persistentId },
                        { "ticked", PieceChoices.IsTicked(t) },
                        { "spring", (double)t.springRate },
                        { "tunedMass", (double)t.tunedMass },
                        { "tunedHow", t.tunedHow },
                        { "bar", bar.State.ToString() },
                        { "barPct", System.Math.Round(100.0 * bar.Fraction, 1) },
                        { "barLowPct", System.Math.Round(100.0 * bar.Low, 1) },
                        { "endStop", bar.OnEndStop }
                    });
                }
                float spring;
                SpringState springs = PieceChoices.Springs(piece, out spring);
                pieces.Add(new Dictionary<string, object>
                {
                    { "id", (double)piece.Id },
                    { "parent", piece.Parent != null ? (object)(double)piece.Parent.Id : null },
                    { "depth", (double)piece.Depth },
                    { "shown", piece.Shown },
                    { "name", piece.Name },
                    { "nameFrom", piece.NameSource.ToString() },
                    { "namePart", piece.NamePart != null ? piece.NamePart.partInfo.title : "" },
                    { "type", piece.Type.HasValue ? piece.Type.Value.ToString() : "" },
                    { "separator", piece.Separator != null ? piece.Separator.partInfo.title : "" },
                    { "separatorKind", piece.SeparatorKind.ToString() },
                    { "fullMass", System.Math.Round(piece.FullMass, 3) },
                    { "currentMass", System.Math.Round(piece.CurrentMass, 3) },
                    { "dryMass", System.Math.Round(piece.DryMass, 3) },
                    { "setForFull", System.Math.Round(PieceLoads.RefMass(piece, MassKind.Full), 3) },
                    { "setForMean", System.Math.Round(PieceLoads.RefMass(piece, MassKind.Mean), 3) },
                    { "setForCurrent", System.Math.Round(PieceLoads.RefMass(piece, MassKind.Current), 3) },
                    { "setForDry", System.Math.Round(PieceLoads.RefMass(piece, MassKind.Dry), 3) },
                    { "link", PieceChoices.LinkOf(piece).ToString() },
                    { "linkChoices", PieceChoices.LinkChoices(piece).ConvertAll(l => (object)l.ToString()) },
                    { "carried", PieceChoices.IsCarried(piece) },
                    { "carriesParent", PieceChoices.IsCarryingParent(piece) },
                    { "auto", piece.HasSuspensions && PieceChoices.IsAuto(piece) },
                    { "autoLine", AutoLine(piece) },
                    { "body", PieceChoices.BodyOf(piece).bodyName },
                    { "dampingRatio", PieceDamping(piece) },
                    { "meanLit", piece.HasSuspensions && PieceChoices.Holds(piece, MassKind.Mean) },
                    { "fullLit", piece.HasSuspensions && PieceChoices.Holds(piece, MassKind.Full) },
                    { "currentLit", piece.HasSuspensions && PieceChoices.Holds(piece, MassKind.Current) },
                    { "dryLit", piece.HasSuspensions && PieceChoices.Holds(piece, MassKind.Dry) },
                    { "levelLit", piece.HasSuspensions && PieceChoices.HoldsLevel(piece) },
                    { "cannotLevel", piece.HasSuspensions ? PieceChoices.CannotLevel(piece) : null },
                    { "byHand", PieceChoices.ByHand(piece) },
                    { "springs", springs.ToString() },
                    { "spring", (double)spring },
                    { "suspensions", legs }
                });
            }
            return new Dictionary<string, object>
            {
                { "active", FixedTuning.IsActive },
                { "compressionPct", 100.0 * TuningChoices.Compression },
                { "windowOpen", SuspensionsViewModel.Instance != null && SuspensionsViewModel.Instance.WindowOpen },
                { "pieces", pieces }
            };
        }

        [McpTool("suspension_piece_set",
            "Does what a click in the Suspensions window does, on the piece of id pieceId (from suspension_pieces_read): " +
            "action auto, manual, dry, mean, current, full, level, spring (value: kN/m), damping (value: the ratio), body " +
            "(body: its name), onParent / apart / carriesParent (the link to its " +
            "parent), tick (partId: the " +
            "suspension's part, value: 1 or 0), all / none (ticks). Returns what was done, then the read of the pieces.")]
        internal static object PieceSet(double pieceId, string action, double value = 0, double partId = 0, string body = "")
        {
            if (!FixedTuning.Enabled)
            {
                return Off();
            }
            TuningChoices.Defaults();
            Piece piece = VesselPieces.Build(TuningChoices.Parts(), VesselName()).Find(p => p.Id == (uint)pieceId);
            if (piece == null)
            {
                return new Dictionary<string, object> { { "result", $"No piece of id {pieceId}" } };
            }
            string result = "done";
            switch (action)
            {
                case "auto": PieceChoices.SetAuto(piece, true); break;
                case "manual": PieceChoices.SetAuto(piece, false); break;
                case "mean": PieceChoices.SetFor(piece, MassKind.Mean); break;
                case "damping": PieceChoices.SetDamping(piece, (float)value); break;
                case "body":
                    CelestialBody found = FlightGlobals.GetBodyByName(body);
                    if (found == null || !found.hasSolidSurface)
                    {
                        return new Dictionary<string, object> { { "result", $"No body with a surface named {body}" } };
                    }
                    PieceChoices.SetBody(piece, found);
                    break;
                case "full": PieceChoices.SetFor(piece, MassKind.Full); break;
                case "current": PieceChoices.SetFor(piece, MassKind.Current); break;
                case "dry": PieceChoices.SetFor(piece, MassKind.Dry); break;
                case "spring": PieceChoices.SetSpring(piece, (float)value); break;
                case "level": result = PieceChoices.CannotLevel(piece) ?? PieceChoices.Level(piece) ?? "started"; break;
                case "onParent": PieceChoices.SetLink(piece, Link.OnParent); break;
                case "apart": PieceChoices.SetLink(piece, Link.Apart); break;
                case "carriesParent": PieceChoices.SetLink(piece, Link.CarriesParent); break;
                case "all": PieceChoices.SetAllTicked(piece, true); break;
                case "none": PieceChoices.SetAllTicked(piece, false); break;
                case "tick":
                    ModuleSuspensionTuning t = piece.Suspensions.Find(s => s.part.persistentId == (uint)partId);
                    if (t == null)
                    {
                        return new Dictionary<string, object> { { "result", $"No suspension of part {partId} in the piece" } };
                    }
                    PieceChoices.SetTicked(t, value != 0);
                    break;
                default:
                    return new Dictionary<string, object> { { "result", $"Unknown action {action}" } };
            }
            if (SuspensionsViewModel.Instance != null)
            {
                SuspensionsViewModel.Instance.Refresh();
            }
            Dictionary<string, object> answer = new Dictionary<string, object> { { "result", result } };
            Dictionary<string, object> read = PiecesRead() as Dictionary<string, object>;
            if (read != null)
            {
                foreach (KeyValuePair<string, object> field in read)
                {
                    answer[field.Key] = field.Value;
                }
            }
            return answer;
        }

        /// <summary>
        /// What the line of automatic shows, in any language: the mass it counts, the mass now, the body (internal
        /// name); null when the piece is not in automatic.
        /// </summary>
        private static object AutoLine(Piece piece)
        {
            if (!piece.HasSuspensions || !PieceChoices.IsAuto(piece))
            {
                return null;
            }
            return new Dictionary<string, object>
            {
                { "mean", PieceBodyController.Mass(PieceLoads.RefMass(piece, MassKind.Mean)) },
                { "now", PieceBodyController.Mass(PieceLoads.RefMass(piece, MassKind.Current)) },
                { "body", PieceBodyController.AutoBody(piece).bodyName }
            };
        }

        /// <summary>The damping ratio of the piece's ticked suspensions; null when they differ.</summary>
        private static object PieceDamping(Piece piece)
        {
            float damping;
            return PieceChoices.Damping(piece, out damping) ? (object)System.Math.Round(damping, 3) : null;
        }

        private static string VesselName()
        {
            if (HighLogic.LoadedSceneIsEditor && EditorLogic.fetch != null && EditorLogic.fetch.ship != null)
            {
                return EditorLogic.fetch.ship.shipName ?? "";
            }
            Vessel vessel = FlightGlobals.ActiveVessel;
            return vessel != null ? vessel.vesselName : "";
        }

        /// <summary>What a tool did, followed by the read of the suspensions.</summary>
        private static object Done(string what)
        {
            Dictionary<string, object> result = new Dictionary<string, object> { { "result", what } };
            object read = Read();
            Dictionary<string, object> fields = read as Dictionary<string, object>;
            if (fields != null)
            {
                foreach (KeyValuePair<string, object> field in fields)
                {
                    result[field.Key] = field.Value;
                }
            }
            return result;
        }

        /// <summary>The answer of every tool while the fixed tuning is off.</summary>
        private static object Off()
        {
            return new Dictionary<string, object>
            {
                { "active", false },
                { "result", "The fixed tuning is off (fixedTuning = false in settings.cfg)" }
            };
        }
    }
}
