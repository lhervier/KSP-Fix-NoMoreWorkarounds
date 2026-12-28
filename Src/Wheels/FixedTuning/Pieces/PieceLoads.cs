using System.Collections.Generic;

namespace com.github.lhervier.ksp.nmw.wheels.fixedtuning.pieces
{
    /// <summary>
    /// What the suspensions of a piece are set to carry: the piece itself, and the pieces its links count with it
    /// (<see cref="PieceChoices.LinkOf"/>). Unless the player says otherwise, what a decoupler holds counts when it has
    /// no suspension of its own, and what a docking port or a claw holds does not. The parent and the child count alike:
    /// the vessel's root changes nothing.
    /// </summary>
    internal static class PieceLoads
    {
        /// <summary>
        /// The mass <paramref name="piece"/> is set for, in t: its own, plus its share of each piece it carries, directly
        /// or through one another. Several pieces carrying the same one, side tanks around a core, share it by their
        /// number of suspensions; but not with one that carries them, or that they carry.
        /// </summary>
        public static double RefMass(Piece piece, MassKind kind)
        {
            double mass = Own(piece, kind);
            foreach (Piece load in Carried(piece))
            {
                int suspensions = piece.Suspensions.Count;
                foreach (Piece sharer in Sharers(piece, load))
                {
                    suspensions += sharer.Suspensions.Count;
                }
                mass += Own(load, kind) * piece.Suspensions.Count / System.Math.Max(suspensions, 1);
            }
            return mass;
        }

        /// <summary>The suspensions of <paramref name="piece"/>, and of the pieces that share what it carries: those the
        /// whole stands on, whose mean axis is the vertical.</summary>
        public static List<ModuleSuspensionTuning> Standing(Piece piece)
        {
            HashSet<Piece> together = new HashSet<Piece> { piece };
            foreach (Piece load in Carried(piece))
            {
                together.UnionWith(Sharers(piece, load));
            }
            List<ModuleSuspensionTuning> standing = new List<ModuleSuspensionTuning>();
            foreach (Piece p in together)
            {
                standing.AddRange(p.Suspensions);
            }
            return standing;
        }

        /// <summary>Whether <paramref name="piece"/> is set for more than itself.</summary>
        public static bool CarriesAnything(Piece piece)
        {
            return Carried(piece).Count > 0;
        }

        private static double Own(Piece piece, MassKind kind)
        {
            switch (kind)
            {
                case MassKind.Full: return piece.FullMass;
                case MassKind.Current: return piece.CurrentMass;
                case MassKind.Dry: return piece.DryMass;
                default: return 0.5 * (piece.DryMass + piece.FullMass);
            }
        }

        /// <summary>The other pieces with suspensions that carry <paramref name="load"/> beside <paramref name="piece"/>.
        /// </summary>
        private static List<Piece> Sharers(Piece piece, Piece load)
        {
            List<Piece> sharers = new List<Piece>();
            HashSet<Piece> mine = Carried(piece);
            Piece root = piece;
            while (root.Parent != null)
            {
                root = root.Parent;
            }
            foreach (Piece other in Below(root))
            {
                if (other == piece || other == load || !other.HasSuspensions || mine.Contains(other))
                {
                    continue;
                }
                HashSet<Piece> its = Carried(other);
                if (its.Contains(load) && !its.Contains(piece))
                {
                    sharers.Add(other);
                }
            }
            return sharers;
        }

        private static IEnumerable<Piece> Below(Piece piece)
        {
            yield return piece;
            foreach (Piece child in piece.Children)
            {
                foreach (Piece p in Below(child))
                {
                    yield return p;
                }
            }
        }

        /// <summary>The pieces <paramref name="piece"/> carries, directly or through one another, itself left out.
        /// </summary>
        private static HashSet<Piece> Carried(Piece piece)
        {
            HashSet<Piece> carried = new HashSet<Piece>();
            if (!piece.HasSuspensions)
            {
                return carried;
            }
            Queue<Piece> left = new Queue<Piece>();
            left.Enqueue(piece);
            while (left.Count > 0)
            {
                Piece from = left.Dequeue();
                foreach (Piece next in CarriedDirectly(from))
                {
                    if (next != piece && carried.Add(next))
                    {
                        left.Enqueue(next);
                    }
                }
            }
            return carried;
        }

        private static IEnumerable<Piece> CarriedDirectly(Piece piece)
        {
            if (piece.Parent != null && (BothBare(piece) || PieceChoices.LinkOf(piece) == Link.CarriesParent))
            {
                yield return piece.Parent;
            }
            foreach (Piece child in piece.Children)
            {
                if (BothBare(child) || PieceChoices.LinkOf(child) == Link.OnParent)
                {
                    yield return child;
                }
            }
        }

        /// <summary>Whether a decoupler holds <paramref name="piece"/> to its parent, neither having suspensions: what
        /// carries one carries the other.</summary>
        private static bool BothBare(Piece piece)
        {
            return piece.SeparatorKind == SeparatorKind.Decoupler && !piece.HasSuspensions &&
                !piece.Parent.HasSuspensions;
        }
    }
}
