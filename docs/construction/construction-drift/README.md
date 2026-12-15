# Construction Drift

Part of [No More Workarounds](../../../README.md#construction-eva-construction-and-the-ground-anchor): Breaking
Ground's EVA Construction Mode, and a part that does not come back where it was left. Why the game moves it, how this
fix keeps it in place, how that is checked.

> **A part you move, rotate or attach in EVA construction comes back off its place after a reload, and each further
> move or rotation takes it further.** The longer and softer the structure, the further off: an edit records the sag
> of the whole vessel into the part, and a released part falls a few millimetres before it is joined.

![On stock, the decoupler at the end of the arm, edited without being moved, then saved and loaded again, three times: at each load, it comes back further below its node](imgs/drift-load-after-load.gif)

## Why it matters

A long arm sticking out of a base sags under its own weight: girders bend a little at each joint, and the end of the
arm hangs lower than it was built. That is normal, and the arm keeps its shape from one load to the next.

Edit a part at the end of that arm with the Move or Rotate tool, even without moving it (drag it, and drag it back),
then save and load again: the part is no longer on its node. It hangs beside it, off by as much as the end of the arm
sagged, and tilted by as much. Edit it again, save and load again: it is off by twice as much. On the arm of
[Checked](#checked), whose end sags by 1.6°, a decoupler at its end comes back 149 mm off its node after one edit,
299 mm after two; detached and attached again, it comes back 146 mm off.

Until the game is loaded again, nothing shows: the part stays where it was, held by its joint. The damage is written
into the save, and only a reload reveals it.

## The culprits

### The save records the sag of the vessel into the edited part

A save does not keep the parts as they are on screen. It keeps, for each part, a pose relative to the root part of the
vessel, and a load rebuilds the vessel from those poses: straight, as it was built. At the end of a drag of the Move
or Rotate gizmo, and when a part is attached, the game takes that pose again **for the edited part only**, from where
it lies on screen:

```csharp
// Part.UpdateOrgPosAndRot (KSP 1.12), called by EVAConstructionModeEditor at the end of a drag,
// and by Part.OnAttachFlight when a part is attached
orgPos = newRoot.partTransform.InverseTransformPoint(partTransform.position);
orgRot = Quaternion.Inverse(newRoot.partTransform.rotation) * partTransform.rotation;
```

On screen, the joints between the root and the edited part are bent by gravity and by the ground: that bend goes into
the edited part's pose, while every other part keeps its straight one. At the next load, the structure comes back
straight, and the edited part comes back off its parent by the bend it had when it was edited. Edit it again, and the
pose is taken again from a part already off, bent again: the error adds up. An attached part is put on the node of its
parent first: each attach records the bend once, not on top of the last.

### A released part falls before it is joined

When a part edited with the Move or Rotate tool is released, the game gives it back a body, waits one frame, and only
then joins it to its parent:

```csharp
// EVAConstructionModeEditor.ResetToPhysicalPart (KSP 1.12)
p.PromoteToPhysicalPart();      // a new body, not kinematic: gravity acts on it
yield return null;              // one frame without a joint
p.CreateAttachJoint(p.attachMode);
```

When a physics step runs in that frame, gravity acts on a part held by nothing: it falls, and the joint is made where
it fell, 3.9 mm below its place on Kerbin (one step of free fall, 0.6 mm on the Mun, nothing in orbit). Above 50
frames per second, many frames run no physics step, and the part then does not fall: the fall comes at random. An
attached part does not fall: its body is made a frame before its joint too, but still, the new part being made
physical only once joined.

## The fix

Two patches, each with its own switch:

- **The pose from the parent** (`poseFromParent`): once the game has taken the pose of a part at the end of a drag or
  at its attachment, the fix takes it again from the pose the save keeps for its parent, and where the part lies
  against that parent on screen. The sag of the rest of the vessel no longer goes into it: what the player left, a
  part in a given place against the part it hangs from, is what the save keeps.
- **Held until joined** (`heldUntilJointed`): a part released after a move or a rotation keeps a kinematic body,
  still, until its joint is made; it then gets back the state the game gives it and the velocity of its parent. It is joined where it
  was left.

Nothing else is touched: the pose the game takes when vessels dock, and the one the robotic parts keep for the parts
they carry, are left as they are.

## Checked

Measured on stock, then with this mod as installed, in an install with KSP Community Fixes, on a cantilevered arm on
the launch pad: a TD-12 decoupler at its end moved or rotated and brought back, then released, or detached and
attached again, the game saved and loaded again, twice.

- **A part moved at the end of a sagging arm**: on stock, the decoupler comes back 149.49 mm off its node, tilted by
  1.59°, after one move, and 298.76 mm, 3.18°, after two. With this mod, it stays on its node, within 0.26 mm and
  0.00°, released and loaded again, move after move.

  **→ Full chapter: [Checking the drift: a part moved at the end of a sagging arm](checking/translate.md)**

- **A part rotated at the end of a sagging arm**: on stock, the decoupler comes back 149.17 mm off its node, tilted by
  1.59°, after one rotation, and 298.30 mm, 3.18°, after two. With this mod, it stays on its node, within 0.29 mm and
  0.00°, released and loaded again, rotation after rotation.

  **→ Full chapter: [Checking the drift: a part rotated at the end of a sagging arm](checking/rotate.md)**

- **A part attached again at the end of a sagging arm**: on stock, the decoupler comes back 145.55 mm off its node,
  tilted by 1.60°, after one attach, and 145.39 mm, 1.55°, after a second: an attach starts again from the node. It
  does not fall before its joint, on stock either. With this mod, it stays on its node, within 0.35 mm and 0.05°,
  attached and loaded again, attach after attach.

  **→ Full chapter: [Checking the drift: a part attached again at the end of a sagging arm](checking/attach.md)**

The saves, the scripts and the `KSP.log` of every session are in
[the runs of Construction Drift](../../../ksp-auto-tests/construction/construction-drift/README.md).

## Settings

It only acts in EVA Construction Mode.

Its `ConstructionDrift` node in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, read once, when
KSP starts:

```
// Brings a part moved, rotated or attached in EVA construction mode back, after a reload, where it was left against
// the part it hangs from. On stock, it comes back off by as much as the vessel was bent when it was edited (a long
// girder arm sagging under its load), and every further edit of the part adds as much again. Two patches, each with
// its own switch under enabled:
// poseFromParent: the pose the save keeps for the part is taken from the part it hangs from, not from the whole bent
// vessel.
// heldUntilJointed: a part released after a move or a rotation stays still until it is joined to the part it hangs
// from. On stock, it falls for a moment before (4 mm on Kerbin), and is joined where it fell.
// At Debug, one line per part edited, with how far its saved pose is from the stock one, and one per part held still.
ConstructionDrift
{
    enabled = true
    logLevel = Info
    poseFromParent = true
    heldUntilJointed = true
}
```

At `Debug`, the fix writes a line at each end of a drag and at each attachment, with how far the pose it keeps is
from the one the game took (the sag of the vessel), and a line for each part it holds still until its joint.

