# Ground Anchor Fix

[← No More Workarounds: Construction](../../../README.md#construction-eva-construction-and-the-ground-anchor)

> **A ground anchor can never be left on the ground.** Deployed, it sinks 2 cm into the ground; loaded again, an
> anchor alone comes back 2 cm above it, and an anchored base can come back tens of centimetres in the air, where its
> anchor holds it for good. On a slow computer, the base also moves a little at every load.

<img src="imgs/ground-anchor.gif" width="640" alt="Bill deploys a ground anchor from his inventory and sets one of the rover's batteries on top of it: its screws go into the ground; saved and loaded, the anchor comes back a few millimetres higher, its screws showing; saved and loaded again, the base stands in the air on its screws">

*Stock KSP 1.12 with KSP Community Fixes. Bill deploys the anchor of his inventory beside a rover on the desert of
Kerbin, and sets one of the rover's batteries on top of it in EVA construction mode; the game is saved and loaded,
then, once the ground is built, saved and loaded again. The loads are cut to a second.*

## Why it matters

Ground anchors are what a player deploys to rivet a base to the ground: held by its anchors, a base stays where it
was built, whatever pushes it. A base raised at load and riveted there is just what an anchor is for avoiding: a base
off the ground, and for good, its landing legs hanging, its wheels in the air.

An anchor alone comes back higher than it was deployed, its screws out of the ground, at its first load, or out of
time warp, or back from the tracking station: at its first time off rails. That is what KSP Community Fixes' issue
[#214](https://github.com/KSPModdingLibs/KSPCommunityFixes/issues/214), *Ground anchor levitates after a scene load*,
reports. A base on an anchor comes back a little higher at its first load, then, at the second, as high as the height
KSP computes for the terrain: from not at all to a good part of its own height, depending on where it stands, with no
way back.

To play it yourself, unzip
[ground-anchor-anchoring.sfs.zip](../../../ksp-auto-tests/construction/ground-anchor/checking/anchoring/ground-anchor-anchoring.sfs.zip)
into the folder of a sandbox game and load it: Bill, an engineer, is on EVA beside a rover on the desert of Kerbin,
a ground anchor in his inventory. Walk him a few metres away from the rover, open his part action window, click the
deploy icon of the anchor and press the jump key. For a base, take one of the rover's batteries with the Place tool
of EVA construction mode and set it on top of the anchor. Save and load; wait a few seconds, for the ground to be
built, then save and load again.

## The culprits

Neither has to do with the precision of the ground: both are there on any ground, moving or not. The ground anchor,
the Stamp-O-Tron of EVA construction, is riveted to the ground once deployed: `ModuleGroundPart` makes it kinematic
and frozen, and holds everything attached to it with it. That is what it is for, and it is also why these behaviours
matter: whatever moves an anchored vessel when it is loaded, before its anchor is riveted again, stays.

### The anchor's model

`Vessel.CheckGroundCollision` puts a landed vessel back on the ground when it goes off rails. It measures how far the
vessel's origin stands above the lowest point of its colliders, and sets the origin that far above the ground:

```csharp
// Vessel.CheckGroundCollision (KSP 1.12)
float num4 = Mathf.Abs(getLowestPoint());
```

For an ordinary vessel, the lowest point of its colliders is below its origin, and the absolute value changes
nothing. The ground anchor's origin is the bottom of the anchor, and its model reaches down to it; its collider does
not. In `groundAnchor.mu`, the body of the anchor goes from 0 to 149.6 mm above the origin, its collider from 20.8 to
149.6 mm, and its four screws have no collider. So `getLowestPoint` returns −20.8 mm, the absolute value turns it into
+20.8 mm, and the anchor's origin is set 20.8 mm **above** the ground. Deployed, the anchor rests on its collider, its
origin 20.8 mm **below** the ground: the pass puts it 4.2 cm higher than it was deployed. The other stock parts built
on `ModuleGroundPart`, the two ground lights and the deployed experiments of Breaking Ground, have the bottom of their
collider at their origin, below it, or 1 mm above it at most.

The pass runs at every load for a vessel of a single part: an anchor alone is put back 20.8 mm above the ground each
time. For a vessel of several parts, at its first load only: a part placed in EVA construction is saved without the
subdivision levels of the ground under it, and once a load has written them, `Vessel.GoOffRails` skips the pass for
good (`skipGroundPositioning`). The pass leaves a vessel where it is when the correction is under 10 cm, but not when
its root part carries a `ModuleGroundPart`: an anchor at the root takes the 4.2 cm.

### The height KSP computes

`Vessel.Load` raises a landed vessel whose origin is below the height the game computes for the terrain:

```csharp
// Vessel.getCorrectedLandedAltitude (KSP 1.12)
double val = body.pqsController.GetSurfaceHeight(relSurfaceNVector, overrideQuadBuildCheck: true) - body.Radius;
return Math.Max(alt, val);
```

The ground a vessel rests on is not that height. It is the collider of the terrain: flat triangles stretched between
vertices placed at that height, which pass under the computed relief between them, or over it. A craft on wheels or
legs has its origin well above the ground, and is not raised; an ordinary craft that is raised falls back when physics
starts. The ground anchor has its origin on the ground: it is raised by the whole gap, and riveted there.

An anchor alone is then put back down by the pass of `CheckGroundCollision`, at every load, to its 20.8 mm above the
ground. A base of several parts is put back down at its first load only. From the second load on, the pass is skipped
and nothing puts it down: the base stays at the height KSP computes, held in the air by its anchor, for good.

### The rivet, one frame late

An anchor riveted when it was saved is riveted again when its vessel goes off rails: `ModuleGroundPart.OnPartUnpack`
starts the coroutine `MakePartKinematic`, which first waits in `ModuleCargoPart.MakePartSettle` for the part to
settle, then freezes it. The stock anchor gives that wait no time at all, `kinematicDelay = 0.0` in
`groundAnchor.cfg`, and the wait lasts ten times that:

```csharp
// ModuleCargoPart.MakePartSettle (KSP 1.12)
float settleDelay = kinematicDelay * 10f;
```

So the anchor is riveted wherever it is, without waiting. But not at once: `MakePartKinematic` waits on
`MakePartSettle` as on another coroutine, and resumes at the next rendered frame. In between, the physics of the game
may step, every 0.02 s. Below 50 frames per second, a frame lasts more than a step: at every load, one step or two run
with the anchor free, and the rivet freezes it where they took it, a fraction of a millimetre away. Above, only when a
frame drags, as the first one after the main menu does. A base held in the air, as stock leaves one, goes down by
0.243 mm for one free step and 0.973 mm for two, load after load. `ModuleCargoPart` logs the speed of the anchor when
it rivets it: under 10⁻¹² m/s when no step ran, millimetres per second when one did.

```
[ModuleCargoPart]: Part Point d'ancrage Coll-O-Tron velocity 0.0151515944844853 riveting to the ground.
```

## The fixes

Two fixes, each with its switch in [Settings](#settings), both on by default, both for the stock ground anchor only.
The second culprit, the height KSP computes, is taken away by another fix of this mod, for every landed vessel:
[the load](#the-load).

### The model fix

Once KSP has loaded its parts (`GameEvents.OnPartLoaderLoaded`), the collider of the ground anchor, on the part's
prefab, is brought down to the bottom of the anchor: the vertices of its bottom face, those within a millimetre of its
lowest, are moved from 20.8 mm above the origin to the origin, on a copy of the mesh. KSP makes every mesh collider of
a part convex, so the collider then wraps the body of the anchor down to its bottom, as the colliders of the stock
ground lights do. Every anchor created from then on has it: it rests with its origin on the ground when it is
deployed, and `CheckGroundCollision` puts it back there, no absolute value changing a zero. Its screws still go into
the ground.

No method is patched for this, and nothing is written to a save. An anchor whose colliders are not those of the stock
part, remodelled by another mod, is left as it is, and the log says so. When the collider is lowered, the log says,
once at startup:

```
[NMW/GroundAnchor] Ground anchor model fix: the anchor's collider lowered by 20.8 mm to its origin
```

### The rivet fix

A Harmony postfix on `ModuleGroundPart.OnPartUnpack`: when the part going off rails is a stock ground anchor riveted
when it was saved, not one being attached in EVA construction, and its kinematic delay is under a second, the case
where KSP rivets it at the next frame without waiting, its rigidbody is frozen at once, with no speed: the
constraints the rivet sets a frame later. No physics step can move it in between, at any frame rate. KSP's coroutine
then rivets it as on stock. At `logLevel = Debug`, for each anchor:

```
[NMW/GroundAnchor] [DEBUG] Ground anchor rivet fix: 'Point d'ancrage Coll-O-Tron' frozen as it is unpacked, until it is riveted again
```

What it saves is small, under a millimetre per load, and only below 50 frames per second, or at a frame that drags.
It is on by default all the same: without it, an anchored base moves at load depending on the frame rate, not at all
on a fast computer, at every load on a slow one, from the same save. How many physics steps a slow frame lets through
is capped by KSP's own *Max Physics Delta-Time per Frame* (`PHYSICS_FRAME_DT_LIMIT` in KSP's `settings.cfg`): at its
default, 0.04 s, two steps at most.

A stock method or field that is missing leaves its fix out, with an error in `KSP.log`; the anchor then keeps its
stock collider, or is riveted as on stock.

### The load

This mod's [Landed Shape](../../off-rails/landed-shape/README.md) fix loads every landed vessel where it was saved,
instead of raising it to the height KSP computes for the terrain (`Vessel.getCorrectedLandedAltitude`), and leaves a
vessel holding a ground part there, riveted, its origin at or below the ground. An anchored base is loaded on the
ground it was saved on, and its anchor rivets it there. With Landed Shape's `fixLandedLoad` off, an anchored base is
raised at load as on stock.

### A base already in the air

A base that stock raised into the air and that was saved there stays there. Its saved altitude is in the air, this
mod loads it there, and, being made of several parts, it no longer goes through the pass of `CheckGroundCollision`
that would set it down. This mod does not bring it back down; with the rivet fix, it no longer sinks a little at
every load on a slow computer either.

### Removing this mod

An anchor deployed with this mod rests with its origin on the ground. Loaded without it, stock raises it as it raises
any anchor: an anchor alone is put back 20.8 mm above the ground at every load; a base is raised to the height KSP
computes at its first load without this mod, and stays there, its save already holding the subdivision levels that
make the game skip the pass.

## Checked

Measured on stock, then with this mod as installed, in an install with KSP Community Fixes, the anchor read by
KSP Diag - Landed Vessel and KSP Diag - Terrain Height.

- **Anchoring a base**: on the desert of Kerbin, an anchor deployed alone, then, from the save again, an anchor under
  one of the rover's batteries, each saved and loaded twice. On stock, the anchor alone comes back 41 mm higher than
  deployed, and the base 316 mm above the ground at its second load; with this mod, both stay within 0.1 mm of it.

  **→ Full chapter: [Checking the anchor: anchoring a base](checking/anchoring.md)**

- **Below 50 frames per second**: a base held in the air on the Desert Airfield, loaded ten times at 30 frames per
  second. On stock, it goes down at nine loads of ten, by 0.243 or 0.973 mm, 6.4 mm in all; with this mod, it does not
  move.

  **→ Full chapter: [Checking the anchor: below 50 frames per second](checking/below-50-frames-per-second.md)**

The saves, the scripts and the `KSP.log` of every session are in
[the runs of Ground Anchor](../../../ksp-auto-tests/construction/ground-anchor/README.md).

## Non-regression tests

What works without this fix still works with it. A base saved without this mod and loaded with it is in
[existing saves](../../common/existing-saves.md).

### Stock

**An anchor on a static: checked on the runways of the KSC and of the Desert Airfield.** An anchor stays put only if
what it stands on comes back too. An anchor alone and an anchor under a battery, deployed on each runway and loaded
three times, stay within 0.16 mm of the runway with this mod; without it, the base ends up to 81 mm away.

**→ Full chapter: [An anchor on a static](non-regression/stock/an-anchor-on-a-static.md)**

## Work in progress

What is still to check: why it is a question, what is already known, and the test planned to answer it.

- **The absolute value of the lowest point: planned — seen on another part, read in the code.** The stock pass that
  puts a landed craft back on the ground takes the absolute value of its lowest point, which is why the anchor needed
  a new collider. It also lifts OX-STAT panels lying alone on the runway by 107 mm at every load. Taking that value
  with its sign would fix both at once, once it is known why stock takes it.

  **→ Full chapter: [The absolute value of the lowest point](work-in-progress/stock/the-absolute-value-of-the-lowest-point.md)**

## Settings

Its `GroundAnchor` node in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, read once, when KSP starts:

```
// Keeps the stock ground anchor at the height it was placed at, load after load. Stock KSP raises an anchored vessel
// at load in two ways, and the anchor, riveted to the ground, then holds it in the air; and a slow game lets it move
// a little more before it is riveted. The raise to where the terrain is computed to be is LandedShape's
// fixLandedLoad, for every landed vessel. A vessel already raised and saved in the air is not brought back down. Two
// parts, each with its own switch under enabled:
// model: the bottom of the anchor's collider is 2 cm above the bottom of the anchor, and the first load puts the
// anchor 4 cm higher than it was placed. This brings the collider down to the bottom of the anchor.
// rivet: at every load, stock rivets an anchor again one frame late, and when the game runs below 50 frames per
// second, the anchor moves by up to a millimetre or so in between: a base held in the air sinks a little at every
// load. This keeps it frozen from the moment it is loaded.
GroundAnchor
{
    enabled = true
    logLevel = Info
    model = true
    rivet = true
}
```

- With `model = false`, the anchor keeps its stock collider: it sinks 20.8 mm into the ground when deployed, and comes
  back 20.8 mm above it at a load.
- With `rivet = false`, the anchor is riveted one frame after it is unpacked, as on stock: below 50 frames per second,
  it moves by under a millimetre at every load.
- At `Debug`, one line for each anchor the rivet fix freezes.
