# Construction Collider Fix

[← No More Workarounds: Construction](../../../README.md#construction-eva-construction-and-the-ground-anchor)

> **In EVA construction mode, a part switched between the Move and Rotate tools while selected no longer collides
> with anything once released.** Its colliders stay triggers: whatever rests on it sinks through it, the ground
> included, and so does a structure standing on it, until the game is loaded again.

![On stock, on Minmus: the front foot of a stand of girders selected with the Move tool, the Rotate tool picked, the construction mode closed; the engineer then walks into the base, and the foot sinks into the ground](imgs/girder-stand.gif)

*Once released, the foot looks in place, and the stand does not move: nothing unsettles it yet. It takes a nudge, the
engineer walking into the base, to show that the foot no longer has a collider: it sinks into the ground.*

## Why it matters

Placing the feet of a structure is a common gesture in EVA construction mode: an engineer turns a girder with the
Rotate tool, then, the girder still selected, picks the Move tool to bring it down onto the ground. Once the
structure is built and its weight presses on its feet, the feet pass through the ground and the structure sinks,
leans or falls. Saving and loading the game puts things back, until the next foot placed the same way.

The stand above is a Mk1 command pod on two XL girder segments, resting on three girder segments, its feet. Bill, an
engineer, opens the construction mode, selects the front foot with the Move tool, then, the foot still selected, picks
the Rotate tool, and closes the construction mode. Bill then walks into its base, and the front foot sinks into the
ground.

*KSP 1.12.5 without this fix, with [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes)
1.41.1, on Minmus.*

To play it yourself, unzip
[construction-collider-tool-switch.sfs.zip](../../../ksp-auto-tests/construction/construction-collider/checking/tool-switch/construction-collider-tool-switch.sfs.zip)
into the folder of a sandbox game and load it: Bill is on EVA next to the stand, on Minmus.

## The culprit

While a part is selected with the Move or Rotate tool, `EVAConstructionModeEditor` turns its colliders into
triggers, so that it can be dragged through the vessel and the ground. Before that, `FetchColliders` records each
collider with its `isTrigger` of the moment, taken as its original state, and `ToggleCollidersTrigger(false)` puts
that state back when the part is released:

```csharp
// EVAConstructionModeEditor.ToggleCollidersTrigger (KSP 1.12)
selectedPartColliders[i].collider.isTrigger = toggle | selectedPartColliders[i].isTrigger;
```

- **Each gizmo turned on records the colliders again.** `ToggleRotateGizmo(true)` and `ToggleOffsetGizmo(true)` call
  `FetchColliders`, then turn the triggers on. Turning a gizmo off only detaches it: the triggers stay.
- **Switching tools with the part selected turns a gizmo off and the other on.**
  `EVAConstructionModeEditor.OnConstructionModeChanged`, from Rotate to Move, calls `ToggleRotateGizmo(false)`, then
  `ToggleOffsetGizmo(true)`, which records the colliders *while they are triggers*. From then on, every restore
  writes `false | true`: the part is released as a trigger, and stays one.
- **Nothing else puts it back.** Releasing the part gives it back its rigidbody and its joint, not its colliders, and
  the save does not keep the state of a collider: only loading the game builds the part again.

Selecting a part, releasing it, then selecting it again with the other tool does not do it: the selection change
puts the colliders back before they are recorded.

## The fix

One patch, with its switch in [Settings](#settings), on by default. Nothing is saved; turning the fix off gives the
stock behaviour back at once.

- **`ConstructionCollider`.** Before `EVAConstructionModeEditor.FetchColliders` records the colliders of the selected
  part, the fix calls `ToggleCollidersTrigger(false)`, which puts the colliders of the previous recording back as
  they were. A tool switch then records them as they really are, and the release puts them back. When the stock
  code already put them back, as it does when the selection changes, the call changes nothing.

**Why not put the colliders back when a gizmo is turned off.** `ToggleOffsetGizmo(false)` and
`ToggleRotateGizmo(false)` are also called right after a part is picked with the Place tool, whose colliders must stay
triggers while the player carries it.

**Why not record the colliders once per selection.** `FetchColliders` also records a part picked up from the
ground or detached with the Place tool: the fix before the recording covers every case where the construction mode
records colliders that are still triggers, whichever way it got there.

## Checked

Measured on stock, then with this mod as installed, in an install with KSP Community Fixes, on the stand of the GIF:
its foot alone selected in EVA construction mode, the other tool picked while it is still selected, the foot released;
then Bill steps into the stand from its side.

- **A foot switched between tools**: on stock, the foot switched from Move to Rotate, or from Rotate to Move, is
  released with its collider a trigger, and when Bill knocks the stand, it leans over that foot by 9.2°; the foot
  selected with the Rotate tool alone holds, and the stand stays upright. With this mod, the foot is never released as
  a trigger, and the stand stands after each knock.

  **→ Full chapter: [Checking a foot switched between tools](checking/tool-switch.md)**

The saves, the scripts and the `KSP.log` of every session are in
[the runs of Construction Collider](../../../ksp-auto-tests/construction/construction-collider/README.md).

## Work in progress

What a player would see if this fix broke something, and how to try it by hand, with the fix and without:

- **A part carried with the Place tool.** The fix also runs when a part is detached from a vessel or picked up from
  the ground. If it broke something there, the carried part would collide with the vessel and push it while the
  player moves it. Detach a part of the stand with the Place tool, carry it through the pod, then attach it again.
- **Other mods that change EVA construction mode.** A mod that records or restores the colliders of the selected
  part itself could do it twice. With such a mod installed, play the protocol by hand.

## Settings

Its `ConstructionCollider` node in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, read once, when
KSP starts:

```
// Makes a part released in EVA construction mode collide again, even when it was switched between the Move and
// Rotate tools while selected. On stock, such a part is released with its colliders turned into triggers: it no
// longer collides with anything, the ground included, until the game is loaded again, and a structure standing
// on it sinks into the ground.
// At Debug, one line each time the fix puts back the colliders of a part the construction mode was about to record
// as triggers.
ConstructionCollider
{
    enabled = true
    logLevel = Info
}
```

- With `enabled = false`, a part switched between tools is released as a trigger, as on stock.
- At `Debug`, the fix writes one line to `KSP.log` each time it puts back the colliders of a part the construction
  mode was about to record as triggers.
