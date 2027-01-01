using System.Collections.Generic;
using System.Globalization;
using com.github.lhervier.ksp.shared;
using HarmonyLib;
using UnityEngine;

namespace com.github.lhervier.ksp.nmw.docking.dockingsnap
{
    /// <summary>
    /// The alignment of a pair of ports docked in place, on each port: added by ModuleManager to every part with a
    /// <see cref="ModuleDockingNode"/>, saved with the vessel.
    ///
    /// Every port has two settings, in the editor and in flight: whether it aligns by itself once docked, and how fast. Two
    /// ports both set to do so align once the capture has settled and the camera has come to them; else, when the player
    /// asks. Until the alignment is done, both ports are highlighted in yellow and show an "Align ports" switch, like the
    /// release valve's. While it is on, the gap between the ports shrinks at the speed the player sets, one way only:
    /// the rest of the joint between the ports, and the vessel's geometry with it, move from the gap the capture left
    /// to ports against each other, and the physics brings the vessels after it. At 100 %, the docking is the game's
    /// own. The switch turns itself off, and the screen says how far apart the ports still are, when the vessels can no
    /// longer follow or the ports do not come together. Undocking at any point is the game's own
    /// undocking.
    ///
    /// The docker's module drives the alignment; the other one shows the same state.
    /// </summary>
    public class ModuleDockingSnap : PartModule
    {
        /// <summary>Whether the ports align by themselves once docked: both ports must be set so. Read at the docking, and
        /// until the alignment begins: afterwards, only <see cref="aligning"/> stops it.</summary>
        [KSPField(isPersistant = true, guiActive = true, guiActiveEditor = true,
            guiName = Loc.Prefix + "dockingSnap_autoAlign")]
        [UI_Toggle(enabledText = Loc.Prefix + "dockingSnap_auto", disabledText = Loc.Prefix + "dockingSnap_manual",
            affectSymCounterparts = UI_Scene.Editor)]
        public bool autoAlign = true;

        /// <summary>The switch that closes the gap while on.</summary>
        [KSPField(isPersistant = true, guiActive = false, guiName = Loc.Prefix + "dockingSnap_alignPorts")]
        [UI_Toggle(enabledText = Loc.Prefix + "dockingSnap_aligning", disabledText = Loc.Prefix + "dockingSnap_stopped",
            affectSymCounterparts = UI_Scene.None)]
        public bool aligning;

        /// <summary>How fast the ports come into line, in percent of alignment (see <see cref="shownProgress"/>) per
        /// second: a capture already well aligned has less to close, and closes sooner. The slower of the two
        /// ports counts.</summary>
        [KSPField(isPersistant = true, guiActive = true, guiActiveEditor = true,
            guiName = Loc.Prefix + "dockingSnap_alignmentSpeed", guiUnits = " %/s")]
        [UI_FloatRange(minValue = 1f, maxValue = 100f, stepIncrement = 1f, affectSymCounterparts = UI_Scene.Editor)]
        public float speed = 10f;

        /// <summary>How far the alignment went, in percent of its course, from the gap the capture left to ports against
        /// each other; the gap closes along an eased curve of it (see <see cref="Aimed"/>). At 100 %, the ports may still
        /// be settling against each other. Not shown: the player sees <see cref="shownProgress"/>.</summary>
        [KSPField(isPersistant = true)]
        public float progress;

        /// <summary>How well the two ports stand in line, as they stand now (see <see cref="PortGeometry.Alignment"/>):
        /// 0 % at the edge of what the ports capture, 100 % against each other. A good capture starts high. Never shown
        /// 100 % before the docking in place has ended.</summary>
        [KSPField(guiActive = false, guiName = Loc.Prefix + "dockingSnap_alignment", guiUnits = " %",
            guiFormat = "F0")]
        public float shownProgress;

        /// <summary>Whether the port is docked in place and not aligned yet.</summary>
        [KSPField(isPersistant = true)]
        public bool active;

        /// <summary>Whether this port was the docker, whose module drives the alignment.</summary>
        [KSPField(isPersistant = true)]
        public bool driver;

        /// <summary>The persistent id of the other port's part.</summary>
        [KSPField(isPersistant = true)]
        public uint partner;

