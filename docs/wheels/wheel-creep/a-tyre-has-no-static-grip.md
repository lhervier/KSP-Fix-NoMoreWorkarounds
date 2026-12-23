# A tyre has no static grip

Part of [No More Workarounds](../../../README.md#wheels), [Wheel Creep](README.md#the-culprits): a culprit that makes
vessels turn.

A real tyre at rest holds without sliding, up to the limit of its grip. VPP's only holds while it slides: it has no
memory of the way travelled.

## How VPP holds a slow tyre

Below about 1 m/s at the contact, VPP holds the tyre with two forces, added to those of friction:

- **the surface force**: the share of the weight carried by the wheel that would take it down the slope, pushed up the
  slope, full below 0.5 m/s and gone at 1 m/s;
- **the stopping force**: half the contact's velocity, times the carried mass, cancelled in one step; a brake
  proportional to the slide.

The surface force holds the slope the wheel sees. Whatever it misses is only held by the stopping force: uneven
ground, where each wheel sees its own slope and the wheels push against each other; a vessel that weighs more on a
wheel than its suspension says; a part that pushes. But the stopping force is zero without a slide: to hold a force
that lasts, the tyre has to slide, at a constant speed, and all the faster as the force is large. There is no balance
at rest.

## Why KSP suffers from it

The fault is VPP's, not KSP's. But KSP leaves its rovers for hours on the uneven ground of celestial bodies, brakes on
or off, where the slightest steady slide ends up showing.

## What you see

Parked across a slope, brakes on, a light rover slowly turns on itself, and does not stop: its tyres give way a little
at every physics step.

![A trike parked across a slope on Eve, brakes on, turning on itself for an hour](imgs/trike-turning.gif)

*KSP 1.12.5, KSP Community Fixes, this mod with `enabled = false` in its `WheelCreep` node: a rover of about 200 kg on
three wheels, parked across a slope on Eve, brakes on, nothing touched, a screenshot every 15 s for an hour, played
360 times faster; the heading on the navball, circled in red, goes from 071° to 055° ([the page of this
case](checking/parked-trike.md)).*

Brakes off, wheels straight, a rover rolling in a hollow climbs the other side, stops, and rolls back. As it stops, it
pivots on itself, by about a degree a second, while its centre has almost no speed left.

Measured on Eve, on a rover of 14 t, with this mod and this fix turned off: it turns by 8.7° in 25 s, 2.0° of them
during the two seconds it goes through rest ([Checked](checking/released-rover.md)). Once it rolls faster again, at
more than 0.8 m/s, it hardly turns any more. A natural turn is all the faster as the vessel rolls fast; this one turns
mostly at rest. Its straight wheels skid sideways, in opposite directions at the front and at the back, and the tyre
only resists in proportion to that speed.

At the wheel, it really shows: at low speed, the rover turns on its own, without touching the steering. It was while
driving a rover that this fault was noticed, and that the search for it began.

## In the code

In `VehiclePhysics.VehicleBase.CalculateLocalFrame`, the surface force, faded out between 0.5 and 1 m/s, then the
stopping force, proportional to the contact's velocity (`tireImpulseRatio` is 0.5):

```csharp
float surfaceForceWeight = Mathf.InverseLerp(1f, 0.25f, wheel.wheelVelocity.sqrMagnitude);
...
Vector3 verticalForce = gravity.Up * wheel.hit.force / upDotNormal;
wheel.surfaceForce = verticalForce - Vector3.Project(verticalForce, wheel.hit.normal);
...
wheel.localSurfaceForce *= surfaceForceWeight;
...
float supportedMass = (wheel.hit.force + wheel.wheelCol.runtimeExtraDownforce) * (1f / gravity.Magnitude);
...
Vector2 impulseForce = (0f - tireImpulseRatio) * supportedMass * wheel.localWheelVelocity / Time.deltaTime;
wheel.externalTireForce = impulseForce + wheel.localSurfaceForce;
```

No term holds the way travelled: at zero speed, the stopping force is zero.

## What the fix changes

The fix gives the tyre the memory it lacks: one spring per wheel, towards an anchor point. The `WheelCreep`
setting of the mod's `settings.cfg` file turns this fix off.

### The anchor

When a wheel's contact all but stops, the fix sets an anchor where it is. As long as it stays all but at rest, the fix
adds up the way the contact travels from the anchor, and adds to the force VPP asks of the tyre a spring that pulls it
back there: the mass carried by the wheel, divided by the square of 0.15 s. The spring holds sideways, always; along
the wheel, only while it brakes, since a free wheel must be able to roll.

"All but at rest": a slide under 5 cm/s, the anchor in full; above, it fades, and is gone at 10 cm/s. For a free
wheel, only the sideways slide counts, not the rolling. Like VPP's surface force, the anchor also fades when the
contact passes 0.5 m/s, and is gone at 1 m/s. A contact that slides fast is left to VPP, as without the fix: a
landing, a skid, a turn are no forces that last.

### The tyre stays the judge

The anchor has no limit of its own: the tyre's grip caps what it passes on. When the tyre does not pass on all the
force the anchor asks for, the fix moves the anchor closer so that it only asks for what the tyre passed on: the tyre
skids, and grips again where it stops. A reaction wheel stronger than the grip therefore still turns the rover, as
without the fix. A gap of less than 2 % between the force asked and the force passed on is only the rounding of VPP's
tyre computation: the anchor is not moved for so little, otherwise it would only ever shrink, and the vessel would
creep.

### It needs Tyre Lag

The anchor's spring goes through the smoothing VPP applies to the tyre force: it acts with the wheel's lag. On the
LT-05 leg, which answers a second late, it would make a small probe swing on itself without end (see
[Tyre Lag](../tyre-lag/a-leg-answers-a-second-late.md#regression-without-this-fix-the-little-probe-that-swings)). With
`enabled = false` in the `TyreLag` node, the fix installs the anchor all the same, and says so in `KSP.log` when the
game starts.

### It needs Phantom Slide

The way travelled is read in the contact's velocity that VPP reads. With the phantom velocity of
[Phantom Slide](../phantom-slide/a-tyre-fights-a-slide-that-does-not-exist.md), each anchor would add up its wheel's, a
slide that does not exist: the wheels would pull against each other, until their tyres ran out of grip. With
`enabled = false` in the `PhantomSlide` node, the fix installs the anchor all the same, and says so in `KSP.log` when
the game starts.

### What you get

With this mod, the rover of Eve, brakes released, never turns by more than 0.6°, instead of 8.7° in 25 s, and no longer
pivots as it stops ([Checked](checking/released-rover.md)). That half degree is normal: it comes from the curvature of
the ground, which the wheels follow as they climb and come down the hollow. Parked across a slope, brakes on, the trike
no longer turns at all ([Checked](checking/parked-trike.md)).

## In the fix's code

Everything is in [Src/Wheels/WheelCreep/TyreStaticGrip.cs](../../../Src/Wheels/WheelCreep/TyreStaticGrip.cs).

A postfix of `VehicleBase.CalculateLocalFrame`, once VPP has worked out the force it asks of the tyre, moves the
anchor on and adds its spring:

```csharp
Vector2 slide = wheel.localWheelVelocity;
bool braking = HoldWhenBraking && wheel.brakeTorque > 0f;
float sliding = braking ? slide.magnitude : Mathf.Abs(slide.x);
float fade = Mathf.InverseLerp(ReleaseSpeed, HoldSpeed, sliding) *
    Mathf.InverseLerp(1f, 0.25f, wheel.wheelVelocity.sqrMagnitude);
...
float stiffness = wheel.hit.force / gravity / (SpringTime * SpringTime);
anchor.offset.x += slide.x * Time.deltaTime;
...
anchor.gain = stiffness * fade;
anchor.force = -anchor.gain * anchor.offset;
wheel.externalTireForce += anchor.force;
```

A prefix of `VehicleBase.ApplyTireForce`, once the tyre has worked out what it passes on (`tireForce`) of what was
asked of it (`externalTireForce`), moves the anchor closer when it falls short by more than the rounding (`Reseat`):

```csharp
float anchorPassed = passed - (asked - anchorForce);
float sign = Mathf.Sign(anchorForce);
float shortfall = Mathf.Abs(anchorForce) - anchorPassed * sign;
if (shortfall <= Mathf.Max(ReseatTolerance, ReseatShare * Mathf.Abs(asked)))
{
    return offset;
}
moved = true;
return anchorPassed * sign <= 0f ? 0f : -anchorPassed / gain;
```
