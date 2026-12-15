# Construction Snap

Part of [No More Workarounds](../../../README.md#construction-eva-construction-and-the-ground-anchor): Breaking
Ground's EVA Construction Mode, and snapping. Why a part jumps the moment a handle of its gizmo is clicked, how this
fix keeps it in place, how that is checked.

> **With snapping on, a part jumps or turns the moment you click a handle of the gizmo in Absolute mode, before any
> drag.** It is rounded against a grid nothing on screen shows: the axes of the game's world, not those of the vessel
> the arrows of the gizmo follow.

![On stock, snapping on, a handle of the gizmo of a part clicked in Absolute mode: the part jumps before any drag](imgs/snap-jump.gif)

## Why it matters

Snapping is what makes parts easy to line up in the editors: place a part roughly, click a handle of its gizmo in
Absolute mode, and it falls onto the grid, square with the vessel and with the parts already on it. In EVA Construction
Mode, the same click sends the part elsewhere: it shifts by up to 10 cm on each axis, or turns by up to 7.5° about each
axis, the ones not dragged included, before the mouse has moved. A part that was square with its neighbours no longer
is, and dragging it back where it was is a matter of luck, the steps of the drag starting from where it jumped.

On the arm of [Checked](#checked), a decoupler square on the end of its tank ends 71 mm off the axis of the tank after
one click of the Move gizmo, and tilted by 3.19° after one click of the Rotate gizmo.

## The culprit

The gizmos have two modes: *Local*, which follows the part itself, and *Absolute*. In the editors, *Absolute* follows
the axes of the hangar; in flight, the game makes it follow the root part of the vessel, so that it stays meaningful
in orbit as on the ground. But the snapping was left as the editors have it: at the first click on a handle in
*Absolute* mode, it rounds the part against the axes of Unity's world.

```csharp
// GizmoRotate.SnapToGrid (KSP 1.12), at the first click on a handle in Absolute mode, snapping on
Vector3 e = host.transform.rotation.eulerAngles;   // against the axes of the world
host.transform.rotation = Quaternion.Euler(Round(e.x / SnapDegrees) * SnapDegrees, …);

// GizmoOffset.SnapToGrid: the same for the offset of the part from its parent, against the axes of the world
Vector3 offset = host.position - host.parent.position;
host.position = host.parent.position + new Vector3(Round(offset.x / SnapInterval) * SnapInterval, …);
```

In the editors, those axes are the hangar's, the ones the gizmo shows. In flight, they are none the player sees: they
turn with the planet, and have nothing to do with the vessel. The part is rounded against an invisible grid, and
jumps by up to half a step on every axis (0.1 m, 7.5°). In *Local* mode, snapping only rounds the step of a drag, and
the part does not jump.

## The fix

The fix keeps *Absolute* as the game has it, the frame of the root part, and makes the snapping round in that frame,
as the editors do in theirs. It rounds the part against the vessel **as it was built**: the poses the save keeps for
the parts, relative to the root part, without the bend that gravity and the ground give a vessel in flight. It takes
the pose the part would have in the save, from its parent's and from how it lies against its parent on screen, rounds
the offset from its parent (0.2 m steps) and its rotation (15° steps) there, then puts the part at that pose against
its parent.

A part already on the grid of the design does not move, however much the vessel bends: two parts lined up in the
editor stay lined up. A part off the grid falls onto it, as in the editor. The arrows of the gizmo still follow the
root part as it is in flight: on a vessel that bends, they lean from the grid by as much as it bends where the part
is, and a drag along them goes off the grid by as much (5.6 mm for a 0.2 m step at the end of the arm of Checked);
the next click puts the part back on it.

The editors, and a part without a parent, keep the snapping of the game.

## Checked

Measured on stock, then with this mod as installed, in an install with KSP Community Fixes, on a cantilevered arm on
the launch pad: a TD-12 decoupler at its end, snapping on, a handle of its gizmo clicked in Absolute mode without any
drag.

- **A click on a handle in Absolute mode**: on stock, the Move click sends the decoupler 71 mm off the axis of its
  tank, and the Rotate click tilts it by 3.19°. With this mod, the Move click puts it on the grid of the design, along
  the axis of the tank, 1.0000 m from the tank's origin instead of 1.0317 m, and a second click leaves it there; the
  Rotate click leaves it as it is.

  **→ Full chapter: [Checking the snapping: a click on a handle in Absolute mode](checking/click.md)**

The saves, the scripts and the `KSP.log` of every session are in
[the runs of Construction Snap](../../../ksp-auto-tests/construction/construction-snap/README.md).

## Settings

It only acts in EVA Construction Mode, with snapping on, in Absolute mode.

Its `ConstructionSnap` node in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, read once, when
KSP starts:

```
// With snapping on, keeps a part from jumping the moment a handle of the gizmo is clicked in Absolute mode, in flight.
// On stock, the part is rounded against the axes of the game's world, which nothing on screen shows: it turns or
// shifts at once, before any drag, by up to half a step on every axis. This rounds it against its vessel as it was
// built, as the editors do: a part already on that grid does not move, however much the vessel bends.
// At Debug, one line per part snapped: how far it moved or turned.
ConstructionSnap
{
    enabled = true
    logLevel = Info
}
```

At `Debug`, the fix writes a line for each part it snaps: its offset from its parent or its rotation, before and after,
and how far it moved or turned.

## Work in progress

What is still to check: why it is a question, what is already known, and the test planned to answer it.

**Two parts lined up in the editor, on different parents: planned — read in the code.** The case the fix is for: a
part at the end of a sagging arm, lined up in the editor with a part elsewhere on the vessel, and clicked in flight.
Its pose in the design being on the grid, it should not move. Played so far on a part stacked on its parent only;
the test: a part surface-attached on the grid in the editor, at the end of the same arm.
