using UnityEngine;

namespace com.github.lhervier.ksp.nmw.docking.dockingsnap
{
    /// <summary>
    /// Keeps the player's view through a docking in place, and aims it at the ports.
    ///
    /// The stock docking makes the merged vessel active when the docker was: the camera is set on that vessel (an Aim
    /// Camera on a part is lost), takes the view angles last saved with it, backs away to fit it, then glides toward
    /// its centre of mass, far from the ports. When the dockee was active, the camera stays on it and glides to the new
    /// centre of mass the same way.
    ///
    /// Noted before the docking (<see cref="Note"/>), the view is given back after it (<see cref="Aim"/>): same mode,
    /// angles and distance, the pivot where it stood, gliding from there to a port, as Aim Camera would; Reset Camera,
    /// in that port's window, goes back to the vessel. The port is the one on the side of the part the vessel is
    /// controlled from: the side the game keeps active when the ports undock, so that the camera stays on the vessel
    /// flown then. A part the player was aiming at is aimed at again. A camera on anything else (another vessel, no
    /// target) is left to the game.
    /// </summary>
    internal static class DockingCamera
    {
        private static bool noted;
        // The part the player was aiming at; null when the camera followed the active vessel: a port is aimed at then.
        private static Part aimedPart;
        private static Vector3 pivot;
        private static FlightCamera.Modes mode;
        private static float pitch;
        private static float heading;
        private static float distance;

        /// <summary>Notes the view when the camera aims at a part of either vessel, or follows the active vessel when it
        /// is one of the two; else nothing.</summary>
        public static void Note(ModuleDockingNode dockerNode, ModuleDockingNode dockeeNode)
        {
            noted = false;
            aimedPart = null;
            FlightCamera camera = FlightCamera.fetch;
            if (camera == null || camera.GetPivot() == null)
            {
                return;
            }
            Vessel docker = dockerNode.vessel;
            Vessel dockee = dockeeNode.vessel;
            Vessel active = FlightGlobals.ActiveVessel;
            if (camera.targetMode == FlightCamera.TargetMode.Part && camera.partTarget != null
                && (camera.partTarget.vessel == docker || camera.partTarget.vessel == dockee))
            {
                aimedPart = camera.partTarget;
            }
            else if (!(camera.targetMode == FlightCamera.TargetMode.Vessel && camera.vesselTarget == active
                && (active == docker || active == dockee)))
            {
                return;
            }
            noted = true;
            pivot = camera.GetPivot().position;
            mode = camera.mode;
            pitch = FlightCamera.CamPitch;
            heading = FlightCamera.CamHdg;
            distance = camera.Distance;
        }

        /// <summary>Gives back the view noted by <see cref="Note"/>, aimed at the part the player was aiming at, else at
        /// the port on the side of the control part. Call once every part stands where it stood before the
        /// docking.</summary>
        public static void Aim(ModuleDockingNode dockerNode, ModuleDockingNode dockeeNode)
        {
            if (!noted)
            {
                return;
            }
            noted = false;
            Part part = aimedPart != null ? aimedPart : ControlSidePort(dockerNode, dockeeNode);
            aimedPart = null;
            FlightCamera camera = FlightCamera.fetch;
            if (part == null || camera == null || part.vessel != FlightGlobals.ActiveVessel)
            {
                return;
            }
            if (camera.mode != mode)
            {
                camera.setModeImmediate(mode);
            }
            FlightCamera.CamPitch = pitch;
            FlightCamera.CamHdg = heading;
            camera.SetDistanceImmediate(distance);
            camera.GetPivot().position = pivot;
            // keepWorldPos: the pivot stays where the player was looking, then glides to the part.
            camera.SetTarget(part.partTransform, true, FlightCamera.TargetMode.Part);
            Log.Info($"Camera aimed at {part.partInfo?.title ?? part.name} ({part.persistentId})");
        }

        /// <summary>Forgets a noted view: the docking was left to the game, or failed.</summary>
        public static void Forget()
        {
            noted = false;
            aimedPart = null;
        }

        /// <summary>The port on the side of the part the merged vessel is controlled from. When the ports undock, the
        /// child port leaves with what hangs from it, and the game makes that new vessel active only when the control
        /// part left with it (ModuleDockingNode.Undock): the port of that side stays on the active vessel.</summary>
        private static Part ControlSidePort(ModuleDockingNode dockerNode, ModuleDockingNode dockeeNode)
        {
            Part child, parent;
            if (dockerNode.part.parent == dockeeNode.part)
            {
                child = dockerNode.part;
                parent = dockeeNode.part;
            }
            else if (dockeeNode.part.parent == dockerNode.part)
            {
                child = dockeeNode.part;
                parent = dockerNode.part;
            }
            else
            {
                return null;
            }
            Part control = child.vessel != null ? child.vessel.GetReferenceTransformPart() : null;
            return control != null && PortGeometry.HangsFrom(control, child) ? child : parent;
        }
    }
}
