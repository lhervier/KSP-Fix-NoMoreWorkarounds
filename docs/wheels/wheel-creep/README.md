# Wheel Creep

Part of [No More Workarounds](../../../README.md#wheels), [Wheels](../README.md): a fix of how a slow tyre holds the
ground.

> **In KSP, a rover standing on its wheels never quite stands still.** Parked across a slope with its brakes on, it
> slowly turns on itself, and coming to rest with its brakes off, it pivots as it stops.

![A rover released in a hollow on Eve](imgs/rover-eve.gif)

*KSP 1.12.5, KSP Community Fixes, the Ground fixes, Auto Strut Fix, Fixed Tuning, Damper Bounce and End-Stop Slide,
without this fix, [Phantom Slide](../phantom-slide/README.md) nor [Tyre Lag](../tyre-lag/README.md): a rover of 10 t
on six TR-2L wheels, brakes released in a hollow on Eve
([how](a-tyre-has-no-static-grip.md#what-you-see)).*

The cause: below 1 m/s, a tyre of Vehicle Physics Pro (VPP), the wheel library of KSP, only holds while it slides: it
has no static grip, and whatever pushes the vessel for long, a slope its tyres miss or a docking port's pull, makes it
slide (see [The culprits](#the-culprits)). This fix gives each slow tyre a spring towards the point where it came to
rest.

This fix works alone, but without three other fixes of this mod, this fault is drowned in larger errors of the same
vessels. Every figure on these pages was measured with all three installed:

- [Terrain](../../ground/terrain/README.md): the ground is built again at another
  height at each load, and the rover of Eve above breaks its wheels as it loads.
- [Auto Strut Fix](../../off-rails/auto-strut/README.md): a heavy rover bends as it loads, and its
  autostruts, rebuilt bent, fight each other and move it.
- [End-Stop Slide](../end-stop-slide/README.md): a wheel resting on its end-stop hides
  part of its load from its tyre, which then holds less, while the end-stop holds the vessel in jolts.

## The culprits

### A tyre has no static grip

A real tyre at rest holds without sliding, up to the limit of its grip. Below 1 m/s, VPP holds its tyre with a force
proportional to how fast it slides, with no memory of the way travelled: a force that lasts is only held while the
tyre slides. Brakes off, a rover coming to rest in a hollow turns on itself, about a degree a second. The fix sets an
anchor point under each wheel all but at rest, and a spring that pulls it back there; the tyre's grip still caps what
the spring passes on.

**→ Full chapter: [A tyre has no static grip](a-tyre-has-no-static-grip.md)**

## Checked

Each case has its page: the save it starts from, how to play it by hand, and what it shows without this fix, with
Phantom Slide and Tyre Lag alone, and with all three.

### A three-wheel rover parked across a slope

A rover of about 200 kg on three wheels, brakes on, parked across a slope of 3° on Eve: without this fix, it turns on
itself by a degree and a quarter every five minutes, and does not stop; with it, it stands still.

It is really slow: about 13° in an hour, nothing a player sees by looking at the rover. Only the heading on the navball,
circled in red below, gives it away, after a few minutes; the GIF shows the whole hour in 10 s.

![The three-wheel rover parked across a slope on Eve, for an hour](imgs/trike-turning.gif)

*KSP 1.12.5, KSP Community Fixes, the Ground fixes, Auto Strut Fix, Fixed Tuning, Damper Bounce and End-Stop Slide,
without this fix, Phantom Slide nor Tyre Lag: the save
[diag/WheelCreepTrikeEve.sfs](../../../ksp-auto-tests/wheels/wheel-creep/WheelCreepTrikeEve.sfs), brakes on, nothing
touched, a screenshot every 15 s for an hour from three minutes after loading, played 360 times faster; the time
elapsed is written on each frame.*

**→ Full chapter: [A three-wheel rover parked across a slope](checked/a-three-wheel-rover-parked-across-a-slope.md)**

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
- **The cases played without Fixed Tuning, Damper Bounce and End-Stop Slide.** Every figure on these pages was measured
  with them; the same cases, played with this fix alone, may hold less on wheels resting on their end-stops.

## Works best with

Keep [Terrain](../../ground/terrain/README.md), [Auto Strut](../../off-rails/auto-strut/README.md) and the
suspension fixes of the [wheels](../README.md) on with it, for the reasons given at the top of this page.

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
