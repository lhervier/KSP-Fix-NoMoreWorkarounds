using System.Collections.Generic;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.pieces
{
    /// <summary>
    /// A piece of a vessel: the parts that stay together when its separators fire or its ports undock, a node of the tree
    /// <see cref="VesselPieces.Build"/> makes from the vessel's root part.
    /// </summary>
    internal class Piece
    {
        /// <summary>
        /// What tells the piece apart from one session to the next: the persistent id of its first part, the one nearest
        /// the vessel's root.
        /// </summary>
        public uint Id;

        /// <summary>The parts of the piece, the first one nearest the vessel's root.</summary>
        public readonly List<Part> Parts = new List<Part>();

        public Piece Parent;
        public readonly List<Piece> Children = new List<Piece>();

        /// <summary>The part that splits the piece from its parent: a decoupler, a docking port, a claw; null for the root.
        /// </summary>
        public Part Separator;

        /// <summary>What kind of separator it is.</summary>
        public SeparatorKind SeparatorKind;

        /// <summary>The suspensions of the piece, in the order of its parts.</summary>
        public readonly List<ModuleSuspensionTuning> Suspensions = new List<ModuleSuspensionTuning>();

        /// <summary>The mass of the piece with its tanks full, whatever they hold now, in t.</summary>
        public double FullMass;

        /// <summary>The mass of the piece with the resources it holds now, in t.</summary>
        public double CurrentMass;

        /// <summary>The mass of the piece without its resources, in t.</summary>
        public double DryMass;

        /// <summary>The sum of each part's mass by the place of its centre of mass, in t m, in world space, for each of
        /// those masses: divided by the mass, the piece's centre of mass.</summary>
        public Vector3d FullMoment;
        public Vector3d CurrentMoment;
        public Vector3d DryMoment;

        /// <summary>The name shown, and where it comes from.</summary>
        public string Name;
        public NameSource NameSource;

        /// <summary>
        /// The part the name comes from, whose window tells the player which part it is: the part named, the docking
        /// port, the command module, the separator; null for the root piece named after the vessel.
        /// </summary>
        public Part NamePart;

        /// <summary>The type of vessel the piece names itself, for its icon; null without a command module nor a name given.
        /// </summary>
        public VesselType? Type;

        /// <summary>How many command modules the piece has besides the one it is named after.</summary>
        public int OtherCommands;

        /// <summary>The depth of the piece in the tree, 0 for the root.</summary>
        public int Depth;

        public bool HasSuspensions => Suspensions.Count > 0;

        /// <summary>Whether the piece or one below it has suspensions.</summary>
        public bool HoldsSuspensions => HasSuspensions || Children.Exists(c => c.HoldsSuspensions);

        /// <summary>
        /// Whether the window lists the piece: it holds suspensions, or its parent has some (whether the parent carries
        /// it changes what the parent's legs are set for). A module docked to a base without legs, with none itself,
        /// has nothing to set: listing it only crowds the window.
        /// </summary>
        public bool Shown => HoldsSuspensions || (Parent != null && Parent.HasSuspensions);
    }

    /// <summary>What the tanks are counted with in a mass.</summary>
    internal enum MassKind
    {
        /// <summary>Empty.</summary>
        Dry,
        /// <summary>What they hold now.</summary>
        Current,
        /// <summary>All they can hold.</summary>
        Full,
        /// <summary>Halfway between empty and full, as in automatic.</summary>
        Mean,
    }

    internal enum SeparatorKind
    {
        None,
        Decoupler,
        DockingPort,
        Claw,
    }

    internal enum NameSource
    {
        /// <summary>The name the player gave a part of the piece (its naming priority highest).</summary>
        Given,
        /// <summary>The name the piece had before docking, kept by its port.</summary>
        Docked,
        /// <summary>The title of its command module.</summary>
        Command,
        /// <summary>The vessel's name: the root piece, without a command module nor a name given.</summary>
        Vessel,
        /// <summary>What splits it from its parent.</summary>
        Separator,
    }
}
