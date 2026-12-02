# Third culprit: the LT-05 leg answers a second late

Part of [No More Workarounds](../../../README.md#wheels), [the culprits](README.md#the-culprits): a culprit without
whose fix the second culprit's static grip would make small probes swing.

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
made for light probes, the tyre therefore holds the probe out of step: it lets it slide, then pushes it when it is
already leaning.

## What you see

A light probe standing on three LT-05, struck from the side, lags behind the blow: its tyres hold it out of step, and
its motion looks out of phase with what struck it.

![A probe on three LT-05 struck by a piston, without this fix](imgs/probe-kick.gif)

*KSP 1.12.5, KSP Community Fixes, the Ground fixes, Auto Strut Fix, Fixed Tuning, Damper Bounce and End-Stop Slide, this
fix installed
with `tyreRespondsInTime = false` and `staticGrip = false`: the save
[diag/WheelCreepProbePiston.sfs](../../../ksp-auto-tests/wheels/wheel-creep/WheelCreepProbePiston.sfs), the piston's target extension set to the maximum.*

## Seeing it

The Breaking Ground (the piston) and Making History (the pusher's tank) expansions are needed. With the save
[diag/WheelCreepProbePiston.sfs](../../../ksp-auto-tests/wheels/wheel-creep/WheelCreepProbePiston.sfs), in a sandbox game:

1. Load the save: a probe on three LT-05, and next to it, a tank lying on the ground that carries a piston pointed at
   it.
2. Open the piston's window (right click) and set its "Target Extension" to the maximum: the piston's travel is limited
   so that it strikes the probe and stops right after.
3. Watch the probe.
4. Quit KSP, set `tyreRespondsInTime = false` and `staticGrip = false` in
   `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, start KSP again, and do it again. Without `staticGrip = false`,
   the static grip would make the probe swing even before the blow (see below).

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

The static grip of the [second culprit](a-tyre-has-no-static-grip.md) adds to the tyre force a spring towards an anchor
point. That spring goes through the smoothing, like the rest: it acts late. A late spring still pushes when the vessel
is already coming back towards it, and gives it energy at each swing instead of taking some away.

With the static grip and without this fix, a probe of 100 kg standing on three LT-05, still at first, starts turning on
itself, one way then the other, harder and harder: the turning speed doubles about every 4 s, up to ±10°/s, ±5° either
way, one swing every 3 s, which never stops. Without the anchor, the same swing dies out in 5 s.

![A probe on three LT-05 swinging on itself, the static grip on without this fix](imgs/probe-swing.gif)

*KSP 1.12.5, KSP Community Fixes, the Ground fixes, Auto Strut Fix, Fixed Tuning, Damper Bounce and End-Stop Slide, this
fix installed
with `tyreRespondsInTime = false` and `staticGrip = true`: the save
[diag/WheelCreepProbeRunway.sfs](../../../ksp-auto-tests/wheels/wheel-creep/WheelCreepProbeRunway.sfs), once the swing has set in.*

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

To see it: with `tyreRespondsInTime = false` and `staticGrip = true` in `settings.cfg`, load the save
[diag/WheelCreepProbeRunway.sfs](../../../ksp-auto-tests/wheels/wheel-creep/WheelCreepProbeRunway.sfs), the probe alone on the runway, and watch it for a
minute. `KSP.log` warns about it when the game starts: "Tyre static grip without the tyre response fix
(tyreRespondsInTime): a light vessel on LT-05 legs may swing on itself".

## What the fix changes

The fix gives every wheel whose smoothing is slower than that of KSP's wheels the smoothing of those wheels, 10, before
KSP hands it to VPP. In the game, only the LT-05 changes; a wheel from another mod set more slowly changes too.
`tireForceSharpness` is read from the part's `.cfg` and never saved: the change lasts as long as the part, and only
while the fix is installed. The setting `tyreRespondsInTime = false` of the file `settings.cfg` turns this part of the
fix off.

![The same probe struck by the same piston, with this fix](imgs/probe-kick-modded.gif)

*As above, with this fix at its default settings: the same save, the same blow of the piston.*

## In the fix's code

Everything is in [Src/Wheels/WheelCreep/TyreResponse.cs](../../../Src/Wheels/WheelCreep/TyreResponse.cs): a prefix of
`ModuleWheelBase.wheelSetup`, where KSP hands the wheel's settings to VPP.

```csharp
if (__instance.tireForceSharpness < LeastSharpness)
{
    __instance.tireForceSharpness = LeastSharpness;
}
```