        /// <summary>The index, among the part's modules, of the docking node docked in place.</summary>
        [KSPField(isPersistant = true)]
        public int nodeIndex = -1;

        /// <summary>The gap the capture left, the docker's node in the frame of the dockee's (see <see cref="Pose.Write"/>).</summary>
        [KSPField(isPersistant = true)]
        public string gap = "";

        /// <summary>The persistent ids of the two vessels' roots before the docking, "docker,dockee": the parts with an
        /// autostrut to the root keep it on their side while the pair aligns (see <see cref="AutoStrutAnchor"/>).</summary>
        [KSPField(isPersistant = true)]
        public string formerRoots = "";

        /// <summary>The turn of the docker's side around the ports' axis that closes the other pairs of ports between the two
        /// vessels, in degrees: from <see cref="turnFrom"/> at the share <see cref="turnSince"/> of the course, to
        /// <see cref="turnTo"/> at its end. A pair alone keeps the roll of its capture.</summary>
        [KSPField(isPersistant = true)]
        public float turnFrom;

        [KSPField(isPersistant = true)]
        public float turnTo;

        [KSPField(isPersistant = true)]
        public float turnSince;

        // The vessels can no longer follow when the live gap lags this much behind the aimed one for this long.
        private const float StallDistance = 0.02f;
        private const float StallAngle = 1.5f;
        private const float StallTime = 1f;

        // Physics steps between two moves of the joint's rest.
        private const int RestEvery = 5;

        // Once the course is done, the docking ends when the ports have moved less than this from each other for this
        // long, or after this long anyway.
        private const float StillDistance = 0.0002f;
        private const float StillAngle = 0.05f;
        private const float StillTime = 0.5f;
        private const float SettleTimeout = 3f;

        // The farthest two ports at rest may stand from each other for the docking to be complete. A load on the joint
        // holds them a few millimetres apart for good: about 3 mm on the inverted Mun bench.
        private const float DockedDistance = 0.005f;
        private const float DockedAngle = 0.5f;

        // The progress on screen is posted again when it changes, and this often, before the line goes away.
        private const float MessageEvery = 1f;

        /// <summary>The driving modules of the pairs docked in place and not aligned yet, among the loaded vessels.</summary>
        private static readonly HashSet<ModuleDockingSnap> drivers = new HashSet<ModuleDockingSnap>();

        /// <summary>The autostruts a part holds; private in the game.</summary>
        private static readonly AccessTools.FieldRef<Part, List<PartJoint>> autoStrutJoints =
            AccessTools.FieldRefAccess<Part, List<PartJoint>>("autoStrutJoints");

        private float lagTime;
        private float settleTime;
        private float stillTime;
        private Pose stillGap;
        private int steps;
        private int loggedTenth;
        // Docked, and about to align by itself. Not saved: a pair loaded in this state waits for the player.
        private bool waiting;
        private string postedKey;
        private float postedProgress;
        private float postedAt;

        /// <summary>The parts given an anchor on their side of the ports while this pair aligns: cycled once it is
        /// aligned, back to the game's anchors.</summary>
        private readonly HashSet<Part> replaced = new HashSet<Part>();

        /// <summary>The driving modules of the pairs docked in place and not aligned yet, among the loaded vessels.</summary>
        internal static IEnumerable<ModuleDockingSnap> Drivers => drivers;

        /// <summary>The other pairs of ports that dock the same two vessels; kept by the driving module.</summary>
        private readonly LoopPorts loops = new LoopPorts();

        /// <summary>The docking node docked in place, or null.</summary>
        internal ModuleDockingNode Node
        {
            get
            {
                if (nodeIndex >= 0 && nodeIndex < part.Modules.Count)
                {
                    return part.Modules[nodeIndex] as ModuleDockingNode;
                }
                return null;
            }
        }

