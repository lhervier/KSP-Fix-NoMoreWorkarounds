# Tyre Lag

Part of [No More Workarounds](../../../README.md#wheels), [Wheels](../README.md): a fix of how late a tyre answers a
slide.

> **In KSP, the tyre of the LT-05 landing leg answers a slide a second late.** A light probe on three LT-05, struck
> from the side, moves out of step with the blow, and tips over.

![A probe on three LT-05 legs struck from the side by a piston](imgs/probe-kick.gif)

*KSP 1.12.5, KSP Community Fixes, the Ground fixes, Auto Strut Fix, Fixed Tuning, Damper Bounce, End-Stop Slide and
[Phantom Slide](../phantom-slide/README.md), without this fix nor [Wheel Creep](../wheel-creep/README.md): a probe of
100 kg on three LT-05 legs, struck from the side by a piston
([how](a-leg-answers-a-second-late.md#what-you-see)).*

The cause: Vehicle Physics Pro (VPP), the wheel library of KSP, smooths the tyre force before applying it, with a lag
that each wheel sets. Every wheel and leg of KSP lags about a tenth of a second, but the LT-05 leg, whose config sets
a lag of about a second (see [The culprits](#the-culprits)). This fix gives every wheel at least the response of the
stock wheels.

## The culprits

### The LT-05 leg answers a second late

VPP smooths the tyre force before applying it: the force applied follows the tyre's with a lag that each wheel sets.
Every wheel and leg of KSP lags about a tenth of a second, but one: the config of the LT-05 landing leg sets a lag of
about a second, which means nothing physically. Its tyre keeps pushing a vessel that already moved on: a light probe on
three LT-05, struck from the side, moves out of step with the blow. And the spring of
[Wheel Creep](../wheel-creep/README.md), acting that late, would make that probe swing on itself without end. The fix
gives every wheel at least the response of the stock wheels.

**→ Full chapter: [The LT-05 leg answers a second late](a-leg-answers-a-second-late.md)**

## Limits

[Wheel Creep](../wheel-creep/README.md) needs this fix: its anchor's spring goes through VPP's smoothing, and on a
wheel set as slowly as the LT-05, it makes a light vessel swing on itself, wider and wider. With `enabled = false` in
this fix's node and Wheel Creep on, `KSP.log` warns about it when the game starts.

## Work in progress

- **No checked case of its own.** The probe struck by a piston is shown on the
  [full chapter](a-leg-answers-a-second-late.md#what-you-see), its save and how to play it by hand, but has no
  *Checked* page yet: without this fix, then with it.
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
