# Docking Snap Fix

[← No More Workarounds: Docking](../../../README.md#docking)

> **When two vessels dock, KSP snaps one of them into line with the other at once.** A large vessel resting on the
> ground, a base on its anchor docked by a robotic arm for instance, swings around its root: its far end goes into the
> ground and explodes. This fix docks the two vessels where they stand, then closes the gap between the ports
> slowly, by itself or when you ask, while the physics moves what can move.

## Why it matters

Two ports dock as soon as they come close enough and nearly in line: a few centimetres apart, a few degrees off. The
game then closes that gap in one go, by moving a whole vessel, and the smaller the gap it lets you dock with, the
harder docking gets:

- **A small angle at the ports is a large move at the far end of a vessel.** A few degrees turned around the root of a
  vessel tens of metres long moves its far end by a metre or more, into the ground for a vessel standing on it.
- **A vessel resting on the ground is not in the shape it was built in.** The game puts the moved vessel back in its
  built shape before docking it: the bend of a robotic arm or of landing legs under the weight goes away in the same
  instant.
- **An anchored part does not follow.** A part held to the ground by the game is moved with its vessel, then pulled
  back to its place at the next physics step, torn from the rest of the vessel.

## The culprit

`Vessel.GetDominantVessel` keeps the vessel of the highest type in place (a base before a lander, a lander before a
rover), then the heavier one. `ModuleDockingNode.DockToVessel` puts it back in its built shape, then turns the other
vessel around its root by the angle between the ports, and moves it so that the ports touch:

```csharp
// ModuleDockingNode.DockToVessel (KSP 1.12)
node.vessel.SetRotation(node.vessel.transform.rotation);
base.vessel.SetRotation(Quaternion.FromToRotation(nodeTransform.forward, -node.nodeTransform.forward) * base.vessel.transform.rotation);
base.vessel.SetPosition(base.vessel.transform.position - (nodeTransform.position - node.nodeTransform.position), usePristineCoords: true);
base.vessel.IgnoreGForces(10);
part.Couple(node.part);
```

`Part.Couple` then builds the joint between the ports on these poses. When the moved vessel is the base, the game
moves the base.

## The fix

- **Docking in place.** Around `ModuleDockingNode.DockToVessel`, the fix places the two vessels on their geometry with
  the ports at the gap the capture left, lets `Part.Couple` build the joints there (the game's own snap, its
  `Vessel.SetRotation` and `Vessel.SetPosition`, skipped), then puts every part back where it stood. Nothing moves; the
  joint between the ports is born at rest on the gap, and the vessel's geometry keeps it, so that a saved and loaded
  vessel comes back as it was.
- **Aligning the ports, by themselves or not.** Every docking port has an **Alignment** setting, in the editor and in
  flight: **Auto** by default, or **Manual**. Two ports both on *Auto* align by themselves once docked, as soon as the
  capture has settled (3 seconds at most); if either is on *Manual*, they wait for you. The setting is read at the
  docking: two ports loaded from a save docked but not aligned wait for you too.
- **How it goes.** Until they are aligned, both ports are highlighted in yellow and show an **Align ports** switch, like
  the release valve's, that starts and stops the alignment, and how well they stand in line, **Ports aligned**. Their
  **Alignment speed** (10 % per second by default) is always shown; the slower of the two counts. The alignment is
  read on the ports as they stand: 0 % at the edge of what two ports capture (the tolerances of their part:
  6 cm apart, or their axes 3.6° off, by default), whichever is the worse, 100 % against each other; a good capture
  starts high, 80 % say, and has less to close. While the switch is on, the rest of the joint between the ports, and the
  geometry with it, moves from the gap the capture left to ports against each other, one way only, at the speed set: the
  joints pull the vessels after it, what can move (an arm, suspensions) moves, and the alignment shown rises as the
  ports come together. At 100 %, the docking is the game's own, and the autostruts are built again on the aligned ports.
- **Two vessels docked by several pairs of ports at once align by all of them.** The game joins two vessels by one pair;
  each other pair gets a joint of its own, born where its ports stood, which would hold the vessels there. Their rest
  moves along with the first pair's, to where the vessels' built shape puts them, and one vessel turns around the first
  pair's axis, so that the others meet too: a docking lines up the axes of two ports and leaves the roll as it is, so that on
  stock two vessels slightly rolled touch by one pair only. Ports built to face each other end against each other. Ports that were not stay as far apart as they were built, as on stock, and the screen tells so:
  pulling them together would bend the vessels. When the first pair is undocked, the game hands the vessels over to another
  one, which docks in place and aligns in turn.
- **Autostruts stay on their side of the ports until they are aligned.** Once docked, the two vessels are one, and an
  autostrut to the heaviest part or to the root could go across the ports: born on the gap the capture left, it would
  hold the two vessels apart, the alignment would stall, and the vessel would jump at 100 % when the game builds it
  again. Until the ports are aligned, a part whose autostrut would go across them gets the one it had before the
  docking instead: the heaviest part of its side, its former root, or its farthest grandparent on its side. Each
  vessel stays as stiff as it was before the docking; at 100 %, these parts take the game's own autostruts again.
- **The screen tells how it goes**, on one line at the top left: how well the ports are aligned, then that the docking is
  complete, or, in orange, why the alignment stopped and how far apart the ports still are. It stops, rather than tear
  the joints, when the vessels cannot follow, and when something holds the ports more than 5 mm or 0.5° apart at the end.
  The ports then stay docked as they are, and **Align ports** tries again.
- **Nothing goes through ports not aligned yet.** The resource transfer buttons are hidden between parts on either side
  of them, and a crew transfer does not offer the parts on the other side.
- **The camera looks at the ports.** On stock, the docking sets the camera on the merged vessel, with the view angles
  saved with it and backed away to fit it, then glides to its centre of mass, far from the ports; a part the camera
  was aimed at (**Aim Camera**) is forgotten. With the fix, the view stays as it was, and glides from where it looked
  to a port, as **Aim Camera** would; **Reset Camera**, in that port's window, goes back to the vessel. The port is
  the one on the side of the part the vessel is controlled from: when the ports undock, the game keeps that side
  active, and the camera stays on it. A part the camera was aimed at stays aimed at.
  When the ports align by themselves, the camera also closes in on them, and turns to the closest angle that shows them
  if a hull hides them; once they are aligned, it goes back to the vessel's centre of mass, as after a stock docking, at
  the angles you had. If you have turned it or zoomed in the meantime, or if the alignment stops, it stays on the
  ports; aim it elsewhere, and it is yours.
- Undocking at any point is the game's own undocking.

## Checked

Measured on stock, and with this mod as installed, in an install with
[KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes): KSP 1.12.5 with Harmony, ModuleManager,
KSP Community Fixes 1.41.1, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the
protocol, by a script.

- **Autostruts across the ports**: a lander docks to a station around the Mun, its parts' autostruts set to the heaviest
  part, to the root, then to the grandparent. On stock, the game snaps the ports together, and 10, 10 and 2 of the
  lander's parts take an autostrut to the station. With this mod, docked in place 29 to 41 mm apart, 52 to 19 %
  aligned, none does until the ports are aligned: the lander's parts keep the autostruts they had before the docking,
  every alignment goes to its end, and the autostruts across the ports come back once the ports are aligned.

  **→ Full chapter: [Checking Docking Snap: autostruts across the ports](checking/autostruts.md)**

- **Ports that align by themselves**: the same lander left to dock, and a rover driven to a base on the runway, nothing
  touched afterwards. With this mod, docked in place 29 and 60 mm apart, the ports align by themselves, down to 0.1 mm and
  4.2 mm, while the camera closes in on them, then goes back. Played by hand, a base on landing legs on the Mun: five
  modules docked one after the other, 25 to 42 mm apart, then aligned to within 2 mm, and the base never jumps.

  **→ Full chapter: [Checking Docking Snap: ports that align by themselves](checking/auto-align.md)**

- **Several pairs of ports at once**: two modules of 19 t that face each other with two or three ports, docked on the
  runway and in orbit, their autostruts going across the ports. On stock, two modules rolled by about 1° stay docked with
  their second pair 29 mm apart. With this mod, every pair closes, to within 0.1 mm; a port built 30 mm off stays so, and the
  screen tells it.

  **→ Full chapter: [Checking Docking Snap: several pairs of ports at once](checking/several-pairs.md)**

The saves, the scripts and the readings of every session are in
[the runs of Docking Snap](../../../ksp-auto-tests/docking/docking-snap/README.md).

## Limits

- **Resources that flow on their own** (electric charge, and fuel through crossfeed) still go through ports not
  aligned yet: only the transfers the player starts are held back.
- **Two ports docked in place stay apart until aligned**, visibly so: a few centimetres and a few degrees.
- **A port docked in place on a part with several docking ports** cannot dock a second vessel in place before the first
  one is aligned: the second docking is the game's own.
- **A vessel held to the ground may not follow**: on the runway, a rover of 1.2 t with its brakes on most often stops
  the alignment 17 to 40 mm short, and **Align ports** clicked again gains a few millimetres at most; with its brakes off,
  it goes to the end.
- **Two vessels docked by several pairs of ports, the first one undocked**: as on stock, the pair left may show no *Undock*
  button, and a save and a load do not bring it back.
- **Claws and the other ways of joining two vessels** (`ModuleGrappleNode`, KAS) are left to the game.

## Work in progress

What a player would see if this fix broke something, or what it was not checked with yet, and how to try it by hand,
with the fix and without:

- **Docking in orbit**: the two vessels should dock without a jolt, and the ports align.
- **Two rovers docked on a slope, port to port with no robotic part between them**: they should dock without moving,
  then align, and stand still once aligned, with no autostrut left pulling them.
- **An unlocked robotic part next to the ports, the vessel's autostruts on**: the ports should come together smoothly
  as the alignment goes on, with no jump at 100 %. [Autostruts across the ports](checking/autostruts.md) were checked
  with no robotic part.
- **A vessel on wheels docked to a base on the ground**: it should not bounce on its wheels at the docking.
- **A transfer of resources or of a Kerbal between the two docked vessels**: refused until the ports are aligned,
  allowed after.
- **Saving and loading** during the alignment and after it: the vessels should come back where they stood, and the
  alignment go on from where it stopped.
- **A vessel docking to itself**, two of its ports closing a loop, at launch or later: the fix leaves it to the game,
  which already docks the ports where they stand, but the ports then show no **Align ports** switch, and the gap the
  capture left stays.

## Works best with

**Keep [Physics Easing](../../stock-workarounds/physics-easing/README.md) on.** After a docking, the game takes the weight of
the docked vessel away and brings it back over a few physics steps, to soften its snap: with nothing moved, this
only makes a vessel on wheels bounce. Physics Easing skips it.

**Keep [Landed Shape](../../off-rails/landed-shape/README.md) on for vessels on the ground.** A vessel docked in
place keeps the gap of the capture in its geometry, not the bend of its parts under their weight: without Landed
Shape, which brings a landed vessel back in the shape it was saved in, the game would load it in its built shape,
and a large vessel would jump at the next load as it does at a stock docking.

## Settings

Its `DockingSnap` node in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, read once, when
KSP starts:

```
// Docks two vessels where they stand, then closes the gap between the ports slowly, by itself or when the player asks:
// the Alignment setting every docking port gets (Docking/DockingSnap.cfg). On stock, KSP snaps one vessel
// into line with the other at once: a large vessel resting on the ground swings around its root, and its far end
// can go into the ground and explode.
// At Info, one line each time two vessels dock, and each time an alignment ends or stops; at Debug, also one line
// every 10 % of an alignment.
DockingSnap
{
    enabled = true
    logLevel = Info
}
```

At `Info`, the fix writes a line each time two vessels dock (`docked in place, nothing moved`), and each time an
alignment ends or stops. At `Debug`, it also writes a line every 10 % of an alignment.