        /// <summary>
        /// Whether two parts of this pair's vessel stand on either side of its ports: a resource or a Kerbal would go
        /// through the ports from one to the other. False when the pair is no longer docked.
        /// </summary>
        internal bool Separates(Part a, Part b)
        {
            if (!active || a == null || b == null || a.vessel != vessel || b.vessel != vessel ||
                !TryPartner(out ModuleDockingSnap other))
            {
                return false;
            }
            // The side that hangs from the other port's side in the hierarchy.
            Part child = part.parent == other.part ? part : other.part;
            return PortGeometry.HangsFrom(a, child) != PortGeometry.HangsFrom(b, child);
        }

        /// <summary>Whether two parts stand on the same side of this pair's ports; true when the pair is no longer
        /// docked.</summary>
        internal bool SameSide(Part a, Part b)
        {
            if (!TryPartner(out ModuleDockingSnap other))
            {
                return true;
            }
            Part child = part.parent == other.part ? part : other.part;
            return PortGeometry.HangsFrom(a, child) == PortGeometry.HangsFrom(b, child);
        }

        /// <summary>The persistent ids of the two vessels' roots before the docking; none for a pair saved by an older
        /// version.</summary>
        internal IEnumerable<uint> FormerRoots()
        {
            foreach (string s in (formerRoots ?? "").Split(','))
            {
                if (uint.TryParse(s.Trim(), NumberStyles.Integer, CultureInfo.InvariantCulture, out uint id))
                {
                    yield return id;
                }
            }
        }

        /// <summary>Notes a part given an anchor on its side of this pair's ports, to be cycled once the pair is
        /// aligned.</summary>
        internal void Replaced(Part p)
        {
            replaced.Add(p);
        }

        public override void OnStart(StartState state)
        {
            base.OnStart(state);
            Fields[nameof(aligning)].OnValueModified += _ => SetAligning(aligning);
            Fields[nameof(speed)].OnValueModified += _ =>
            {
                if (TryPartner(out ModuleDockingSnap other))
                {
                    other.speed = speed;
                }
            };
            Show();
            if (active && HighLogic.LoadedSceneIsFlight)
            {
                Log.Debug(string.Format(CultureInfo.InvariantCulture,
                    "{0} ({1}) loaded docked in place, {2:F0} % of its alignment course done",
                    part.partInfo.title, part.persistentId, progress));
            }
        }

        private void OnDestroy()
        {
            drivers.Remove(this);
        }

        /// <summary>Makes this port one of a pair just docked in place, <paramref name="g"/> apart, aligned at 0 %.</summary>
        internal void Begin(ModuleDockingNode own, ModuleDockingSnap other, ModuleDockingNode otherNode, Pose g, bool isDriver,
            string roots)
        {
            active = true;
            formerRoots = roots;
            replaced.Clear();
            loops.Clear();
            driver = isDriver;
            partner = other.part.persistentId;
            nodeIndex = part.Modules.IndexOf(own);
            gap = g.Write();
            progress = 0f;
            turnFrom = 0f;
            turnTo = 0f;
            turnSince = 0f;
            shownProgress = Shown(PortGeometry.Alignment(g, own, otherNode));
            aligning = false;
            lagTime = 0f;
            settleTime = 0f;
            steps = 0;
            loggedTenth = 0;
            waiting = false;
            postedKey = null;
            Show();
        }

        /// <summary>Lets the pair just docked, this port driving it, align by itself once the capture has settled, when
        /// both ports are set to. Returns whether it will.</summary>
        internal bool AlignSoon(ModuleDockingSnap other)
        {
            waiting = autoAlign && other.autoAlign;
            return waiting;
        }

        [KSPAction(Loc.Prefix + "dockingSnap_startAligning")]
        public void StartAligningAction(KSPActionParam param)
        {
            SetAligning(true);
        }

        [KSPAction(Loc.Prefix + "dockingSnap_stopAligning")]
        public void StopAligningAction(KSPActionParam param)
        {
            SetAligning(false);
        }

        [KSPAction(Loc.Prefix + "dockingSnap_toggleAligning")]
        public void ToggleAligningAction(KSPActionParam param)
        {
            SetAligning(!aligning);
        }

