using System.Collections.Generic;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.docking.dockingsnap
{
    /// <summary>
    /// The other pairs of ports docked between the two sides of a pair that aligns, however many: two vessels docked by
    /// several pairs of ports at once. The game joins the vessels by one pair only, which carries the hierarchy; each other
    /// one is docked within the merged vessel, by a joint born where its ports stood, which would hold the vessels there
    /// while the first pair aligns.
    ///
    /// The rest of those joints is brought along, from where the ports stood to where the vessel's geometry puts them once
    /// the first pair is aligned, one vessel turned around that pair's axis so that they meet (see <see cref="Turn"/>).
    /// Ports built to face each other end against each other. The others keep the gap they were built with: pulling them
    /// together would bend the vessels and open the first pair again.
    /// </summary>
    internal class LoopPorts
    {
        /// <summary>One pair docked within the vessel: the node that holds its joint, and the other one.</summary>
        private class Loop
        {
            public ModuleDockingNode Holder;
            public ModuleDockingNode Other;
            public PartJoint Joint;
            // What the joint's rest had more than the vessel's geometry when the pair was first seen, and the share of
            // the course done then: it fades until the end of the course.
            public Pose Excess;
            public float Since;
            // How far the ports stood from aligned when first seen, in percent (see PortGeometry.Alignment).
            public float Left;
        }

        private readonly List<Loop> loops = new List<Loop>();

        // The shortest distance to the first pair's axis, in metres, from which a pair tells how far a vessel has to
        // turn, and the largest such turn, in degrees: beyond, the vessels are not in the shape they were built in.
        private const float MinLever = 0.1f;
        private const float MaxTurn = 10f;

        /// <summary>Whether the vessels are docked by more than one pair of ports.</summary>
        public bool Any => loops.Count > 0;

        public void Clear()
        {
            loops.Clear();
        }

        /// <summary>
        /// Finds the pairs docked between the side that hangs from <paramref name="child"/> and the rest of its vessel, and
        /// forgets those undocked since. To be called while the pair is docked in place, at a share
        /// <paramref name="course"/> of its alignment: a pair may dock long after the first one. Returns whether it found a
        /// new one.
        /// </summary>
        public bool Refresh(Part child, float course)
        {
            bool found = false;
            loops.RemoveAll(l => l.Holder == null || l.Other == null || l.Joint == null ||
                l.Holder.sameVesselDockJoint != l.Joint || l.Holder.vessel != child.vessel ||
                l.Other.vessel != child.vessel);
            foreach (ModuleDockingNode n in child.vessel.FindPartModulesImplementing<ModuleDockingNode>())
            {
                if (n.sameVesselDockJoint == null || n.otherNode == null || n.otherNode.vessel != child.vessel ||
                    loops.Exists(l => l.Joint == n.sameVesselDockJoint) ||
                    PortGeometry.HangsFrom(n.part, child) == PortGeometry.HangsFrom(n.otherNode.part, child))
                {
                    continue;
                }
                // Just born, the joint is at rest where the ports stand.
                Pose rest = PortGeometry.LiveGap(n, n.otherNode);
                loops.Add(new Loop
                {
                    Holder = n,
                    Other = n.otherNode,
                    Joint = n.sameVesselDockJoint,
                    Excess = (PortGeometry.GeometryGap(n, n.otherNode).Inverse() * rest).Normalized(),
                    Since = course,
                    Left = 100f - PortGeometry.Alignment(rest, n, n.otherNode)
                });
                found = true;
                Log.Info($"{child.vessel.GetDisplayName()}: {n.part.partInfo.title} ({n.part.persistentId}) docked to " +
                    $"{n.otherNode.part.partInfo.title} ({n.otherNode.part.persistentId}) as well, " +
                    $"{rest.Pos.magnitude * 1000f:F1} mm apart: they follow the alignment");
            }
            return found;
        }

        /// <summary>The alignment the pairs had left when first seen, in percent of the whole course: the largest, 0
        /// without any.</summary>
        public float Left()
        {
            float left = 0f;
            foreach (Loop l in loops)
            {
                left = Mathf.Max(left, l.Left / Mathf.Max(0.1f, 1f - l.Since));
            }
            return left;
        }

        /// <summary>
        /// How far the docker's side has to turn around the first pair's axis, in degrees from <paramref name="closed"/>,
        /// for the other pairs to come as close as they can: a docking aligns the axes of two ports and leaves the roll as
        /// it is, which is enough for one pair, but leaves the others beside each other. Returns false when they do not tell:
        /// too close to that axis, or too far from each other in the vessel's geometry.
        /// </summary>
        public bool Turn(ModuleDockingNode docker, ModuleDockingNode dockee, Part child, Pose closed, out float turn)
        {
            turn = 0f;
            bool dockerHangs = docker.part == child;
            Pose toDocker = PortGeometry.InGeometry(docker).Inverse();
            Pose toDockee = PortGeometry.InGeometry(dockee).Inverse();
            float cross = 0f;
            float dot = 0f;
            foreach (Loop l in loops)
            {
                bool holderOnDocker = PortGeometry.HangsFrom(l.Holder.part, child) == dockerHangs;
                ModuleDockingNode a = holderOnDocker ? l.Holder : l.Other;
                ModuleDockingNode b = holderOnDocker ? l.Other : l.Holder;
                // Both nodes in the frame of the dockee's node, the first pair closed: its axis is z.
                Vector3 p = closed.Rot * (toDocker * PortGeometry.InGeometry(a)).Pos;
                Vector3 q = (toDockee * PortGeometry.InGeometry(b)).Pos;
                cross += p.x * q.y - p.y * q.x;
                dot += p.x * q.x + p.y * q.y;
            }
            if (dot < MinLever * MinLever)
            {
                return false;
            }
            float angle = Mathf.Atan2(cross, dot) * Mathf.Rad2Deg;
            if (Mathf.Abs(angle) > MaxTurn)
            {
                return false;
            }
            turn = angle;
            return true;
        }

        /// <summary>Moves the rest of the joints to where the vessel's geometry, just moved, puts the ports, at a share
        /// <paramref name="course"/> of the alignment.</summary>
        public void Follow(float course)
        {
            foreach (Loop l in loops)
            {
                float t = l.Since < 1f ? Mathf.Clamp01((course - l.Since) / (1f - l.Since)) : 1f;
                Pose none = new Pose(Vector3.zero, Quaternion.identity);
                Pose gap = PortGeometry.GeometryGap(l.Holder, l.Other) *
                    Pose.Lerp(l.Excess, none, t * t * (3f - 2f * t));
                PortGeometry.SetJointRest(l.Joint, l.Holder, l.Other, gap.Normalized());
            }
        }

        /// <summary>The gap, as they stand, of the pair that stands the farthest from docked: its distance in metres and
        /// the angle between its axes in degrees, each the largest of all the pairs.</summary>
        public void Widest(out float distance, out float angle)
        {
            distance = 0f;
            angle = 0f;
            foreach (Loop l in loops)
            {
                if (l.Holder == null || l.Other == null)
                {
                    continue;
                }
                Pose gap = PortGeometry.LiveGap(l.Holder, l.Other);
                distance = Mathf.Max(distance, gap.Pos.magnitude);
                angle = Mathf.Max(angle, Pose.Angle(gap.Rot, PortGeometry.Closed(gap).Rot));
            }
        }
    }
}
