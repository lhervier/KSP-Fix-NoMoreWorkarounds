# A part back slightly off after a reload

Part of [No More Workarounds](../../../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Ground](../../README.md#work-in-progress): one point of the work in progress, on stock.

**Status: planned — reported by players, read in the code; nothing measured, nothing changed yet.**

## Why it is a question

Players report one more problem with EVA Construction Mode, and it has nothing to do with the ground: a part moved
or rotated by an engineer comes back **slightly moved or slightly turned** after a reload.

Reading the game's code for EVA Construction Mode (KSP 1.12) points to the stock bugs below. **None of them has
been measured in game yet**: each one is a suspicion, given with the test that should confirm or rule it out. This
fix does not fix any of them today. Each test is played in a sandbox game, on stock first, since they are about
stock behaviour, then with this mod as installed, to check that it changes nothing.

## 1. An edited part comes back slightly moved or turned after a reload

**What the player sees.** A part attached, moved or rotated in EVA Construction Mode is, after a save and
a reload, a little off from where it was left, relative to the part it is attached to. The longer and
softer the structure, the larger the error, and retouching the same part several times can make it worse.

**What the code suggests.** A save does not store the parts as they are on screen. It stores, for each
part, a pose relative to the root part (`orgPos` / `orgRot`), and a reload rebuilds the vessel from
those poses. At the end of a move or rotation, and when a part is attached, the game refreshes that pose
**for the edited part only**, from the live positions:

```csharp
// Part.UpdateOrgPosAndRot (KSP 1.12)
orgPos = newRoot.partTransform.InverseTransformPoint(partTransform.position);
orgRot = Quaternion.Inverse(newRoot.partTransform.rotation) * partTransform.rotation;
```

In flight, the joints between the root and the edited part's parent are bent by gravity and by the
ground. That bend gets written into the edited part's pose, while every other part keeps its unbent one.
On reload, the structure comes back straight and the edited part comes back offset by the bend it had at
that moment.

**Tests.**
1. *Without reloading.* On a long, flexible landed structure (girders sticking out), move or rotate a part
   at the far end, deselect it, then time-warp once (on rails) and come back. Going on rails puts every
   part back on its stored pose: if the edited part jumps relative to its parent, the suspicion is
   confirmed.
2. *Accumulation.* Same part: rotate it and bring it back to where it was (a "no-op" rotation), save,
   reload; repeat a few times. If the suspicion is right, the part drifts a little further each time.
3. *Attaching.* Attach a part at the far end of the same structure, save, reload: it should come back a
   little off its attach node.

## 2. A released part drops slightly before its joint is created

**What the player sees.** When a part is deselected after a move or rotation, it gives a small jerk
downwards, and the position it ends up in is not the one saved.

**What the code suggests.** `EVAConstructionModeEditor.ResetToPhysicalPart` gives the part a new
rigidbody, waits one frame, and only then creates its attach joint. During that frame, gravity acts on a
part that is attached to nothing. The saved pose was taken before that fall.

**Test.** Attach a heavy part at the end of a girder on a landed vessel, move it, deselect it, and watch for
a small drop; then save, reload, and compare its position with the one before the save.

## 3. Snapping in *Absolute* mode rounds against the world axes, not the vessel's

**What the player sees.** With snapping on and the gizmo in *Absolute* mode, the part turns (up to half a
snap step, on every axis, including the ones not being dragged) or shifts the moment a handle is
clicked, before any drag.

**What the code suggests.** In flight, the *Absolute* gizmo is aligned with the vessel's root part, but
`GizmoRotate.SnapToGrid` and `GizmoOffset.SnapToGrid` round the part's rotation or position against the
axes of the game world, which have nothing to do with the vessel's orientation:

```csharp
// GizmoRotate.SnapToGrid (KSP 1.12)
Vector3 eulerAngles = host.transform.rotation.eulerAngles;
host.transform.rotation = Quaternion.Euler(Mathf.Round(eulerAngles.x / SnapDegrees) * SnapDegrees, …);
```

In *Local* mode, snapping applies to the angle or distance being added, and the part does not jump.

**Test.** On a vessel that is not aligned with the world axes (any vessel landed away from the equator, or
turned), turn snapping on, set the gizmo to *Absolute*, click a handle without dragging: if the part turns or
moves, the suspicion is confirmed. Control run: the same click in *Local* mode.

## Smaller points, to check later

- **A part dragged while its parent moves** keeps its drag anchored in world space: if the vessel wobbles
  or rotates during the drag, the part's position relative to its parent drifts by as much.
- **Struts and fuel lines** (`CompoundPart`) record their target again at every move or rotation of *any*
  part of the vessel, bends included. A strut end could come back slightly off after a reload.
- **Changing tool or closing EVA Construction Mode in the middle of a drag** could leave the part where it
  was dragged on screen while the save keeps its previous pose.

## What this fix could do about it

The first bug could be worked around from here: compute the edited part's stored pose from its parent's stored
pose rather than from the live, bent structure. Nothing is decided until the tests above have been played.