        /// <summary>Sets the switch on this port and on its partner, which show and drive one state.</summary>
        private void SetAligning(bool on)
        {
            if (!active)
            {
                aligning = false;
                return;
            }
            Restart(on);
            if (TryPartner(out ModuleDockingSnap other))
            {
                other.Restart(on);
                if (on && HighLogic.LoadedSceneIsFlight)
                {
                    // Autostruts across the ports built before this pair could keep them on their side (an older version,
                    // a vessel loaded before the pair registered): built again, they go to their side.
                    ModuleDockingSnap d = driver ? this : other;
                    int cycled = d.CycleAutoStrutsAcross(driver ? other : this, null);
                    if (cycled > 0)
                    {
                        Log.Info($"{vessel.GetDisplayName()}: {cycled} part(s) with an autostrut across the ports " +
                            "aligning cycled, to their side");
                    }
                }
            }
        }

        /// <summary>This port's own part of <see cref="SetAligning"/>.</summary>
        private void Restart(bool on)
        {
            aligning = on;
            waiting = false;
            lagTime = 0f;
            settleTime = 0f;
        }

        /// <summary>Shows the fields and the yellow highlight while the port is docked in place, and registers the
        /// driving module; hides and unregisters them otherwise.</summary>
        private void Show()
        {
            Fields[nameof(aligning)].guiActive = active;
            Fields[nameof(shownProgress)].guiActive = active;
            Actions[nameof(StartAligningAction)].active = active;
            Actions[nameof(StopAligningAction)].active = active;
            Actions[nameof(ToggleAligningAction)].active = active;
            if (active && driver)
            {
                drivers.Add(this);
            }
            else
            {
                drivers.Remove(this);
            }
            if (!HighLogic.LoadedSceneIsFlight)
            {
                return;
            }
            if (active)
            {
                part.SetHighlightType(Part.HighlightType.AlwaysOn);
                part.SetHighlightColor(Color.yellow);
            }
            else if (part.highlightType == Part.HighlightType.AlwaysOn && part.highlightColor == Color.yellow)
            {
                part.SetHighlightDefault();
            }
        }

        /// <summary>Ends the docking in place of this port: aligned, or no longer docked.</summary>
        private void End()
        {
            active = false;
            aligning = false;
            waiting = false;
            gap = "";
            formerRoots = "";
            replaced.Clear();
            loops.Clear();
            nodeIndex = -1;
            Show();
        }

        /// <summary>The partner port's module, when the two ports are still docked to each other.</summary>
        private bool TryPartner(out ModuleDockingSnap other)
        {
            other = null;
            if (!FlightGlobals.PersistentLoadedPartIds.TryGetValue(partner, out Part q) || q == null)
            {
                return false;
            }
            if (part.parent != q && q.parent != part)
            {
                return false;
            }
            other = q.FindModuleImplementing<ModuleDockingSnap>();
            return other != null && other.active;
        }

        private void FixedUpdate()
        {
            if (!HighLogic.LoadedSceneIsFlight || !active || vessel == null || vessel.packed)
            {
                return;
            }
            if (!TryPartner(out ModuleDockingSnap other))
            {
                Log.Info($"{part.partInfo.title} ({part.persistentId}) no longer docked to its partner, alignment dropped " +
                    $"at {progress:F0} % of its course");
                End();
                return;
            }
            // Other uses of the highlight (the mouse, a selection) may have changed it.
            if (part.highlightType != Part.HighlightType.AlwaysOn)
            {
                Show();
            }
            if (!driver)
            {
                return;
            }
            ModuleDockingNode dn = Node;
            ModuleDockingNode en = other.Node;
            if (dn != null && en != null)
            {
                // The alignment shown follows the ports as they stand, whatever moves them.
                shownProgress = Shown(PortGeometry.Alignment(PortGeometry.LiveGap(dn, en), dn, en));
                other.shownProgress = shownProgress;
            }
            if (++steps % RestEvery == 0)
            {
                FindLoops(other, dn, en);
            }
            if (waiting && dn != null && en != null)
            {
                Wait(other, PortGeometry.LiveGap(dn, en));
            }
            if (!aligning)
            {
                return;
            }
            if (dn == null || en == null || !Pose.TryRead(gap, out Pose g0))
            {
                Log.Error($"{part.partInfo.title} ({part.persistentId}): docking node or gap lost, alignment dropped");
                other.End();
                End();
                return;
            }
            Step(other, dn, en, g0);
        }

