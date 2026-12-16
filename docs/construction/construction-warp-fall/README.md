# Construction Warp Fall Fix

[← No More Workarounds: Construction](../../../README.md#construction-eva-construction-and-the-ground-anchor)

> **In EVA construction mode, warping time with a part in hand makes the physicsless parts fall off.** The lights,
> batteries, small struts, antennas and other parts that have no physics of their own, on every vessel nearby, drop
> through their vessel to the ground when the warp ends, and stay there once the part is released. Reloading the game
> puts them back.

<img src="imgs/warp-fall.gif" width="640" alt="Bill between two rovers, the ladder of the left one in hand; time warps, and back to normal time the batteries of both rovers drop under their frame and solar panels go missing from their roofs">

*Stock KSP 1.12 with KSP Community Fixes. Bill, on EVA between two rovers, holds the ladder of the left one with the
Place tool, then warps time.*

## Why it matters

Building a base in EVA means holding parts for a long time, and warping time while a part is in hand, to wait for
daylight or for a kerbal to walk over, is a natural thing to do. The player gets no warning: the vessels look intact
during the warp, then their physicsless parts drop all at once. A part that has no physics of its own has no joint
either, so nothing holds it: a crane loses its lights and batteries, a rover parked nearby its ladders and solar
panels. If the game is saved then, the parts stay where they fell.

The rovers above each carry six Z-400 batteries under their frame and six OX-STAT solar panels, all of them
physicsless parts, and a ladder; Jebediah is aboard one of them. Bill, an engineer, detaches the ladder of the left
rover with the Place tool, keeps it in hand, and warps time at 5x.

To play it yourself, unzip
[construction-warp-fall-time-warp.sfs.zip](../../../ksp-auto-tests/construction/construction-warp-fall/checking/time-warp/construction-warp-fall-time-warp.sfs.zip)
into the folder of a sandbox game and load it: Bill is on EVA north of the runway, between the two rovers.

## The culprit

Two stock methods, harmless on their own:

- **`Part.OnCurrentMousePartChanged`** runs on every part in flight each time the held part changes. While the EVA
  construction panel is open with the Place tool, it gives each physicsless part (`PhysicalSignificance.NONE`) a
  `Rigidbody` of its own, kinematic, that ignores the collisions with its own vessel, and destroys it when nothing is
  held any more:

  ```csharp
  // Part.OnCurrentMousePartChanged (KSP 1.12), p being the part now held, or null
  if (p != null)
  {
      if (rb == null)
      {
          rb = base.gameObject.AddComponent<Rigidbody>();
          CollisionManager.SetCollidersOnVessel(vessel, ignore: true, GetPartColliders());
      }
      rb.isKinematic = true;
      ...
  }
  ```

- **`Part.Unpack`**, called on every part of a vessel when it comes off rails, at the end of a time warp or when it
  enters the physics range, turns its `Rigidbody` non-kinematic, whatever kind of part it is:

  ```csharp
  // Part.Unpack (KSP 1.12)
  if ((bool)rb && state != PartStates.DEAD)
  {
      rb.isKinematic = false;
      ...
  }
  ```

After a warp with a part in hand, each physicsless part is then a free body: `FlightIntegrator` applies gravity to
it, it has no joint, and it does not collide with its vessel. It falls through the vessel to the ground. Releasing the
part destroys the `Rigidbody`, and the part stays where it fell. Its saved position on the vessel is untouched, which
is why reloading repairs it.

**The same `Rigidbody` can outlive the panel.** `EVAConstructionModeController.ClosePanel` marks the panel closed
before it releases a detached part it could not drop, for instance one too heavy for the kerbals around it. The
handler above then returns early, and the physicsless parts keep their `Rigidbody`, and their collisions ignored with
their own vessel, until the game is reloaded: the next warp drops them, with nothing in hand.

## Checked

Measured on stock, then with this mod as installed, in an install with KSP Community Fixes, on the rovers of the GIF:
the ladder of one of them held in EVA construction mode with the Place tool, time warped at 5x, the ladder released,
the game saved and loaded again; and the same warp with nothing in hand, the control.

- **A part in hand through a time warp**: on stock, back to normal time, the physicsless parts of both rovers have
  left their place, 0.85 m for the batteries, 2.16 m for the solar panels, one of them through the ground; three
  panels explode. They stay where they fell once the ladder is released, and the game loaded again puts back those
  left on their rover. With nothing in hand, none moves. With this mod, none moves either way.

  **→ Full chapter: [Checking a part in hand through a time warp](checking/time-warp.md)**

The saves, the scripts and the `KSP.log` of every session are in
[the runs of Construction Warp Fall](../../../ksp-auto-tests/construction/construction-warp-fall/README.md).

## The fix

Two patches, with their switches in [Settings](#settings), both on by default. Nothing is saved; turning the fix off
gives the stock behaviour back at once.

- **`physicslessPartsStayStill`.** A prefix and a postfix of `Part.OnCurrentMousePartChanged` record each
  `Rigidbody` the stock handler has just added to a physicsless part, and forget it when the handler destroys it. A
  postfix of `Part.Unpack` turns a recorded `Rigidbody` back to kinematic. The parts then stay on their vessel through
  a warp, and the stock handler removes their `Rigidbody` as usual when the part is released.
- **`orphanRigidbodiesRemoved`.** When the held part is released with the panel already closed, the postfix does the
  clean-up the stock handler skipped: it destroys the recorded `Rigidbody` and restores the collisions with the
  vessel, as the stock handler does with the panel open.

A part made physical in the meantime is forgotten and left to the stock code. If a stock method is missing, nothing
is patched, with an error in `KSP.log`.

**Why record the `Rigidbody` instead of keeping every physicsless part's `Rigidbody` kinematic.** Some physicsless
parts own a `Rigidbody` on purpose: a wheel moved or rotated in EVA construction mode keeps its own, non-kinematic,
and a mod may give one to a part. Only what the stock handler created is touched.

**Why not test the panel and the held part in `Part.Unpack`.** That would miss the `Rigidbody` left behind when the
panel closes first: the panel is closed, nothing is held, and the parts still fall at the next warp.

## Work in progress

What a player would see if this fix broke something, or what it should fix but was not checked yet, and how to try
it by hand, with the fix and without:

- **A part taken from an inventory.** As in [Checked](#checked), but with a part picked
  from a kerbal's or a container's inventory instead of one detached from a vessel. On stock, the physicsless parts
  should fall the same way; with the fix, none should move, nor when the part is put back.
- **A panel closed with a detached part in hand.** Detach a part from a vessel with the Place tool, make it too heavy
  to drop (a kerbal who helped lift it walks away), and close the panel. Then warp time, with nothing in hand. On
  stock, the physicsless parts fall; with the fix, none moves. With `orphanRigidbodiesRemoved`, a physicsless part
  pushed against its own vessel should bump into it again, as before the construction mode was opened.
- **A vessel that comes within the physics range.** Pick a part with the Place tool far from a loaded vessel, then
  walk to it, part in hand, until it comes off rails. On stock, its physicsless parts should fall the same way; with
  the fix, none should move.
- **Wheels moved or rotated in EVA construction mode** should drive and brake as on stock.

## Settings

Its `ConstructionWarpFall` node in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, read once, when
KSP starts:

```
// 2 patches, each with its own switch under enabled:
// physicslessPartsStayStill: Keeps the physicsless parts of a vessel in place (lights, batteries, small struts,
// antennas...) when it comes off rails while a part is held in EVA construction mode. On stock, holding a part with
// the Place tool then warping time makes them fall through their vessel to the ground, where they stay.
// orphanRigidbodiesRemoved: Also removes what the stock code leaves on these parts when the construction panel is
// closed while a detached part is still held: without it, they are kept in place, but no longer collide with their
// own vessel until the game is reloaded. Only read when physicslessPartsStayStill is True.
// At Debug, one line per part kept in place, each time its vessel comes off rails.
ConstructionWarpFall
{
    enabled = true
    logLevel = Info
    physicslessPartsStayStill = true
    orphanRigidbodiesRemoved = true
}
```

- With `physicslessPartsStayStill = false`, nothing is patched: the parts fall as on stock.
- With `orphanRigidbodiesRemoved = false`, the parts left with a `Rigidbody` by a closed panel are still kept in
  place, but ignore the collisions with their own vessel until the game is reloaded, as on stock.
- At `Debug`, the fix writes one line per part kept kinematic each time its vessel comes off rails, and one per
  `Rigidbody` removed.
