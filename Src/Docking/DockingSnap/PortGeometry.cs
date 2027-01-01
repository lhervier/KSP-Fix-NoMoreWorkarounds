using System.Collections.Generic;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.docking.dockingsnap
{
    /// <summary>
    /// The geometry of a pair of docking ports: where their nodes stand from one another, in the world and in the
    /// vessel's geometry, and how to move the joint and the geometry between them. A gap is always the docker's node
    /// in the frame of the dockee's node.
    /// </summary>
    internal static class PortGeometry
    {
        /// <summary>The docking node of a port, in the frame of the port's part.</summary>
        public static Pose Local(ModuleDockingNode n)
        {
            return Pose.Of(n.part.transform).Inverse() * Pose.Of(n.nodeTransform);
        }

        /// <summary>The docking node of a port, in its vessel's geometry.</summary>
        public static Pose InGeometry(ModuleDockingNode n)
        {
            return Pose.Geometry(n.part) * Local(n);
        }

        /// <summary>The gap between two ports as they stand now.</summary>
        public static Pose LiveGap(ModuleDockingNode docker, ModuleDockingNode dockee)
        {
            return Pose.Of(dockee.nodeTransform).Inverse() * Pose.Of(docker.nodeTransform);
        }

        /// <summary>The gap between two ports in their vessel's geometry.</summary>
        public static Pose GeometryGap(ModuleDockingNode docker, ModuleDockingNode dockee)
        {
            return InGeometry(dockee).Inverse() * InGeometry(docker);
        }

        /// <summary>The gap of two ports perfectly docked, from <paramref name="gap"/>: both nodes at the same place,
        /// the docker's axis opposite the dockee's, the roll left as it is.</summary>
        public static Pose Closed(Pose gap)
        {
            Quaternion turn = Quaternion.FromToRotation(gap.Rot * Vector3.forward, Vector3.back);
            return new Pose(Vector3.zero, (turn * gap.Rot).normalized);
        }

        /// <summary>
        /// How well two ports at <paramref name="gap"/> stand in line, in percent: 0 at the edge of what they capture,
        /// 100 when their nodes meet and their axes face each other. Of the distance between the nodes against the
        /// capture range, and the angle between the axes against the largest one the capture takes, the worse counts:
        /// two ports captured at the edge of either start at 0 %. The roll is left out, as the alignment keeps it.
        /// </summary>
        public static float Alignment(Pose gap, ModuleDockingNode a, ModuleDockingNode b)
        {
            // The tighter tolerances of the two ports: the capture needs both within them (ModuleDockingNode.
            // CheckDockContact, from the port that captures).
            float range = Mathf.Max(1e-4f, Mathf.Min(a.captureRange, b.captureRange));
            float maxAngle = Mathf.Max(1e-3f,
                Mathf.Acos(Mathf.Clamp(Mathf.Max(a.captureMinFwdDot, b.captureMinFwdDot), -1f, 1f)) * Mathf.Rad2Deg);
            float distance = gap.Pos.magnitude / range;
            float angle = Pose.Angle(gap.Rot, Closed(gap).Rot) / maxAngle;
            return Mathf.Clamp01(1f - Mathf.Max(distance, angle)) * 100f;
        }

        /// <summary>
        /// The port of the pair that hangs from the other in the vessel's hierarchy, the other one, and the gap of the
        /// first one's node in the frame of the second one's. Returns false when neither port is the parent of the
        /// other: they are no longer docked to each other.
        /// </summary>
        public static bool Hierarchy(ModuleDockingNode docker, ModuleDockingNode dockee, Pose gap,
            out ModuleDockingNode child, out ModuleDockingNode parent, out Pose childGap)
        {
            if (docker.part.parent == dockee.part)
            {
                child = docker;
                parent = dockee;
                childGap = gap;
                return true;
            }
            if (dockee.part.parent == docker.part)
            {
                // The vessel was given a root on the docker's side: the dockee's side hangs from the docker.
                child = dockee;
                parent = docker;
                childGap = gap.Inverse().Normalized();
                return true;
            }
            child = null;
            parent = null;
            childGap = gap;
            return false;
        }

        /// <summary>Whether a part is the given part or hangs from it in the hierarchy.</summary>
        public static bool HangsFrom(Part p, Part from)
        {
            for (Part q = p; q != null; q = q.parent)
            {
                if (q == from)
                {
                    return true;
                }
            }
            return false;
        }

        /// <summary>Moves the vessel's geometry of the side that hangs from the child port, so that the two nodes stand at
        /// <paramref name="gap"/> from each other in it.</summary>
        public static void SetGeometry(ModuleDockingNode docker, ModuleDockingNode dockee, Pose gap)
        {
            if (!Hierarchy(docker, dockee, gap, out ModuleDockingNode child, out ModuleDockingNode parent,
                out Pose childGap))
            {
                return;
            }
            // Every rotation written is normalized: Quaternion.Inverse is the conjugate, and a rotation composed with it
            // again and again sees its norm squared at each update, until orgPos and orgRot turn NaN, and the internal
            // models with them, which crashes Unity's shadow culling as a Kerbal's portrait renders.
            Pose move = (InGeometry(parent) * childGap * InGeometry(child).Inverse()).Normalized();
            Stack<Part> todo = new Stack<Part>();
            todo.Push(child.part);
            while (todo.Count > 0)
            {
                Part p = todo.Pop();
                Pose g = move * Pose.Geometry(p);
                p.orgPos = g.Pos;
                p.orgRot = g.Rot.normalized;
                foreach (Part c in p.children)
                {
                    todo.Push(c);
                }
            }
        }

        /// <summary>
        /// Moves the rest of the joint between the two ports to <paramref name="gap"/>, without rebuilding it. Returns
        /// false, changing nothing, when the ports are no longer docked to each other, the joint is missing, or the
        /// pose aimed at is not a number.
        /// </summary>
        public static bool SetJointRest(ModuleDockingNode docker, ModuleDockingNode dockee, Pose gap)
        {
            if (!Hierarchy(docker, dockee, gap, out ModuleDockingNode child, out ModuleDockingNode parent,
                out Pose childGap))
            {
                return false;
            }
            return SetJointRest(child.part.attachJoint, child, parent, childGap);
        }

        /// <summary>
        /// Moves the rest of a joint between two ports to <paramref name="gap"/>, the node of <paramref name="a"/> in the
        /// frame of <paramref name="b"/>'s, without rebuilding it, whichever port holds it. Returns false, changing
        /// nothing, when the joint is missing or the pose aimed at is not a number.
        /// </summary>
        public static bool SetJointRest(PartJoint joint, ModuleDockingNode a, ModuleDockingNode b, Pose gap)
        {
            if (joint == null || joint.joints == null || joint.joints.Count == 0 || joint.joints[0] == null)
            {
                return false;
            }
            // The port that holds the joint is the one moved.
            bool heldByA = joint.joints[0].gameObject != b.part.gameObject;
            ModuleDockingNode mover = heldByA ? a : b;
            ModuleDockingNode still = heldByA ? b : a;
            Part p = mover.part;
            Pose live = Pose.Of(p.transform);
            Pose target = Pose.Of(still.nodeTransform) * (heldByA ? gap : gap.Inverse()) * Local(mover).Inverse();
            if (!target.IsFinite())
            {
                return false;
            }
            // Rebuilding the joint would fire onPartJointBreak and leave the old joint until the end of the frame.
            // Instead, the port is put where the new rest would hold it, the joint's connected anchor is read
            // again there and its axis set again, which makes Unity take its rotation at rest from the poses of the
            // moment; then the port goes back where it was.
            Place(p, target.Normalized());
            foreach (ConfigurableJoint j in joint.joints)
            {
                if (j == null || j.connectedBody == null)
                {
                    continue;
                }
                j.connectedAnchor = j.connectedBody.transform.InverseTransformPoint(j.transform.TransformPoint(j.anchor));
                j.axis = j.axis;
            }
            Place(p, live);
            return true;
        }

        /// <summary>Puts a part, and its rigidbody if it has one, at a pose.</summary>
        public static void Place(Part p, Pose pose)
        {
            p.transform.SetPositionAndRotation(pose.Pos, pose.Rot);
            if (p.rb != null)
            {
                p.rb.position = pose.Pos;
                p.rb.rotation = pose.Rot;
            }
        }
    }
}