        /// <summary>Looks for other pairs of ports docked between the two vessels; with a new one, aims at the turn that
        /// closes them all, from the one reached so far.</summary>
        private void FindLoops(ModuleDockingSnap other, ModuleDockingNode dn, ModuleDockingNode en)
        {
            Part child = part.parent == other.part ? part : other.part;
            float course = progress / 100f;
            if (!loops.Refresh(child, course) || course >= 1f || dn == null || en == null ||
                !Pose.TryRead(gap, out Pose g0) ||
                !loops.Turn(dn, en, child, PortGeometry.Closed(g0), out float turn) || Mathf.Abs(turn - turnTo) < 0.001f)
            {
                return;
            }
            turnFrom = TurnAt(course);
            turnSince = course;
            turnTo = turn;
            Log.Info(string.Format(CultureInfo.InvariantCulture,
                "{0}: turned by {1:F2} degree(s) around the ports on the way, for the other pair(s) to meet",
                vessel.GetDisplayName(), turn));
        }

        /// <summary>The turn aimed at a share <paramref name="t"/> of the course (see <see cref="turnTo"/>).</summary>
        private float TurnAt(float t)
        {
            float s = turnSince < 1f ? Mathf.Clamp01((t - turnSince) / (1f - turnSince)) : 1f;
            return Mathf.Lerp(turnFrom, turnTo, s * s * (3f - 2f * s));
        }

        /// <summary>Waits for the ports to be still after the capture, or for a while however they move, and for the
        /// camera to be on them, then turns the switch on. A port set to manual meanwhile ends the wait.</summary>
        private void Wait(ModuleDockingSnap other, Pose liveGap)
        {
            if (!autoAlign || !other.autoAlign)
            {
                waiting = false;
                return;
            }
            PostProgress("dockingSnap_msgWaiting");
            bool settled = Settled(liveGap);
            if (vessel == FlightGlobals.ActiveVessel && !DockingCamera.Arrived)
            {
                return;
            }
            if (settled || settleTime >= SettleTimeout)
            {
                Log.Info(string.Format(CultureInfo.InvariantCulture, "{0}: alignment started by itself, {1:F2} s after " +
                    "the docking{2}", vessel.GetDisplayName(), settleTime, settled ? "" : ", the ports still moving"));
                SetAligning(true);
            }
        }

        /// <summary>Tells the player how far the alignment is, without posting the same line at every step.</summary>
        private void PostProgress(string key)
        {
            if (key == postedKey && shownProgress == postedProgress && Time.unscaledTime < postedAt + MessageEvery)
            {
                return;
            }
            postedKey = key;
            postedProgress = shownProgress;
            postedAt = Time.unscaledTime;
            AlignmentMessage.Progress(vessel, key, shownProgress.ToString("F0"));
        }

        /// <summary>Turns the switch off and tells the player how far apart the ports still are.</summary>
        private void Fail(string key, Pose liveGap, Pose closed)
        {
            SetAligning(false);
            postedKey = null;
            AlignmentMessage.Error(vessel, key, shownProgress.ToString("F0"),
                (liveGap.Pos.magnitude * 1000f).ToString("F0"), Pose.Angle(liveGap.Rot, closed.Rot).ToString("F1"));
        }

