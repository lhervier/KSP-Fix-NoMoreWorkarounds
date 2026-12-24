# The LT-05 leg answers a second late

Part of [No More Workarounds](../../../README.md#wheels), [Tyre Lag](README.md#the-culprits): a culprit without
whose fix the static grip of [Wheel Creep](../wheel-creep/README.md) would make small probes swing.

A real tyre answers a slide at once. VPP's answers with a lag that each wheel sets: about a tenth of a second for every
wheel and leg of KSP, but one, the LT-05 miniature landing leg, which answers a second late. Physically, that means
nothing.

## How VPP smooths the tyre force

Before applying the tyre force, VPP smooths it: at each physics step, the force applied only goes part of the way
towards the force the tyre worked out, `tireForceSharpness` times the step's length. The force applied therefore
follows the tyre's with a lag of about 1 / `tireForceSharpness` seconds.

KSP turns this smoothing on for all its wheels, and gives each one the `tireForceSharpness` of its part: 10 by default,
a lag of about 0.1 s. A single part changes that value in its `.cfg`: the LT-05, at 1, about a second.

## Why KSP suffers from it

A force that comes a second too late still pushes a vessel that has already changed its motion. On the LT-05, a leg
made for light probes, the tyre therefore holds the probe out of step: it lets it slide, then pushes it when it has
already stopped.

## What you see

A probe standing on three LT-05, struck from the side, slides away as on ice while the force of its tyres builds up.
When it stops, they are still pushing: they throw it back, and are late again to stop it.

![A probe on three LT-05 legs struck from the side by a piston, on stock](imgs/struck-probe.gif)

*KSP 1.12.5, KSP Community Fixes, without this mod: the probe of [the checked page](checking/struck-probe.md), in real
time. The camera aims at the piston, which stands still.*

The save, how to play it by hand and what it measures, on stock and with this mod:
[Checking the culprit: a probe struck by a piston](checking/struck-probe.md).

## In the code

In `VehiclePhysics.VehicleBase.ApplyTireForce`, the smoothing, which KSP turns on for all wheels (`ModuleWheelBase`):

```csharp
if (tireForceSmoothing)
{
    wheel.tireForce.x = Mathf.Lerp(wheel.lastTireForce.x, wheel.tireForce.x, tireForceSharpness * Time.deltaTime);
    wheel.tireForce.y = Mathf.Lerp(wheel.lastTireForce.y, wheel.tireForce.y, tireForceSharpness * Time.deltaTime);
}
wheel.lastTireForce = wheel.tireForce;
```

In `ModuleWheelBase`, the default value, then `wheelSetup`, which hands it to VPP:

```csharp
public float tireForceSharpness = 10f;
...
wheel.tireForceSharpness = tireForceSharpness;
```

And in `GameData/Squad/Parts/Utility/landingLegLT-5/landingLegLT-5.cfg`, module `ModuleWheelBase`, the only part of KSP
that changes this value:

```
tireForceSharpness = 1
```

## Regression without this fix: the little probe that swings

The static grip of [Wheel Creep](../wheel-creep/a-tyre-has-no-static-grip.md) adds to the tyre force a spring towards
an anchor point. That spring goes through the smoothing, like the rest: it acts late. A late spring still pushes when
the vessel is already coming back towards it, and gives it energy at each swing instead of taking some away.

With Wheel Creep and without this fix, a small probe standing on three LT-05, still at first, starts turning on
itself, one way then the other, wider and wider.

What holds the tyre back is VPP's stopping force (half the contact's velocity, times the carried mass, cancelled in one
step); what pulls it back is the anchor's spring (the carried mass, divided by the square of 0.15 s). Both go through
the smoothing. The whole stays stable as long as the stopping force wins over the lag:

```
tireForceSharpness × 0.5 × 0.15² / step length > 1
```

The carried mass and the width of the wheels cancel out: the condition only depends on the wheel's smoothing and on the
step's length. At KSP's normal step (0.02 s), it asks for a `tireForceSharpness` of at least about 1.8:

- at 10, the value of every wheel of KSP but the LT-05, the margin is 5.6; with physics warp ×4, where the step becomes
  0.08 s, it is still 1.4;
- at 1, the LT-05 is below: the anchor makes it swing, whatever vessel it carries.

With `enabled = false` in the `TyreLag` node of `settings.cfg` and Wheel Creep left on, `KSP.log` warns about it when the
game starts: "WheelCreep without TyreLag: a light vessel on LT-05 legs may swing on itself".

## What the fix changes

The fix gives every wheel whose smoothing is slower than that of KSP's wheels the smoothing of those wheels, 10, before
KSP hands it to VPP. In the game, only the LT-05 changes; a wheel from another mod set more slowly changes too.
`tireForceSharpness` is read from the part's `.cfg` and never saved: the change lasts as long as the part, and only
while the fix is installed. The `TyreLag` setting of the mod's `settings.cfg` file turns this fix off.

With it, the tyres of the probe push the most less than a tenth of a second after the blow, and its feet stop after
25 cm ([Checked](checking/struck-probe.md)).

## In the fix's code

Everything is in [Src/Wheels/TyreLag/TyreResponse.cs](../../../Src/Wheels/TyreLag/TyreResponse.cs): a prefix of
`ModuleWheelBase.wheelSetup`, where KSP hands the wheel's settings to VPP.

```csharp
if (__instance.tireForceSharpness < LeastSharpness)
{
    __instance.tireForceSharpness = LeastSharpness;
}
```
