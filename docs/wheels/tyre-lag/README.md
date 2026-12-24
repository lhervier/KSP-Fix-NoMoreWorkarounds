# Tyre Lag

Part of [No More Workarounds](../../../README.md#wheels), [Wheels](../README.md): a fix of how late a tyre answers a
slide.

> **In KSP, the tyre of the LT-05 landing leg answers a slide a second late.** A probe on three LT-05, struck from the
> side, slides as on ice, then its own tyres throw it back, to and fro.

![A probe on three LT-05 legs struck from the side by a piston, on stock](imgs/struck-probe.gif)

*KSP 1.12.5, KSP Community Fixes, without this mod: the probe of [the checked page](checking/struck-probe.md), 0.54 t on
three LT-05 legs, struck from the side by a piston, in real time. The camera aims at the piston, which stands still. The
probe slides away, then comes back against the plate: nothing pushes it back but its own tyres.*

The cause: Vehicle Physics Pro (VPP), the wheel library of KSP, smooths the tyre force before applying it, with a lag
that each wheel sets. Every wheel and leg of KSP lags about a tenth of a second, but the LT-05 leg, whose config sets
a lag of about a second (see [The culprits](#the-culprits)). This fix gives every wheel at least the response of the
stock wheels.

## The culprits

### The LT-05 leg answers a second late

VPP smooths the tyre force before applying it: the force applied follows the tyre's with a lag that each wheel sets.
Every wheel and leg of KSP lags about a tenth of a second, but one: the config of the LT-05 landing leg sets a lag
of about a second, which means nothing physically. Its tyre hardly holds a slide that starts, and keeps pushing a
vessel that has already stopped: a probe on three LT-05, struck from the side, slides away, then is thrown back. And
the spring of [Wheel Creep](../wheel-creep/README.md), acting that late, would make that probe swing on itself
without end. The fix gives every wheel at least the response of the stock wheels.

**→ Full chapter: [The LT-05 leg answers a second late](a-leg-answers-a-second-late.md)**

## Checked

Measured on stock, then with this mod as installed, in an install with KSP Community Fixes.

- **A probe struck by a piston**: 0.54 t on three LT-05 legs, struck three times from the side at 4 m/s. On stock,
  its tyres push the most three to four tenths of a second after the blow; its feet slide by 0.55 to 1.12 m, then
  are thrown back by about half a metre. With this mod, they push the most within a tenth of a second; its feet stop
  after 25 cm and do not come back.

  **→ Full chapter: [Checking the culprit: a probe struck by a piston](checking/struck-probe.md)**

The saves, the scripts and the `KSP.log` of every session are in
[the runs of Tyre Lag](../../../ksp-auto-tests/wheels/tyre-lag/README.md).

## Limits

Feet that grip can also trip: struck hard enough, a probe on LT-05 legs falls over with this fix, where on stock it
slides on and stays up ([the same page](checking/struck-probe.md#a-harder-blow)).

[Wheel Creep](../wheel-creep/README.md) needs this fix: its anchor's spring goes through VPP's smoothing, and on a
wheel set as slowly as the LT-05, it makes a light vessel swing on itself, wider and wider. With `enabled = false` in
this fix's node and Wheel Creep on, `KSP.log` warns about it when the game starts.

## Work in progress

- **Wheels from other mods set to answer slowly.** The fix raises them to the response of the stock wheels, as it does
  the LT-05: a wheel its author tuned on a slow response may grip or roll differently. Drive or land a vessel on such
  wheels, with this fix, then without.

## Settings

Its `TyreLag` node in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, read once, when
KSP starts:

```
// Every tyre answers a slide as fast as the stock wheels do; on stock, the LT-05 leg's, and those of other mods set
// as slowly, about a second late. Writes one line when installed, none afterwards.
TyreLag
{
    enabled = true
    logLevel = Info
}
```