        /// <summary>Moves the alignment one physics step on, stopping it when the vessels can no longer follow; once its
        /// course is done, ends the docking in place when the ports are settled against each other.</summary>
        private void Step(ModuleDockingSnap other, ModuleDockingNode dn, ModuleDockingNode en, Pose g0)
        {
            // Ports against each other, and turned for the other pairs to meet.
            Pose closed = Aimed(g0, 1f);
            Pose liveGap = PortGeometry.LiveGap(dn, en);
            PostProgress("dockingSnap_msgAligning");
            float before = progress / 100f;
            if (before >= 1f)
            {
                Settle(other, liveGap, closed);
                return;
            }
            // The speed is in percent of alignment per second: the course, from the alignment of the capture to 100 %,
            // takes (100 - that alignment) / speed seconds. At least 1 % left, so that a capture all but perfect
            // still takes a few steps.
            // With several pairs, the one that had the most left counts.
            float left = Mathf.Max(1f, Mathf.Max(100f - PortGeometry.Alignment(g0, dn, en), loops.Left()));
            float now = Mathf.Min(1f, before + Mathf.Min(speed, other.speed) / left * TimeWarp.fixedDeltaTime);
            Pose aimed = Aimed(g0, now);

            // The live gap lagging behind the one aimed at so far: the vessels cannot follow, the switch goes off
            // instead of tearing the joints.
            Pose lastAimed = Aimed(g0, before);
            float lagDistance = (liveGap.Pos - lastAimed.Pos).magnitude;
            float lagAngle = Pose.Angle(liveGap.Rot, lastAimed.Rot);
            lagTime = lagDistance > StallDistance || lagAngle > StallAngle ? lagTime + TimeWarp.fixedDeltaTime : 0f;
            if (lagTime > StallTime)
            {
                Fail("dockingSnap_msgCannotFollow", liveGap, closed);
                Log.Info(string.Format(CultureInfo.InvariantCulture,
                    "{0}: alignment stopped at {1:F0} % aligned ({2:F1} % of its course), the ports {3:F1} mm and " +
                    "{4:F2} degree(s) off the aimed gap", vessel.GetDisplayName(), shownProgress, progress,
                    lagDistance * 1000f, lagAngle));
                return;
            }

            // The joint's rest moves every few steps only, and at the end of the course.
            if (steps % RestEvery != 0 && now < 1f)
            {
                SetProgress(other, now);
                return;
            }
            if (!PortGeometry.SetJointRest(dn, en, aimed))
            {
                Fail("dockingSnap_msgNoJoint", liveGap, closed);
                Log.Warning($"{vessel.GetDisplayName()}: alignment stopped at {progress:F1} % of its course, joint " +
                    "between the ports missing or pose not a number");
                return;
            }
            PortGeometry.SetGeometry(dn, en, aimed);
            loops.Follow(now);
            // The progress moves at every step, the joint's rest every few steps only: logged at the first move of the
            // rest in each tenth.
            if (Log.IsDebugEnabled && Mathf.FloorToInt(now * 10f) > loggedTenth)
            {
                loggedTenth = Mathf.FloorToInt(now * 10f);
                Log.Debug(string.Format(CultureInfo.InvariantCulture,
                    "{0}: course {1:F0} %, {2:F0} % aligned, ports {3:F1} mm and {4:F2} degree(s) off the aimed gap",
                    vessel.GetDisplayName(), now * 100f, shownProgress, lagDistance * 1000f, lagAngle));
            }
            SetProgress(other, now);
            settleTime = 0f;
        }

        /// <summary>
        /// The gap aimed at a share <paramref name="t"/> of the alignment's course, from the gap the capture left to the
        /// closed one, along an eased curve: the ports start and stop at rest. With other pairs of ports, turned on the
        /// way around the axis of the dockee's (see <see cref="turnTo"/>).
        /// </summary>
        private Pose Aimed(Pose g0, float t)
        {
            // Smoothstep: the joint's rest neither starts nor stops dead, the vessels are never kicked.
            t = Mathf.Clamp01(t);
            Pose aimed = Pose.Lerp(g0, PortGeometry.Closed(g0), t * t * (3f - 2f * t));
            aimed.Rot = Quaternion.AngleAxis(TurnAt(t), Vector3.forward) * aimed.Rot;
            return aimed.Normalized();
        }

        /// <summary>Whether the ports have been still for a while: their gap is measured against the one of their last
        /// move, and the stillness counted from it. To be called at every step, <see cref="settleTime"/> at zero before
        /// the first one.</summary>
        private bool Settled(Pose liveGap)
        {
            if (settleTime == 0f || (liveGap.Pos - stillGap.Pos).magnitude > StillDistance ||
                Pose.Angle(liveGap.Rot, stillGap.Rot) > StillAngle)
            {
                stillGap = liveGap;
                stillTime = 0f;
            }
            else
            {
                stillTime += TimeWarp.fixedDeltaTime;
            }
            settleTime += TimeWarp.fixedDeltaTime;
            return stillTime >= StillTime;
        }

