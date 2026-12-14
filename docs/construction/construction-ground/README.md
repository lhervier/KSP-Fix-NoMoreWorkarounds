# Construction Ground

Part of [No More Workarounds](../../../README.md#construction-eva-construction-and-the-ground-anchor): Breaking
Ground's EVA Construction Mode, and a part moved into the ground. Why nothing in the game stops it, how this fix does,
how that is checked, and what is still to check.

> **Nothing stops an engineer from moving a part into the ground.** The game accepts it as a valid placement, and
> the damage only shows at the next load, when KSP puts the vessel back above the surface.

## Why it matters

A base on Minmus, built in EVA Construction Mode, saved and loaded again:

1. An engineer deploys a Stamp-O-Tron ground anchor, the root of the future structure.

   ![A ground anchor deployed on the ground](imgs/00-Ground-Anchor.jpg)

2. Three truss segments are attached to it, one after the other.

   ![First truss segment attached to the anchor](imgs/10-First-Part.jpg)
   ![Second truss segment attached](imgs/20-Second-Part.jpg)
   ![Third truss segment attached](imgs/30-Third-Part.jpg)

3. The last one is picked up again, rotated and moved with the gizmos of the Rotate and Move tools.

   ![The segment is rotated and moved with the gizmo](imgs/40-Rotate-And-Place.jpg)

4. Nothing stops it from sinking into the surface: it is left there, half buried.

   ![The segment is moved into the ground](imgs/50-Move-Into-The-Ground.jpg)

5. Saved and loaded again, the structure is no longer the one built. With
   [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the buried segment is out of the
   ground, but the whole structure was bent to get it out: the trusses are twisted and splayed apart.

   ![After reload, with KSP Community Fixes: the structure is distorted](imgs/60-Save-And-Reload-KSPCommunityFixes.jpg)

   Without it, the structure keeps its shape, but KSP raises all of it until no part is underground, the anchor
   included: the anchor, riveted to the surface, now floats in mid-air, and the structure hangs several metres
   above Minmus.

   ![After reload, without KSP Community Fixes: the whole structure floats above the ground](imgs/60-Save-And-Reload-Stock.jpg)

## The culprit

The gizmos of the Move and Rotate tools move a part wherever they are dragged: nothing tests the part against the
ground. Only a part held from the Place tool is tested: the game refuses to drop or attach it while it touches the
ground or a kerbal (it turns red).

## The fix

The fix makes the placement impossible in the first place, rather than repairing the vessel at the next load: the
part refuses to go below the surface, and the reloaded structure is the one that was built.

While EVA Construction Mode is on, it watches every part moved or rotated with the gizmos of the Move and Rotate
tools and **truncates** the move asked for: the part travels up to where it touches the ground, and stops there; a
rotation that would put it in the ground keeps its previous pose. A kerbal stops it the same way. A part held from
the Place tool is left to the game, which already refuses it.

Every collider of the moved part (box, capsule, sphere or mesh) is tested against the scenery with Unity's physics
(`OverlapBox`, `OverlapCapsule`, `OverlapSphere`, then `ComputePenetration` to discard the overlaps that are not
real penetrations). The move is truncated rather than refused, so that a part ends up touching the ground rather
than anywhere above it.

## Checked

Measured on stock, then with this mod as installed, in an install with KSP Community Fixes, on the base of
[Why it matters](#why-it-matters): its last truss segment driven into the ground with the gizmos, the game saved
and loaded again.

- **Moving a part into the ground**, 0.7 m down with the gizmo of the Move tool: on stock, the segment goes the whole
  way, half into the ground; pushed out, it bends the base by up to 3.7° at the next load and lifts its anchor
  151.6 mm into the air. With this mod, it stops on the ground after 0.422 m, and nothing moves.

  **→ Full chapter: [Checking the ground: moving a part into it](checking/move.md)**

- **Turning a part into the ground**, 45° with the gizmo of the Rotate tool: on stock, the segment turns the whole
  way, a corner into the ground, and stays there. With this mod, it stops turning at 15.75°, where it touches the
  ground.

  **→ Full chapter: [Checking the ground: turning a part into it](checking/rotate.md)**

The saves, the scripts and the `KSP.log` of every session are in
[the runs of Construction Ground](../../../ksp-auto-tests/construction/construction-ground/README.md).

## Work in progress

What is still to check: why it is a question, what is already known, and the test planned to answer it.

### Stock

**A part back slightly off after a reload: planned — reported by players, read in the code.** A part moved or
rotated in EVA Construction Mode comes back slightly moved or turned after a reload, against the part it is
attached to. The code points to three stock bugs, none measured yet, and none this fix touches: the bend of the
structure written into the pose of the edited part, a frame without a joint when a part is released, and the
snapping of the *Absolute* gizmo against the axes of the world.

**→ Full chapter: [A part back slightly off after a reload](work-in-progress/stock/a-part-back-slightly-off.md)**

## Settings

It only acts in EVA Construction Mode.

Its `ConstructionGround` node in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, read once, when
KSP starts:

```
// Stops a part moved toward the ground with the gizmos of EVA construction mode where it touches the ground. On
// stock, nothing refuses it, and the damage only shows at the next load, when KSP puts the vessel back above the
// surface.
// At Debug, a few lines for each move or rotation of a part with the gizmos of EVA construction mode: what was
// asked, and where the ground stopped it.
ConstructionGround
{
    enabled = true
    logLevel = Info
}
```

At `Debug`, the fix writes a few lines for each move or rotation with the gizmos: what was asked, and where the
ground stopped the part.
