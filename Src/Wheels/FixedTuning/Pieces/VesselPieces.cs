using System.Collections.Generic;
using HarmonyLib;
using KSP.Localization;
using KSP.UI;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.pieces
{
    /// <summary>
    /// Cuts a vessel into its pieces: from its root part, a new piece starts past each decoupler not fired yet, each pair
    /// of docking ports docked (or attached port to port in the editor) and each claw holding something. The pieces form a
    /// tree, the root piece holding the root part.
    /// </summary>
    internal static class VesselPieces
    {
        /// <summary>
        /// Returns the pieces of the vessel made of <paramref name="parts"/>, the root first, then each piece before its
        /// children (depth first, in the order of the parts' children). Empty without a root part.
        /// </summary>
        /// <param name="vesselName">The vessel's name, for a root piece without a command module nor a name given.</param>
        public static List<Piece> Build(IList<Part> parts, string vesselName)
        {
            List<Piece> result = new List<Piece>();
            Part root = null;
            foreach (Part p in parts)
            {
                if (p != null && p.parent == null)
                {
                    root = p;
                    break;
                }
            }
            if (root == null)
            {
                return result;
            }
            Piece rootPiece = NewPiece(root, null, null, SeparatorKind.None, result);
            Walk(root, rootPiece, result);
            foreach (Piece piece in result)
            {
                Finish(piece, vesselName);
            }
            return result;
        }

        /// <summary>Adds the parts under <paramref name="part"/> to its piece, or to new pieces past a separator.</summary>
        private static void Walk(Part part, Piece piece, List<Piece> result)
        {
            foreach (Part child in part.children)
            {
                if (child == null)
                {
                    continue;
                }
                Part separator;
                SeparatorKind kind = SeparatorBetween(part, child, out separator);
                if (kind == SeparatorKind.None)
                {
                    piece.Parts.Add(child);
                    Walk(child, piece, result);
                }
                else
                {
                    Piece next = NewPiece(child, piece, separator, kind, result);
                    Walk(child, next, result);
                }
            }
        }

        private static Piece NewPiece(Part first, Piece parent, Part separator, SeparatorKind kind, List<Piece> result)
        {
            Piece piece = new Piece
            {
                Id = first.persistentId,
                Parent = parent,
                Separator = separator,
                SeparatorKind = kind,
                Depth = parent != null ? parent.Depth + 1 : 0,
            };
            piece.Parts.Add(first);
            if (parent != null)
            {
                parent.Children.Add(piece);
            }
            result.Add(piece);
            return piece;
        }

        /// <summary>
        /// Returns what splits <paramref name="child"/> from its parent part <paramref name="parent"/>, and which of the
        /// two parts it is; <see cref="SeparatorKind.None"/> when they stay together. A decoupler stays on the side of its
        /// parts that do not leave: with its parent when the child is on its explosive node, with its child when the
        /// parent is (an omni decoupler leaves everything on its other side).
        /// </summary>
        private static SeparatorKind SeparatorBetween(Part parent, Part child, out Part separator)
        {
            separator = null;
            // Decouplers.
            if (Leaves(parent, child))
            {
                separator = parent;
                return SeparatorKind.Decoupler;
            }
            if (Leaves(child, parent))
            {
                separator = child;
                return SeparatorKind.Decoupler;
            }
            // Docking ports: docked to each other in flight, or attached port to port.
            ModuleDockingNode parentPort = parent.FindModuleImplementing<ModuleDockingNode>();
            ModuleDockingNode childPort = child.FindModuleImplementing<ModuleDockingNode>();
            if (DockedTo(parentPort, child) || DockedTo(childPort, parent) || (parentPort != null && childPort != null &&
                (HighLogic.LoadedSceneIsEditor || IsPreAttached(parentPort) || IsPreAttached(childPort))))
            {
                // The port on the child's side names the piece by what it was before docking.
                separator = childPort != null ? child : parent;
                return SeparatorKind.DockingPort;
            }
            // Claws holding something.
            if (Grapples(parent, child))
            {
                separator = parent;
                return SeparatorKind.Claw;
            }
            if (Grapples(child, parent))
            {
                separator = child;
                return SeparatorKind.Claw;
            }
            return SeparatorKind.None;
        }

        /// <summary>Whether <paramref name="decoupler"/> holds a decoupler not fired yet that lets <paramref name="other"/>
        /// go.</summary>
        private static bool Leaves(Part decoupler, Part other)
        {
            foreach (PartModule m in decoupler.Modules)
            {
                ModuleDecouplerBase d = m as ModuleDecouplerBase;
                if (d == null || d.isDecoupled)
                {
                    continue;
                }
                if (d.isOmniDecoupler)
                {
                    return true;
                }
                AttachNode node = d.ExplosiveNode;
                if (node != null && node.attachedPart == other)
                {
                    return true;
                }
            }
            return false;
        }

        private static bool DockedTo(ModuleDockingNode port, Part other)
        {
            return port != null && port.state != null && port.state.Contains("Docked") &&
                port.dockedPartUId != 0 && port.dockedPartUId == other.flightID;
        }

        private static bool IsPreAttached(ModuleDockingNode port)
        {
            return port.state != null && port.state.Contains("PreAttached");
        }

        private static bool Grapples(Part claw, Part other)
        {
            ModuleGrappleNode g = claw.FindModuleImplementing<ModuleGrappleNode>();
            return g != null && g.state != null && g.state.Contains("Grappled") && g.dockedPartUId != 0 &&
                g.dockedPartUId == other.flightID;
        }

        private static readonly AccessTools.FieldRef<Part, float> ModuleMass =
            AccessTools.FieldRefAccess<Part, float>("moduleMass");

        /// <summary>
        /// The mass of <paramref name="p"/>, with the crew that will fly in it, in t. In flight, Part.mass. In the editor,
        /// Part.mass is no help: Part.FixedUpdate puts it back to the part's prefab and modules (UpdateMass), then adds
        /// the crew only while the crew dialog exists, and anything that calls UpdateMass in between, as a ship
        /// modified does, leaves the crew out until the next physics step. So the mass is rebuilt: the prefab and the
        /// modules, as UpdateMass sums them, plus the crew the editor's manifest puts in the part, as a launch does.
        /// </summary>
        internal static float MassOf(Part p)
        {
            if (!HighLogic.LoadedSceneIsEditor || p.prefabMass <= 0f)
            {
                return p.mass;
            }
            float mass = p.prefabMass + ModuleMass(p);
            if (p.partInfo != null)
            {
                mass = Mathf.Max(mass, p.partInfo.MinimumMass);
            }
            VesselCrewManifest manifest = CrewAssignmentDialog.Instance != null &&
                CrewAssignmentDialog.Instance.CurrentManifestUnsafe != null
                ? CrewAssignmentDialog.Instance.CurrentManifestUnsafe : ShipConstruction.ShipManifest;
            PartCrewManifest crew = manifest != null ? manifest.GetPartCrewManifest(p.craftID) : null;
            if (crew != null)
            {
                foreach (ProtoCrewMember kerbal in crew.GetPartCrew())
                {
                    if (kerbal != null)
                    {
                        mass += PhysicsGlobals.KerbalCrewMass + kerbal.ResourceMass() + kerbal.InventoryMass();
                    }
                }
            }
            return mass;
        }

        /// <summary>The mass of the resources <paramref name="p"/> holds with its tanks full, in t: Part.GetResourceMass
        /// with the capacity of each instead of its amount.</summary>
        internal static double FullResourceMass(Part p)
        {
            double mass = 0;
            foreach (PartResource r in p.Resources)
            {
                mass += r.maxAmount * r.info.density;
            }
            return mass;
        }

        /// <summary>Where the mass of <paramref name="p"/> acts, in world space: its centre of mass, or its parent's when the
        /// game gives it no physics of its own, as the editor's marker counts it (EditorMarker_CoM).</summary>
        private static Vector3d CentreOf(Part p)
        {
            Part body = p.physicalSignificance == Part.PhysicalSignificance.FULL || p.parent == null ? p : p.parent;
            return body.transform.position + body.transform.rotation * body.CoMOffset;
        }

        /// <summary>Gathers the piece's suspensions, masses and centres of mass, and names it.</summary>
        private static void Finish(Piece piece, string vesselName)
        {
            piece.Suspensions.AddRange(FixedTuning.TuningsOf(piece.Parts));
            foreach (Part p in piece.Parts)
            {
                double dry = MassOf(p);
                double current = dry + p.GetResourceMass();
                double full = dry + FullResourceMass(p);
                Vector3d centre = CentreOf(p);
                piece.DryMass += dry;
                piece.CurrentMass += current;
                piece.FullMass += full;
                piece.DryMoment += centre * dry;
                piece.CurrentMoment += centre * current;
                piece.FullMoment += centre * full;
            }
            Name(piece, vesselName);
        }

        /// <summary>
        /// A vessel's name as the game shows it: the crafts that come with KSP are named by a tag (#autoLOC_...).
        /// </summary>
        public static string DisplayName(string vesselName)
        {
            return string.IsNullOrEmpty(vesselName) ? "" : Localizer.Format(vesselName);
        }

        /// <summary>
        /// Names the piece, in this order: the name the player gave one of its parts, the highest naming priority winning
        /// and the first part on a tie, as the game does (VesselNaming.FindPriorityNamePart); the name its docking port
        /// kept from before docking; its command module's title; the vessel's name for the root piece; what splits it from
        /// its parent.
        /// </summary>
        private static void Name(Piece piece, string vesselName)
        {
            Part named = null;
            int priority = 0;
            foreach (Part p in piece.Parts)
            {
                if (p.vesselNaming != null && p.vesselNaming.namingPriority > priority &&
                    !string.IsNullOrEmpty(p.vesselNaming.vesselName))
                {
                    named = p;
                    priority = p.vesselNaming.namingPriority;
                }
            }
            List<Part> commands = piece.Parts.FindAll(p => p.FindModuleImplementing<ModuleCommand>() != null);
            piece.OtherCommands = commands.Count > 1 ? commands.Count - 1 : 0;
            if (commands.Count > 0)
            {
                ModuleCommand command = commands[0].FindModuleImplementing<ModuleCommand>();
                piece.Type = command.minimumCrew > 0 ? VesselType.Ship : VesselType.Probe;
            }

            if (named != null)
            {
                piece.Name = DisplayName(named.vesselNaming.vesselName);
                piece.NameSource = NameSource.Given;
                piece.NamePart = named;
                piece.Type = named.vesselNaming.vesselType;
                return;
            }
            if (piece.SeparatorKind == SeparatorKind.DockingPort && piece.Separator != null)
            {
                ModuleDockingNode port = piece.Separator.FindModuleImplementing<ModuleDockingNode>();
                if (port != null && port.vesselInfo != null && !string.IsNullOrEmpty(port.vesselInfo.name))
                {
                    piece.Name = DisplayName(port.vesselInfo.name);
                    piece.NameSource = NameSource.Docked;
                    piece.NamePart = piece.Separator;
                    piece.Type = port.vesselInfo.vesselType;
                    return;
                }
            }
            if (commands.Count > 0)
            {
                piece.Name = commands[0].partInfo.title;
                piece.NameSource = NameSource.Command;
                piece.NamePart = commands[0];
                return;
            }
            if (piece.Parent == null)
            {
                piece.Name = DisplayName(vesselName);
                piece.NameSource = NameSource.Vessel;
                return;
            }
            piece.Name = piece.Separator != null ? piece.Separator.partInfo.title : "";
            piece.NameSource = NameSource.Separator;
            piece.NamePart = piece.Separator;
        }
    }
}
