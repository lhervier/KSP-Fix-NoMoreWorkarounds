# Construction Air Walk Fix

[← No More Workarounds: Construction](../../../README.md#construction-eva-construction-and-the-ground-anchor)

> **A kerbal who picks or drops a part in EVA construction mode while standing on a solar panel, a light or any
> other part without physics of its own can then walk on thin air.** Once it steps off the vessel, it keeps walking
> as if on the ground, sinks slowly, and the jetpack no longer takes off.

<img src="imgs/air-walk.gif" width="640" alt="Harraud on top of the crane detaches the docking port next to him and drops it on the ground, then walks off the crane and stays in the air beside it">

*Stock KSP 1.12 with KSP Community Fixes. Harraud, standing on a solar panel on top of a crane, takes the docking port
off it with the Place tool and drops it on the ground, then walks off the crane.*

## Why it matters

Standing on top of a vessel to take a part off it is what EVA construction is for: a crane, a base, a rover. Many of
the parts a kerbal stands on there have no physics of their own: solar panels, lights, batteries, small struts. The
player gets no warning: the kerbal walks off the edge and stays in the air, and the jetpack does nothing, so there is
no way down but to wait while it sinks, or to reload.

The crane above lies on the Mun, its FL-T800 tank 9 m above the ground, a Chop-O-Tron Jr docking port on top of it.
Harraud, an engineer, stands on one of the OX-STAT solar panels of the tank.

To play it yourself, unzip
[construction-air-walk-walk-off.sfs.zip](../../../ksp-auto-tests/construction/construction-air-walk/checking/walk-off/construction-air-walk-walk-off.sfs.zip)
into the folder of a sandbox game and load it: wait until Harraud stands still on the panel, open the construction
mode with the Place tool, click the docking port next to him, click the ground to drop it, close the construction
mode, and walk north, off the crane.

## The culprit

Three stock behaviours, harmless on their own:

- **A kerbal stays landed until the game sees it leave.** `KerbalEVA.SurfaceContact` only reads `vessel.Landed`.
  Touching a part of a landed vessel sets it (`Part.LandedCollisionChecks`), and only `Part.OnCollisionExit` sets it
  again, once the count of the contacts with that collider is down to zero:

  ```csharp
  // Part.OnCollisionExit (KSP 1.12)
  if (currentCollisions.ContainsKey(c.collider))
  {
      currentCollisions[c.collider]--;
      if (currentCollisions[c.collider] > 0)
      {
          return;
      }
      currentCollisions.Remove(c.collider);
  }
  ...
  vessel.UpdateLandedSplashed();
  ```

  `Part.OnCollisionEnter` adds one to that count. A kerbal's part gets each exit twice, from Unity and from
  `KerbalEVA.OnCollisionExit`, which relays it, but each enter once: one contact, one enter, and the first exit ends
  it.

- **Holding a part moves the physicsless parts to a body of their own.** `Part.OnCurrentMousePartChanged` runs on
  every part in flight each time the held part changes. With the construction panel open on the Place tool, it gives
  each physicsless part (`PhysicalSignificance.NONE`) a `Rigidbody` of its own when a part is picked, and destroys it
  when nothing is held any more:

  ```csharp
  // Part.OnCurrentMousePartChanged (KSP 1.12), p being the part now held, or null
  if (p != null)
  {
      if (rb == null)
      {
          rb = base.gameObject.AddComponent<Rigidbody>();
          ...
      }
      ...
      return;
  }
  UnityEngine.Object.Destroy(rb);
  ```

- **Unity reports a collider that changes body as a new contact.** Each time, a kerbal standing on the part gets a
  new `OnCollisionEnter`, with no `OnCollisionExit` for the contact it replaces.

Picking a part then brings the kerbal's count for the panel it stands on from 1 to 2, dropping it to 3. When the
kerbal leaves the panel, the two exits bring it back to 1, not 0: `vessel.Landed` is never set again, and stays true.

The slow fall comes from the landed state too: a kerbal standing still while landed is held to the world by a joint,
which breaks once it is too high above the ground, then is made again.

It does not happen every time: a kerbal that touches the panel again on its way out (exit, enter, exit) can bring the
count down to zero, and then falls as it should.

## Checked

Measured on stock, then with this mod as installed, in an install with KSP Community Fixes, on the crane of the GIF:
a part picked in EVA construction mode with the Place tool, the docking port or a solar panel from Harraud's
inventory, and dropped on the ground, then Harraud walking off the crane; and the same walk with nothing picked, the
control.

- **A kerbal walking off a crane after holding a part**: on stock, the count of Harraud's contact with the panel goes
  from 1 to 2 when the part is picked, to 3 when it is dropped, the port as the solar panel of the inventory; off the
  crane, one is left, and he walks on thin air, 8.7 m above the ground, sinking 33 cm in 10 seconds. With nothing picked, he falls. With this mod, the count stays
  at 1, and he falls either way.

  **→ Full chapter: [Checking a kerbal walking off a crane after holding a part](checking/walk-off.md)**

The saves, the scripts and the `KSP.log` of every session are in
[the runs of Construction Air Walk](../../../ksp-auto-tests/construction/construction-air-walk/README.md).

## Non-regression tests

What works without this fix still works with it. Each test is played in KSP 1.12.5 with Harmony, ModuleManager, KSP
Community Fixes 1.41.1 and this mod, and compared with the game without it.

### Stock

**Walking along the crane: unchanged.** This fix acts on every contact of a kerbal, not only in construction mode.
Harraud, nothing held, walks in short steps along the top of the crane of the GIF, from the solar panel he stands on
to the one on the other side of the docking port: on both installs, over the same parts, standing at every step.

**→ Full chapter: [Walking along the crane](non-regression/stock/walking-along-the-crane.md)**

## The fix

One patch. Nothing is saved; turning the fix off gives the stock behaviour back at the next start.

- **A postfix of `Part.OnCollisionEnter`**, for EVA kerbals only, brings the count of the collider just entered back
  to one. The new contact Unity reports when a collider changes body is then counted as the one it replaces, and the
  kerbal's exit ends it.

If the stock method is missing, nothing is patched, with an error in `KSP.log`.

**Why only kerbals.** A vessel's part gets each exit once: two of its colliders touching the same collider count two
contacts, and each exit ends one. A kerbal's part gets each exit twice, so a count of two already ended at the first
exit on stock: counting one changes nothing there.

**Why not undo the change of body.** The physicsless parts get their own `Rigidbody` on purpose while a part is
held, and [Construction Warp Fall](../construction-warp-fall/README.md) relies on it. Counting the contact right
leaves that alone, and covers any other way a collider may change body under a kerbal.

## Settings

Its `ConstructionAirWalk` node in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, read once, when
KSP starts:

```
// Keeps a kerbal from walking on thin air after holding a part in EVA construction mode while standing on a vessel.
// On stock, picking or releasing a part with the Place tool makes the game count again the contact of a kerbal with
// the physicsless parts it stands on (solar panels, lights, batteries...): once the kerbal leaves them, it still
// counts as landed, walks on thin air, sinks slowly, and the jetpack no longer takes off. This counts each contact
// once.
// At Debug, one line per contact counted once.
ConstructionAirWalk
{
    enabled = true
    logLevel = Info
}
```

- At `Debug`, the fix writes one line each time it brings a kerbal's count back to one: the kerbal, the collider and
  its part.
