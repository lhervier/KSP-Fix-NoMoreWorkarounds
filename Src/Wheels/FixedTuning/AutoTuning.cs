using System.Collections.Generic;
using HarmonyLib;
using UnityEngine;
using com.github.lhervier.ksp.nmw.wheels.fixedtuning.pieces;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning
{
    /// <summary>
    /// The setting a suspension has while the player leaves it in automatic: the spring for the mean mass, halfway
    /// between empty and full tanks, of what its piece carries, shared so that every suspension sinks alike
    /// (<see cref="PieceLoads.Shares"/>), on the body the vessel is at, at the default compression and damping ratio. It is worked out again when a decoupler of the vessel fires, when
    /// the body changes, and when what the player said of who carries whom changes or ends, not when parts are added or removed. A suspension the player set is never changed.
    /// </summary>
    internal static class AutoTuning
    {
        /// <summary>
        /// The suspensions in automatic just attached in EVA construction: on a piece the player set, they join it as
        /// set, not as automatic.
        /// </summary>
        private static readonly HashSet<ModuleSuspensionTuning> attachedInEva = new HashSet<ModuleSuspensionTuning>();

        /// <summary>Whether the vessel being built is to be worked out again at the next frame.</summary>
        private static bool editorDue;

        public static void Install(Harmony harmony)
        {
            harmony.Patch(AccessTools.DeclaredMethod(typeof(ModuleDecouplerBase), nameof(ModuleDecouplerBase.OnDecouple)),
                prefix: new HarmonyMethod(typeof(AutoTuning), nameof(OnDecouplePrefix)));
            // Lambdas: a GameEvents event refuses a static method, whose delegate has no target.
            GameEvents.OnEVAConstructionModePartAttached.Add((vessel, part) => OnAttachedInEva(part));
            GameEvents.onPartUndock.Add(part => OnUndock(part));
            GameEvents.onVesselSOIChanged.Add(change => OnBodyChanged(change.host, change.from, change.to));
            GameEvents.onEditorShipModified.Add(ship =>
            {
                UpdateEditor(ship);
                editorDue = true;
            });
            GameEvents.onGameSceneLoadRequested.Add(scene => attachedInEva.Clear());
        }

        // ================================================================
        // When
        // ================================================================

        /// <summary>
        /// Marks every suspension of the vessel in automatic as to work out again. The parts are still together here:
        /// the marks follow them to their vessels, and the next physics step, the separation done, works them out.
        /// </summary>
        private static void OnDecouplePrefix(ModuleDecouplerBase __instance)
        {
            if (!HighLogic.LoadedSceneIsFlight || __instance.isDecoupled || __instance.vessel == null)
            {
                return;
            }
            MarkStale(__instance.vessel.parts);
        }

        /// <summary>Marks every suspension in automatic among <paramref name="parts"/> as to work out again.</summary>
        public static void MarkStale(IEnumerable<Part> parts)
        {
            foreach (ModuleSuspensionTuning t in FixedTuning.TuningsOf(parts))
            {
                t.autoStale = true;
            }
        }

        /// <summary>
        /// A port or a claw lets go, <paramref name="part"/> still held to its parent: what the player said of who carries
        /// whom across it is forgotten, and both sides are worked out again, each without the other.
        /// </summary>
        private static void OnUndock(Part part)
        {
            if (part == null || part.vessel == null || ModuleSuspensionLink.Of(part, part.parent) == "")
            {
                return;
            }
            ModuleSuspensionLink.Declare(part, part.parent, "");
            MarkStale(part.vessel.parts);
        }

        /// <summary>
        /// The suspensions the player set for the body the vessel leaves are shown for the one it reaches; their springs
        /// stay. Those set for another body, the one to land on, keep it.
        /// </summary>
        private static void OnBodyChanged(Vessel vessel, CelestialBody from, CelestialBody to)
        {
            if (vessel == null || !vessel.loaded || from == null || to == null || !to.hasSolidSurface)
            {
                return;
            }
            foreach (ModuleSuspensionTuning t in FixedTuning.TuningsOf(vessel.parts))
            {
                if (!t.IsAuto && t.tunedBody == from.bodyName)
                {
                    t.tunedBody = to.bodyName;
                }
            }
        }

        private static void OnAttachedInEva(Part part)
        {
            ModuleSuspensionTuning t = part != null ? part.FindModuleImplementing<ModuleSuspensionTuning>() : null;
            if (t != null && t.IsAuto)
            {
                t.autoStale = true;
                attachedInEva.Add(t);
            }
        }

        /// <summary>Whether a suspension in automatic must be worked out again, its vessel being at
        /// <paramref name="body"/>. A body without a surface (the Sun, Jool) changes nothing: nobody lands there.</summary>
        private static bool IsDue(ModuleSuspensionTuning t, CelestialBody body)
        {
            return t.IsAuto && (t.autoStale || !t.IsTuned || (body.hasSolidSurface && t.tunedBody != body.bodyName));
        }

        /// <summary>
        /// Called at each physics step for a suspension in flight: works out again, once, every suspension of its vessel
        /// that is due.
        /// </summary>
        public static void Step(ModuleSuspensionTuning tuning, Vessel vessel)
        {
            if (vessel.mainBody == null || !IsDue(tuning, vessel.mainBody))
            {
                return;
            }
            foreach (Piece piece in VesselPieces.Build(vessel.parts, vessel.vesselName))
            {
                List<ModuleSuspensionTuning> due = piece.Suspensions.FindAll(t => IsDue(t, vessel.mainBody));
                if (due.Count == 0)
                {
                    continue;
                }
                CelestialBody body = vessel.mainBody;
                if (!body.hasSolidSurface)
                {
                    body = FlightGlobals.Bodies.Find(b => b.bodyName == due[0].tunedBody) ?? FlightGlobals.GetHomeBody();
                }
                bool set = piece.Suspensions.Exists(t => !t.IsAuto);
                Apply(piece, body, due, t => set && attachedInEva.Contains(t));
            }
            foreach (ModuleSuspensionTuning t in FixedTuning.TuningsOf(vessel.parts))
            {
                attachedInEva.Remove(t);
            }
        }

        /// <summary>
        /// Called at each frame for a suspension in the editor. A craft being loaded is told modified before its parts have
        /// the craft ids it was saved with, which tell who carries whom: it is worked out again once they do.
        /// </summary>
        public static void StepEditor()
        {
            if (editorDue && EditorLogic.fetch != null)
            {
                editorDue = false;
                UpdateEditor(EditorLogic.fetch.ship);
            }
        }

        /// <summary>
        /// Works out every suspension in automatic of the vessel being built, for the home body. They stay marked: the
        /// launch works them out again for where the vessel stands.
        /// </summary>
        public static void UpdateEditor(ShipConstruct ship)
        {
            if (!FixedTuning.IsActive || !HighLogic.LoadedSceneIsEditor || ship == null)
            {
                return;
            }
            foreach (Piece piece in VesselPieces.Build(ship.parts, ship.shipName))
            {
                WorkOut(piece, FlightGlobals.GetHomeBody());
            }
        }

        /// <summary>Works out now the suspensions in automatic of <paramref name="piece"/>, for
        /// <paramref name="body"/>, and leaves them marked.</summary>
        public static void WorkOut(Piece piece, CelestialBody body)
        {
            List<ModuleSuspensionTuning> autos = piece.Suspensions.FindAll(t => t.IsAuto);
            if (autos.Count == 0)
            {
                return;
            }
            Apply(piece, body, autos, t => false);
            foreach (ModuleSuspensionTuning t in autos)
            {
                t.autoStale = true;
            }
        }

        // ================================================================
        // What
        // ================================================================

        /// <summary>Sets <paramref name="chosen"/>, suspensions of <paramref name="piece"/>: in automatic, or as set by
        /// the player for the mean mass where <paramref name="asSet"/> says so.</summary>
        private static void Apply(Piece piece, CelestialBody body, List<ModuleSuspensionTuning> chosen,
            System.Predicate<ModuleSuspensionTuning> asSet)
        {
            double mass = PieceLoads.RefMass(piece, MassKind.Mean);
            List<FixedTuning.Prediction> predictions = Predictions(piece, body).FindAll(p => chosen.Contains(p.Tuning));
            string what = $"automatic for {body.bodyName}, {mass:0.###} t over {piece.Suspensions.Count}, by the centre of mass";
            foreach (FixedTuning.Prediction p in predictions)
            {
                p.Tuning.Set(p.Spring, FixedTuning.Damping, p.Share, what,
                    asSet(p.Tuning) ? ModuleSuspensionTuning.HowMean : ModuleSuspensionTuning.HowAuto, body.bodyName);
            }
            if (HighLogic.LoadedSceneIsFlight)
            {
                Log.Info($"{piece.Name}: {predictions.Count} suspensions {what}{FixedTuning.Describe(predictions)}");
            }
        }

        /// <summary>
        /// The setting of each suspension of <paramref name="piece"/> in automatic. All of them share the mass, those
        /// the player set and the broken ones too: a wheel broken then repaired leaves the others as they are.
        /// </summary>
        public static List<FixedTuning.Prediction> Predictions(Piece piece, CelestialBody body)
        {
            // The vertical is that of every leg standing with these: a side tank with one splayed leg alone would take the
            // leg's own axis for it.
            return FixedTuning.Predict(piece.Suspensions, PieceLoads.RefMass(piece, MassKind.Mean), null,
                FixedTuning.SurfaceGravity(body), FixedTuning.Compression, true, PieceLoads.Standing(piece),
                PieceLoads.Shares(piece, piece.Suspensions, MassKind.Mean));
        }

    }
}
