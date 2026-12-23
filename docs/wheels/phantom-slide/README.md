# Phantom Slide

Part of [No More Workarounds](../../../README.md#wheels), [Wheels](../README.md): a fix of what a tyre reads to know
whether it slides.

> **In KSP, a heavy vessel parked on its wheels never quite stands still.** Brakes on, a vessel of many parts creeps
> slowly sideways, always in the same direction, though no tyre is near the limit of its grip.

![A crane parked on the Mun, brakes on, for fifteen minutes](imgs/crane-sliding.gif)

*KSP 1.12.5, KSP Community Fixes, without this mod: the crane of [the checked page](checking/parked-crane.md), time
warped three hours for the light, then brakes on, nothing touched, for fifteen minutes, played 120 times faster. The
camera follows the crane and keeps its heading: the ground slides under it, and the crane turns. It moves by 3.1 m, at
3.5 mm/s, and turns by 27°.*

The cause: on a vessel of many parts, the velocity each tyre of Vehicle Physics Pro (VPP), the wheel library of KSP,
reads holds a phantom velocity left by the joints: the tyres fight a slide that does not exist, and the parked vessel
creeps (see [The culprits](#the-culprits)). This fix gives each tyre the velocity of its wheel as the physics really
moved it.

This fix works alone, but without three other fixes of this mod, this fault is drowned in larger errors of the same
vessels. This mod has all three:

- [Terrain](../../ground/terrain/README.md): the ground is built again at another height at each load.
- [Auto Strut Fix](../../off-rails/auto-strut/README.md): a heavy rover bends as it loads, and its autostruts, rebuilt
  bent, fight each other and move it.
- [End-Stop Slide](../end-stop-slide/README.md): a wheel resting on its end-stop hides part of its load from its tyre,
  which then holds less, while the end-stop holds the vessel in jolts.

## The culprits

### A tyre fights a slide that does not exist

A vessel is made of parts held together by joints. When those joints carry a lasting load, such as the weight of a
parked vessel, the physics pulls them back together at each step by moving the parts a little, then takes that
correction out of the velocity it gives back. Each part's velocity keeps a small steady offset that moves nothing, of
opposite signs on parts pushing against each other. VPP reads the tyre's slide from that velocity: each tyre answers
a slide that is not there, and the vessel creeps, brakes on, though no tyre is near the limit of its grip. The
fix gives the tyre the velocity of its contact as the wheel really moved, from its pose at this step and the step
before.

**→ Full chapter: [A tyre fights a slide that does not exist](a-tyre-fights-a-slide-that-does-not-exist.md)**

## Checked

Measured on stock, then with this mod as installed, in an install with KSP Community Fixes.

- **A crane parked on the Mun**: 33 t on six wheels, a tanker hanging from it, brakes on, nothing touched. On stock, it
  slides at 1.27 mm/s, always the same way, without end: nearly eight centimetres a
  minute. With this mod, once the tanker has
  stopped swinging, it moves by less than a tenth of a millimetre in four minutes.

  **→ Full chapter: [Checking the culprit: a crane parked on the Mun](checking/parked-crane.md)**

The saves, the scripts and the `KSP.log` of every session are in
[the runs of Phantom Slide](../../../ksp-auto-tests/wheels/phantom-slide/README.md).

## Limits

[Wheel Creep](../wheel-creep/README.md) needs this fix: its anchors add up the way the contact travels, as the tyre
reads it, and with the phantom velocities the wheels of a parked vessel would pull against each other. With
`enabled = false` in this fix's node and Wheel Creep on, `KSP.log` warns about it when the game starts.

## Works best with

Keep [Terrain](../../ground/terrain/README.md), [Auto Strut](../../off-rails/auto-strut/README.md) and the
suspension fixes of the [wheels](../README.md) on with it, for the reasons given at the top of this page.

## Settings

Its `PhantomSlide` node in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, read once, when
KSP starts:

```
// The tyres read how fast their contact slides from how the physics really moved the wheel over the last step, so
// that a heavy parked vessel of many parts no longer creeps with its brakes on; on stock, from the wheel's Rigidbody
// velocity, which the joints fill with velocities that move nothing. Writes one line when installed, none afterwards.
PhantomSlide
{
    enabled = true
    logLevel = Info
}
```
