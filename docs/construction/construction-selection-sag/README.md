# Construction Selection Sag Fix

[← No More Workarounds: Construction](../../../README.md#construction-eva-construction-and-the-ground-anchor)

> **In EVA construction mode, a vessel sags onto the part selected with the Move or Rotate tool.** If that part bears
> weight, a leg or a wheel, the vessel leans or tips over onto it as soon as anything jolts it: a time warp, the
> vessel settling after a load. The part ends up in the ground, and stays there once released, even after a reload.

<img src="imgs/selection-sag.gif" width="640" alt="A girder frame on the runway, the girder at its near end selected with the Move tool; time warps and the frame drops onto that end, which sinks into the ground">

*Stock KSP 1.12 with KSP Community Fixes. A girder frame stands on the runway; Bill, on EVA, selects the girder at
its near end with the Move tool, then warps time.*

## Why it matters

Adjusting a leg, a wheel or a support of a landed base is what the Move and Rotate tools are for. Selecting the part
is enough to take its support away: nothing shows it, the vessel looks still. Then a warp to wait for daylight, or a
base that was still settling after the game loaded, and it drops onto the selected part. Releasing the part does not
lift it back: the vessel stays leaning, the part half in the ground, and a save keeps it that way.

The frame above is a Modular Girder Segment XL lying on the runway with three EAS-1 seats on top; at its near end, a
short Modular Girder Segment holds that end up off the ground. Bill, an engineer, selects the short girder with the
Move tool, then warps time at 5x.

To play it yourself, unzip
[construction-selection-sag-time-warp.sfs.zip](../../../ksp-auto-tests/construction/construction-selection-sag/checking/time-warp/construction-selection-sag-time-warp.sfs.zip)
into the folder of a sandbox game and load it: Bill is on EVA on the runway, with Bob and Jebediah, next to the frame.

## The culprit

`EVAConstructionModeEditor` turns the colliders of the selected part into triggers, so that the part does not push
anything while its gizmo moves it. It does it as soon as the part is selected, not only while the gizmo is dragged:

```csharp
// EVAConstructionModeEditor.ToggleRotateGizmo (KSP 1.12), the same in ToggleOffsetGizmo for the Move tool
gizmoRotate = GizmoRotate.Attach(selectedPart.transform, ...);
...
FetchColliders();
ToggleCollidersTrigger(toggle: true);
```

A trigger collides with nothing: the selected part no longer bears any weight. A part that has physics of its own is
made physicsless at the same time (`Part.DemoteToPhysicslessPart`), its colliders then belong to its parent's
`Rigidbody`. The vessel stands on its other supports while nothing moves it, then sits down onto the selected part.
The colliders become solid again when the part is released, but by then the part is in the ground, and the vessel
rests on it as it is.

## The fix

One add-on, with its switch in [Settings](#settings), on by default. Nothing is saved; turning the fix off gives the
stock behaviour back at once.

- **`ConstructionSelectionSag`.** While a part of a landed vessel is selected with the Move or Rotate tool, every `Rigidbody`
  of that vessel is frozen in place (`RigidbodyConstraints.FreezeAll`). The vessel keeps its physics, its joints and
  its flex: it only cannot move. It is let go once the selection ends, after the stock code has made the part solid
  again, or when a part of another vessel is selected. Selecting another part of the same vessel keeps it held.
- **On rails.** A vessel held that way may have no ground contact left: the selected part was its only support, or
  the player lifted all its wheels off the ground. The stock code then sees it as flying, and a flying vessel put on
  rails by a time warp follows its orbit, down through the terrain, where `Vessel.CheckKill` destroys it ("crashed
  through terrain"). When the held vessel goes on rails, the fix marks it as landed, as it is held in place. It is
  still held when the warp ends.
- **The shape after a warp.** On rails, the stock code puts every part back where it was built: the vessel loses its
  flex, and a big base visibly changes shape. Held, it keeps that shape when the warp ends, and settles only once let
  go, all its supports solid again, as any vessel settles on stock after a warp. Seen in play on a base of a few
  hundred parts on Eve: a way to adjust its feet so that it hardly moves when it settles.

A vessel in flight is never held: frozen, it would stop following its orbit while the kerbal goes on.

**Why not keep the selected part solid instead.** The stock code turns it into a trigger on purpose: a solid part
moved or rotated into the ground or into its own vessel would push it, or throw it in the air.

**Why not let go of the vessel during a time warp.** On rails, the stock code already keeps a landed vessel in place.
Letting it go and holding it again when the warp ends leaves one physics step in between, where it starts to sag.

## Checked

Measured on stock, then with this mod as installed, in an install with KSP Community Fixes, on the frame of the GIF:
its short girder selected in EVA construction mode with the Move tool, then with the Rotate tool, time warped at 5x,
the girder released, the game saved and loaded again; and the same warp with nothing selected, the control.

- **A selected part through a time warp**: on stock, the short girder selected with the Move or the Rotate tool, the
  frame drops onto it at the warp, from 9.1° above flat to flat, and stays flat once the girder is released and after
  the game is saved and loaded again; with nothing selected, it stays raised. With this mod, the frame keeps its 9.1°
  throughout.

  **→ Full chapter: [Checking a selected part through a time warp](checking/time-warp.md)**

The saves, the scripts and the `KSP.log` of every session are in
[the runs of Construction Selection Sag](../../../ksp-auto-tests/construction/construction-selection-sag/README.md).

## Work in progress

What a player would see if this fix broke something, or what it should fix but was not checked yet, and how to try
it by hand, with the fix and without:

- **On the Mun or Minmus.** The protocol of [Checked](#checked) under low gravity.
- **A part dragged into the ground.** Without [Construction Ground Fix](../construction-ground/README.md),
  a part dragged into the ground while the vessel is held turns solid there when released: the vessel may jump when
  it is let go. With it, the part stops at the ground.
- **All wheels lifted, then a save during the warp.** The vessel is saved as landed while it hangs in the air; after
  a reload, it should settle on the ground.
- **Switching from Rotate to Move with a part selected, or closing the panel with a part selected**: the vessel
  should be let go only once the part is solid again.

## Settings

Its `ConstructionSelectionSag` node in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, read once, when
KSP starts:

```
// Holds a landed vessel still while one of its parts is selected with the Move or Rotate tool of EVA construction mode.
// On stock, the selected part no longer bears any weight, and the vessel sits down on it at the first jolt (a time
// warp, the vessel settling after a load): it leans or tips over, the part stuck in the ground.
// At Debug, one line each time a vessel is held or let go, and one when a held vessel goes on rails with no ground
// contact.
ConstructionSelectionSag
{
    enabled = true
    logLevel = Info
}
```

- With `enabled = false`, the fix does nothing: the vessel sags as on stock.
- At `Debug`, the fix writes one line each time a vessel is held or let go, and one when a held vessel goes on rails
  with no ground contact.
