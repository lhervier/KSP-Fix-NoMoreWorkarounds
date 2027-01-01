using System.Collections.Generic;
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
    ///
    /// When the ports are about to align by themselves, the view also closes in on them: a short glide to the port
    /// (<see cref="Arrived"/>), nearer than the player was. When something would then stand between the camera and
    /// the ports, as when the player docks looking from behind the vessel, it also turns to the closest angle that shows
    /// them, and when there is none, it neither turns nor comes nearer. Once the ports are aligned (<see cref="Release"/>), the camera goes where the stock docking
    /// would have left it: on the vessel's centre of mass, backed away as the game does, at the angles the player had. A player who zooms or aims the
    /// camera elsewhere meanwhile takes it back.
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
        // What the view angles turn in: the game keeps it private.
        private static Quaternion frame;

        // The glides of the camera, in seconds, and how long it stays on the ports once they are aligned.
        private const float GlideSeconds = 1.5f;
        private const float ReleaseDelay = 1.5f;
        // How far the camera stands from the ports, in times the distance at which they fill the screen.
        private const float ZoomOut = 5f;
        // The sizes a port is taken for, in metres.
        private const float SmallestPort = 0.3f;
        private const float LargestPort = 3.75f;
        // The angles tried when the player's do not show the ports, in degrees: the pitches within the game's limits.
        private const int TurnStep = 15;
        private const int LowestTurn = 45;
        private const int HighestTurn = 75;
        // The layers of what can hide the ports: the parts, and the terrain with its buildings.
        private const int SightMask = 1 << 0 | 1 << 15;

        // The port the camera closed in on, until it goes back to the vessel; null when there is none.
        private static Part closePort;
        // Its docking node, which the camera is held on: the port may be a small thing on the side of a large part.
        private static Transform closeNode;
        // Where the stock docking had set the camera, back from the vessel.
        private static float stockDistance;
        private static float releaseIn = -1f;

        private static bool gliding;
        private static float glideTime;
        private static Vector3 glideFrom;
        private static float distanceFrom;
        private static float distanceTo;
        private static float distanceSet;
        private static bool distanceHeld;
        // The view angles, in radians as the game's, x the pitch and y the heading.
        private static Vector2 anglesFrom;
        private static Vector2 anglesTo;
        private static Vector2 anglesSet;
        private static bool anglesHeld;

        /// <summary>Whether the camera has reached the ports, or is not on its way to them.</summary>
        public static bool Arrived => !gliding;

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
            frame = camera.GetPivot().rotation * Quaternion.Inverse(Turned(heading, pitch));
        }

        /// <summary>Gives back the view noted by <see cref="Note"/>, aimed at the part the player was aiming at, else at
        /// the port on the side of the control part. Call once every part stands where it stood before the
        /// docking. With <paramref name="closeIn"/>, the camera closes in on the port, unless the player was aiming at a
        /// part.</summary>
        public static void Aim(ModuleDockingNode dockerNode, ModuleDockingNode dockeeNode, bool closeIn)
        {
            if (!noted)
            {
                return;
            }
            noted = false;
            Part part = aimedPart != null ? aimedPart : ControlSidePort(dockerNode, dockeeNode);
            closeIn = closeIn && aimedPart == null;
            aimedPart = null;
            FlightCamera camera = FlightCamera.fetch;
            if (part == null || camera == null || part.vessel != FlightGlobals.ActiveVessel)
            {
                return;
            }
            float leftByGame = camera.Distance;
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
            // A glide under way was to a port of an earlier docking.
            Drop();
            if (closeIn && InFlightView())
            {
                closePort = part;
                closeNode = (part == dockerNode.part ? dockerNode : dockeeNode).nodeTransform;
                stockDistance = leftByGame;
                ChooseView(camera, dockerNode, dockeeNode, out float near, out Vector2 angles);
                Log.Debug($"Camera closing in on the ports, from {distance:F1} m to {near:F1} m, turned by " +
                    $"{Vector3.Angle(ToCamera(new Vector2(pitch, heading)), ToCamera(angles)):F0} degree(s)");
                StartGlide(camera, near, angles);
            }
        }

        /// <summary>The ports of the camera's last docking are aligned: it goes back to the vessel's centre of mass
        /// shortly after, unless the player has turned the view, zoomed, or aimed elsewhere since it left for the ports:
        /// it then stays on them, as the player set it.</summary>
        public static void Release(Part a, Part b)
        {
            if (closePort != null && (closePort == a || closePort == b))
            {
                releaseIn = ReleaseDelay;
            }
        }

        /// <summary>Moves the glides on, and holds the camera on the docking node between them, where the game would pull
        /// it to the part's centre of mass. To be called at every frame.</summary>
        public static void Update()
        {
            if (!gliding && ReferenceEquals(closePort, null))
            {
                return;
            }
            FlightCamera camera = FlightCamera.fetch;
            if (!HighLogic.LoadedSceneIsFlight || camera == null || !InFlightView() || !OnOurTarget(camera))
            {
                // Another scene, the map, a Kerbal's view, or a camera the player aimed elsewhere: theirs again.
                Drop();
                return;
            }
            if (FlightDriver.Pause)
            {
                return;
            }
            if (gliding)
            {
                Glide(camera);
                return;
            }
            camera.GetPivot().localPosition = NodeInPort();
            if (releaseIn < 0f)
            {
                return;
            }
            releaseIn -= Time.unscaledDeltaTime;
            if (Moved(camera))
            {
                releaseIn = -1f;
                Log.Debug("Camera moved by the player: it stays on the ports");
                return;
            }
            if (releaseIn < 0f)
            {
                Vessel v = closePort.vessel;
                closePort = null;
                closeNode = null;
                camera.SetTarget(v.vesselTransform, true, FlightCamera.TargetMode.Vessel);
                // As the game after a docking: never nearer than the player stands.
                StartGlide(camera, Mathf.Max(stockDistance, camera.Distance), new Vector2(pitch, heading));
                Log.Debug($"Camera back to {v.GetDisplayName()}, at {distanceTo:F1} m");
            }
        }

        /// <summary>The docking node the camera is held on, in the frame of its part.</summary>
        private static Vector3 NodeInPort()
        {
            return closeNode != null ? closePort.partTransform.InverseTransformPoint(closeNode.position) :
                closePort.CoMOffset;
        }

        private static bool InFlightView()
        {
            return CameraManager.Instance != null &&
                CameraManager.Instance.currentCameraMode == CameraManager.CameraMode.Flight;
        }

        /// <summary>Whether the camera still aims where it was aimed here: the port, or the active vessel once released.
        /// </summary>
        private static bool OnOurTarget(FlightCamera camera)
        {
            if (closePort != null)
            {
                return camera.targetMode == FlightCamera.TargetMode.Part && camera.partTarget == closePort &&
                    closePort.vessel == FlightGlobals.ActiveVessel;
            }
            return gliding && camera.targetMode == FlightCamera.TargetMode.Vessel &&
                camera.vesselTarget == FlightGlobals.ActiveVessel;
        }

        private static void StartGlide(FlightCamera camera, float to, Vector2 angles)
        {
            gliding = true;
            glideTime = 0f;
            glideFrom = camera.GetPivot().localPosition;
            distanceFrom = camera.Distance;
            distanceTo = to;
            distanceSet = distanceFrom;
            distanceHeld = true;
            anglesFrom = Angles();
            // The shorter way round.
            anglesTo = new Vector2(angles.x,
                anglesFrom.y + Mathf.DeltaAngle(anglesFrom.y * Mathf.Rad2Deg, angles.y * Mathf.Rad2Deg) * Mathf.Deg2Rad);
            anglesSet = anglesFrom;
            anglesHeld = true;
        }

        /// <summary>One frame of a glide: the pivot, which the game itself would take some ten seconds to bring to its
        /// target, the distance until the player zooms, and the angles until the player turns the view.</summary>
        private static void Glide(FlightCamera camera)
        {
            glideTime += Time.unscaledDeltaTime;
            float t = Mathf.Clamp01(glideTime / GlideSeconds);
            float eased = t * t * (3f - 2f * t);
            Vector3 end = closePort != null ? NodeInPort() : camera.vesselTarget.localCoM;
            camera.GetPivot().localPosition = Vector3.Lerp(glideFrom, end, eased);
            distanceHeld = distanceHeld && DistanceHeld(camera);
            if (distanceHeld)
            {
                camera.SetDistance(Mathf.Lerp(distanceFrom, distanceTo, eased));
                // Read back: the game clamps it.
                distanceSet = camera.Distance;
            }
            anglesHeld = anglesHeld && AnglesHeld();
            if (anglesHeld)
            {
                anglesSet = Vector2.Lerp(anglesFrom, anglesTo, eased);
                FlightCamera.CamPitch = anglesSet.x;
                FlightCamera.CamHdg = anglesSet.y;
            }
            gliding = t < 1f;
        }

        private static Vector2 Angles()
        {
            return new Vector2(FlightCamera.CamPitch, FlightCamera.CamHdg);
        }

        /// <summary>Whether the view angles are still those last set here: the player has not turned the view.</summary>
        private static bool AnglesHeld()
        {
            return (Angles() - anglesSet).magnitude < 1e-3f;
        }

        private static bool DistanceHeld(FlightCamera camera)
        {
            return Mathf.Abs(camera.Distance - distanceSet) < 0.001f * distanceSet;
        }

        /// <summary>Whether the player has turned the view or zoomed since the camera left for the ports.</summary>
        private static bool Moved(FlightCamera camera)
        {
            return !anglesHeld || !distanceHeld || !AnglesHeld() || !DistanceHeld(camera);
        }

        /// <summary>The rotation of the view angles, as FlightCamera applies them.</summary>
        private static Quaternion Turned(float hdg, float ptch)
        {
            return Quaternion.AngleAxis(hdg * Mathf.Rad2Deg, Vector3.up) *
                Quaternion.AngleAxis(ptch * Mathf.Rad2Deg, Vector3.right);
        }

        /// <summary>The direction from what the camera looks at to the camera, in the world, for some view angles.</summary>
        private static Vector3 ToCamera(Vector2 angles)
        {
            return frame * Turned(angles.y, angles.x) * Vector3.back;
        }

        /// <summary>How near the camera comes to the ports, a few times their size and never farther than
        /// it was, and from which angles: the player's if they show the ports from there, else the closest that do; where
        /// the camera was, when none does.</summary>
        private static void ChooseView(FlightCamera camera, ModuleDockingNode a, ModuleDockingNode b, out float near,
            out Vector2 angles)
        {
            // Two ports that dock are of the same size, whatever the parts that hold them: the smaller part tells it best.
            // Two large parts, each with a port of its own, are told by neither.
            float size = Mathf.Clamp(Mathf.Min(Size(a.part), Size(b.part)), SmallestPort, LargestPort);
            near = Mathf.Min(distance, Mathf.Max(camera.minDistance,
                KSPCameraUtil.GetDistanceToFit(Vector3.one * size, camera.FieldOfView) * ZoomOut));
            Vector2 own = new Vector2(pitch, heading);
            Vector3 toOwn = ToCamera(own);
            List<Vector2> views = new List<Vector2>();
            for (int h = 0; h < 360; h += TurnStep)
            {
                for (int p = -LowestTurn; p <= HighestTurn; p += TurnStep)
                {
                    views.Add(new Vector2(p * Mathf.Deg2Rad, heading + h * Mathf.Deg2Rad));
                }
            }
            views.Sort((u, v) => Vector3.Angle(ToCamera(u), toOwn).CompareTo(Vector3.Angle(ToCamera(v), toOwn)));
            views.Insert(0, own);
            foreach (Vector2 view in views)
            {
                if (Shows(ToCamera(view), near, size, a, b))
                {
                    angles = view;
                    return;
                }
            }
            near = distance;
            angles = own;
        }

        /// <summary>The largest dimension of what a part shows: hidden models, variants and effects left out.</summary>
        private static float Size(Part p)
        {
            Bounds all = default(Bounds);
            bool any = false;
            foreach (Renderer shown in p.FindModelComponents<Renderer>())
            {
                if (shown == null || !shown.enabled || !shown.gameObject.activeInHierarchy ||
                    !(shown is MeshRenderer || shown is SkinnedMeshRenderer))
                {
                    continue;
                }
                if (any)
                {
                    all.Encapsulate(shown.bounds);
                }
                else
                {
                    all = shown.bounds;
                    any = true;
                }
            }
            return any ? Largest(all.size) : LargestPort;
        }

        /// <summary>Whether nothing but the two ports stands between their meeting point and a camera in a direction,
        /// around the line of sight as well as on it. The rest of the parts that hold the ports, farther than the size of a
        /// port, counts as anything else.</summary>
        private static bool Shows(Vector3 toCamera, float near, float size, ModuleDockingNode a, ModuleDockingNode b)
        {
            Vector3 right = Vector3.Cross(toCamera, a.nodeTransform.forward);
            if (right.sqrMagnitude < 1e-4f)
            {
                // Right along the ports' axis: one of them hides the other.
                return false;
            }
            right = right.normalized * (size * 0.3f);
            // From the ports outward: a ray does not see the collider it starts in, and the camera may end up in a hull.
            Vector3 from = a.nodeTransform.position;
            for (int side = -1; side <= 1; side++)
            {
                foreach (RaycastHit hit in Physics.RaycastAll(from + right * side, toCamera, near, SightMask,
                    QueryTriggerInteraction.Ignore))
                {
                    Part p = hit.collider.GetComponentInParent<Part>();
                    if (p == null || (p != a.part && p != b.part) || hit.distance > size)
                    {
                        return false;
                    }
                }
            }
            return true;
        }

        private static float Largest(Vector3 v)
        {
            return Mathf.Max(v.x, Mathf.Max(v.y, v.z));
        }

        /// <summary>Forgets the glide and the port: the camera stays as it is. No part is kept, which would keep its
        /// scene in memory.</summary>
        public static void Drop()
        {
            gliding = false;
            closePort = null;
            closeNode = null;
            releaseIn = -1f;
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
