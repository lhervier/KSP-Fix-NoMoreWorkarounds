# Wheel Clearance Fix

[← No More Workarounds: Off-rails](../../../README.md#off-rails)

> **A vessel on wheels can be set down with its wheels in the ground when physics starts on it.** In stock, some
> landing gears sink a few centimetres and rise again; with ReStock, a rover from a contract is thrown into the air.

<img src="imgs/contract-rover.gif" width="640" alt="The rover of a contract picked in the tracking station; as the flight starts, it leaps off the ground of Minmus and turns over in the air">

*KSP 1.12.5 with KSP Community Fixes and ReStock 1.5.1, without this mod: the unfinished rover of a contract on Minmus,
flown for the first time from the tracking station, no control touched. The rover is the one of
[Checked](checking/contract-rover.md), the clock moved on to daylight.*

## Why it matters

Some contracts ask for an unfinished rover, waiting on the ground of a planet or a moon, to be repaired or completed.
The first time you go to it, KSP has yet to set it down: the contract only wrote where it stands. With
[ReStock](https://github.com/PorktoberRevolution/ReStocked), which only gives the stock parts new models, KSP can leave
its wheels in the ground: as soon as physics starts, the ground pushes them out, and the rover leaps and turns over in
the air before you have touched anything.

KSP sets a vessel down this way:

- the first time it is loaded, when a contract made it;
- at the first load after you change the terrain detail in the settings;
- at every load, when it is made of a single part.

A vessel of your own standing on landing gears that KSP measures short, the LY-01 and the LY-99 among them, then starts
in the ground too, in stock: it rises back onto its wheels, without a leap.

To play it yourself, with ReStock installed, unzip
[wheel-clearance-contract-rover.sfs.zip](../../../ksp-auto-tests/off-rails/wheel-clearance/checking/contract-rover/wheel-clearance-contract-rover.sfs.zip)
into the folder of a sandbox game, load it, and touch nothing.

## The culprit

`Vessel.CheckGroundCollision` sets a vessel down: it moves it so that its lowest point is on the ground.
`Vessel.getLowestPoint` finds that point, among the colliders of every part. Two things go wrong for a wheel:

- **The tyre is not measured.** What rolls is a Unity `WheelCollider`, whose `bounds` have no size: the lowest point
  read there is the centre of the wheel, not the foot of its tyre. Any solid collider of the wheel that reaches lower
  than this centre is taken instead.
- **What is missing is made up for by the name of the collider taken**:

  ```csharp
  // Vessel.getLowestPoint (KSP 1.12), lowest being the height of the lowest collider
  if (lowestCollider.gameObject.name.Contains("WheelCollider"))
  {
      ...
      lowest -= wheelCollider.radius;
      ...
      lowest -= 0.15f;
  }
  else if (lowestCollider.gameObject.name.Contains("collisionEnhancer"))
  {
      lowest -= 0.15f;
  }
  ```

  A collider with any other name gets nothing.

The stock TR-2L wheel has a solid sphere inside its tyre, named `collisionEnhancer`: it is taken, gets its 15 cm, and
the tyre is nearly clear of the ground. ReStock's TR-2L has the same sphere, at the same height, but names it
`Wheel_SPHERECOLLIDER`: the 15 cm are gone, and the tyre starts 18 cm deep. ReStock breaks no rule there: nothing says
that this name matters.

Some stock landing gears are in the same case: the collider taken is a piece of their casing, with a name of its own.

## Checked

Measured with ReStock, without this mod, then with this mod as installed, in an install with KSP Community Fixes.

- **The unfinished rover of a contract, on Minmus, loaded for the first time**: without this mod, KSP sets it down 18 cm
  too low, and it is thrown metres into the air at each of three loads, turning over. With this mod, it is set down on
  its tyres and stays on its four wheels.

  **→ Full chapter: [Checking a contract's rover with ReStock](checking/contract-rover.md)**

The saves, the scripts and the `KSP.log` of every session are in
[the runs of Wheel Clearance](../../../ksp-auto-tests/off-rails/wheel-clearance/README.md).

## Non-regression tests

What works without this fix still works with it. Each test is played in KSP 1.12.5 with Harmony, ModuleManager, KSP
Community Fixes 1.41.1 and this mod, and compared with the game without it.

### ReStock

**A rover with broken wheels: set down at the same height.** A broken wheel has no tyre to stand on, and this fix leaves
it out. The rover of the contract, with one broken wheel then four, is set down as high as without this mod, and is
never thrown.

**→ Full chapter: [A rover with broken wheels](non-regression/restock/broken-wheels.md)**

## The fix

One patch. Nothing is saved; turning the fix off gives the stock behaviour back at the next start.

- **A postfix of `Vessel.getLowestPoint`** measures the foot of each tyre along the ground's normal, as stock measures
  the colliders, and keeps the lower of the two: stock's lowest point, or the lowest tyre.

**A vessel is never set down lower than in stock**, and one whose tyres stock already clears is set down exactly where
stock does.

**Where the tyre is.** The wheels are only built after the vessel is set down, so there is no wheel to ask yet: the
foot of the tyre is worked out from the part's own values, those KSP builds the wheel with (`ModuleWheelBase`: its
centre, its radius, the scale of the part), and for a gear or a leg that deploys, where its animation brings the wheel.
It is taken along the axis of the suspension.

**A wheel that will not stand on its tyre is left out**: a gear retracted, or a wheel broken. Stock measures their
colliders as it does any other.

**Why not patch ReStock.** The colliders of any mod can have any name, and so do those of some stock gears. Measuring
the tyre holds for all of them.

If the stock method is missing, nothing is patched, with an error in `KSP.log`.

## Settings

Its `WheelClearance` node in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, read once, when KSP starts:

```
// Sets a vessel down on its tyres when KSP puts it back onto the ground, as the first time a rover spawned by a
// contract is loaded, or a craft of a single part at every load. Stock measures a wheel by the name of its colliders,
// and leaves the tyres of some in the ground: a few centimetres for the fixed landing gear, up to 18 cm for the
// wheels ReStock remodels, which throws the rover into the air. A vessel whose tyres stock already clears is set down
// where stock does. One line for each vessel set down higher than stock does; at Debug, one per wheel measured.
WheelClearance
{
    enabled = true
    logLevel = Info
}
```

- At `Info`, the fix writes one line each time it sets a vessel down higher than stock does: the vessel, by how much,
  and the wheel it stands on.
- At `Debug`, it also writes one line per wheel: how far its tyre reaches below the root part, or that it is retracted
  or broken.
