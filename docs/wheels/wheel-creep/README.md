# Wheel Creep

Part of [No More Workarounds](../../../README.md#wheels), [Wheels](../README.md): a fix of how a slow tyre holds the
ground.

> **In KSP, a rover standing on its wheels never quite stands still.** Parked across a slope with its brakes on, it
> slowly turns on itself, and coming to rest with its brakes off, it pivots as it stops.

![A trike parked across a slope on Eve, brakes on, turning on itself for an hour](imgs/trike-turning.gif)

*KSP 1.12.5, KSP Community Fixes, this mod with `enabled = false` in its `WheelCreep` node: a rover of about 200 kg on
three wheels, parked across a slope on Eve, brakes on, nothing touched, a screenshot every 15 s for an hour, played
360 times faster; the heading on the navball, circled in red, goes from 071° to 055° ([the page of this
case](checking/parked-trike.md)).*

The cause: below 1 m/s, a tyre of Vehicle Physics Pro (VPP), the wheel library of KSP, only holds while it slides: it
has no static grip, and whatever pushes the vessel for long, a slope its tyres miss or a docking port's pull, makes it
slide (see [The culprits](#the-culprits)). This fix gives each slow tyre a spring towards the point where it came to
rest.

**This fix cannot be checked on stock, unlike almost every other fix of this mod.** Their faults show in a stock
install; this one is a slow, quiet drift, and on stock many larger faults of the same vessels drown it out: they
bounce, bend or break their wheels long before they creep. To see it, install this mod and turn this fix alone off:
`enabled = false` in the `WheelCreep` node of its `settings.cfg`.

## The culprits

### A tyre has no static grip

A real tyre at rest holds without sliding, up to the limit of its grip. Below 1 m/s, VPP holds its tyre with a force
proportional to how fast it slides, with no memory of the way travelled: a force that lasts is only held while the
tyre slides. Brakes off, a rover coming to rest in a hollow turns on itself, about a degree a second. The fix sets an
anchor point under each wheel all but at rest, and a spring that pulls it back there; the tyre's grip still caps what
the spring passes on.

**→ Full chapter: [A tyre has no static grip](a-tyre-has-no-static-grip.md)**

## Checked

Measured on stock, then with this mod, this fix turned off, then with this mod as installed, in an install with KSP
Community Fixes. The second is an exception to the rule of this mod's pages: on stock, the rovers of these cases are
thrown off their wheels before they can creep, and only the third install shows the defect this fix stops.

- **A trike parked across a slope**: a rover of about 200 kg on three wheels, brakes on, parked across a slope on Eve.
  On stock, it bounces and goes over seconds after the load. With this mod and this fix turned off, it stands, and turns
  on itself by a degree and a fifth every five minutes, without end. With this mod, it stands still.

  It is really slow: about 15° in an hour, nothing a player sees by looking at the rover. Only the heading on the
  navball gives it away, after a few minutes: the GIF at the top of this page shows the whole hour in 10 s.

  **→ Full chapter: [Checking the culprit: a trike parked across a slope](checking/parked-trike.md)**

- **A rover rolling in a hollow**: a rover of 14 t on six wheels, on the side of a hollow on Eve, its brakes released,
  nothing else touched. On stock, it is thrown off the ground as it loads. With this mod and this fix turned off, it
  rolls to and fro and turns by 8.7° in 25 s, mostly as it stops. With this mod, it keeps its heading within 0.6°.

  **→ Full chapter: [Checking the culprit: a rover rolling in a hollow](checking/released-rover.md)**

The saves, the scripts and the `KSP.log` of every session are in [the runs of Wheel
Creep](../../../ksp-auto-tests/wheels/wheel-creep/README.md).

## Limits

- **The anchor needs Tyre Lag.** Its spring goes through VPP's smoothing: it holds still while the wheel's smoothing
  passes about 1.8 at the normal physics step, whatever the mass of the vessel and the width of its wheels. Every
  stock wheel is set at 10, but the LT-05 leg, at 1: [Tyre Lag](../tyre-lag/README.md) raises any wheel set lower to
  10. Without it, a light probe on three LT-05 legs swings on itself, wider and wider.
- **The anchor needs Phantom Slide.** With the phantom velocities that
  [Phantom Slide](../phantom-slide/README.md) removes, each anchor would add up its wheel's, and the wheels would pull
  against each other.

**This fix is not supported with `enabled = false` in the `PhantomSlide` or `TyreLag` node.** It installs all the
same, and `KSP.log` warns about it when the game starts.

## Work in progress

- **A vessel pulled by a docking port.** A vessel standing on its wheels, pulled by the docking port of a vessel
  anchored to the ground, should no longer slide towards it before the docking: bring the two ports within reach,
  and watch the distance between the two vessels, with this fix, then without.

## Works best with

Keep [Terrain](../../ground/terrain/README.md), [Auto Strut](../../off-rails/auto-strut/README.md) and the
suspension fixes of the [wheels](../README.md) on with it: without them, the larger faults of the same vessels drown
the one this fix stops.

## Settings

Its `WheelCreep` node in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, read once, when
KSP starts:

```
// A slow tyre holds a force that lasts without creeping, so that a rover no longer turns on itself as it comes to rest,
// nor slides towards a docking port pulling it; on stock, it holds it only while it slides. Only supported with
// PhantomSlide and TyreLag on, and KSP.log warns when the game starts without them: without PhantomSlide, the wheels
// of a parked vessel pull against each other; without TyreLag, a light vessel on LT-05 legs swings on itself without
// end.
WheelCreep
{
    enabled = true
    logLevel = Info
}
```