        /// <summary>Waits, the alignment's course done, for the ports to settle, or for a while however they move, then
        /// ends the docking in place if they stand against each other, or stops the alignment.</summary>
        private void Settle(ModuleDockingSnap other, Pose liveGap, Pose closed)
        {
            float distance = liveGap.Pos.magnitude;
            float angle = Pose.Angle(liveGap.Rot, closed.Rot);
            bool settled = Settled(liveGap);
            if (!settled && settleTime < SettleTimeout)
            {
                return;
            }
            if (distance > DockedDistance || angle > DockedAngle)
            {
                // A strut or a Kerbal's rope between the two vessels, or the ground under them, for one.
                Fail("dockingSnap_msgHeldApart", liveGap, closed);
                Log.Info(string.Format(CultureInfo.InvariantCulture, "{0}: alignment stopped at the end of its course, " +
                    "the ports held {1:F1} mm and {2:F2} degree(s) from the docked pose", vessel.GetDisplayName(),
                    distance * 1000f, angle));
                return;
            }
            loops.Widest(out float widest, out float widestAngle);
            bool allMeet = widest <= DockedDistance && widestAngle <= DockedAngle;
            string others = !loops.Any ? "" : string.Format(CultureInfo.InvariantCulture,
                "; the other pair(s) within {0:F1} mm and {1:F2} degree(s)", widest * 1000f, widestAngle);
            HashSet<Part> sided = new HashSet<Part>(replaced);
            sided.UnionWith(other.replaced);
            other.End();
            End();
            int cycled = CycleAutoStrutsAcross(other, sided);
            if (allMeet)
            {
                AlignmentMessage.Done(vessel, "dockingSnap_msgComplete");
            }
            else
            {
                AlignmentMessage.Error(vessel, "dockingSnap_msgNotAllMeet", (widest * 1000f).ToString("F0"),
                    widestAngle.ToString("F1"));
            }
            DockingCamera.Release(part, other.part);
            Log.Info(string.Format(CultureInfo.InvariantCulture, "{0}: ports aligned{1} after {2:F2} s, {3:F1} mm and " +
                "{4:F2} degree(s) from the docked pose, {5} part(s) with autostruts across the ports cycled{6}",
                vessel.GetDisplayName(), settled ? "" : " (not settled)", settleTime, distance * 1000f, angle, cycled, others));
        }

        /// <summary>
        /// Builds again the autostruts that go across this pair's ports, and those of the parts in
        /// <paramref name="sided"/>, kept on their side while the pair aligned, on the ports as they stand now. The other
        /// autostruts of the vessel are left alone. Returns the number of parts whose autostruts were cycled.
        /// </summary>
        private int CycleAutoStrutsAcross(ModuleDockingSnap other, HashSet<Part> sided)
        {
            // Cycling every autostrut of the vessel (Vessel.CycleAllAutoStrut) lets the whole vessel go for a physics
            // step before the coroutine builds them again: the structure sags and jerks. Only the parts holding an
            // autostrut whose two ends stand on either side of the ports are cycled.
            Part child = part.parent == other.part ? part : other.part;
            int cycled = 0;
            foreach (Part p in vessel.parts)
            {
                if (sided != null && sided.Contains(p))
                {
                    p.CycleAutoStrut();
                    cycled++;
                    continue;
                }
                List<PartJoint> joints = autoStrutJoints(p);
                if (joints == null)
                {
                    continue;
                }
                foreach (PartJoint j in joints)
                {
                    if (j != null && j.Host != null && j.Target != null &&
                        PortGeometry.HangsFrom(j.Host, child) != PortGeometry.HangsFrom(j.Target, child))
                    {
                        p.CycleAutoStrut();
                        cycled++;
                        break;
                    }
                }
            }
            return cycled;
        }

        private void SetProgress(ModuleDockingSnap other, float share)
        {
            progress = share * 100f;
            other.progress = progress;
        }

        /// <summary>The alignment to show the player: 100 % only once the docking in place has ended.</summary>
        private static float Shown(float alignment)
        {
            // Floored, as the field shows no decimals: 99.6 would read 100.
            return Mathf.Min(99f, Mathf.Floor(alignment));
        }
    }
}
