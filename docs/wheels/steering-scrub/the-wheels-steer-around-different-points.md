# The wheels of a rover steer around different points

Part of [No More Workarounds](../../../README.md#wheels), [Steering Scrub](README.md#the-culprit): the culprit in full.

## What you see

A wide rover, or a crane, steered to full lock at low speed is held back, its tyres dragged sideways. On the crane of
the [checked page](checking/turning.md), the six tyres push sideways with 14.6 kN as it turns, for 3.2 kN once its
wheels steer around one point. On a vessel with three axles, the middle wheels steer although they have nothing to
steer for, and may change side as the load swings.

## What geometry asks for

A tyre rolls without being dragged when it goes the way it points. On a turning vessel, every point goes around the
centre of the turn: the axle of every wheel must pass through that centre. The angle of a wheel follows from its place:

```
tan(angle) = how far the wheel is ahead of the centre / how far it is beside it
```

The inner wheels, closer to the centre, steer more than the outer ones; the front and the rear steer to opposite sides;
a wheel level with the centre does not steer. The tightest turn is set by the inner wheels at their maximum angle: when
all of them steer by the same maximum, the centre lies, from the middle of the vessel, at

```
half its width + half its wheelbase / tan(maximum angle)
```

## In the code

`ModuleWheelSteering.findTurnCenter` places the centre of the turn (KSP 1.12.5, decompiled, shortened):

```csharp
tPivot = fwdAxis * length;
tOrt = Quaternion.AngleAxis(Mathf.Abs(steerAngle), ...) * leftAxis * Mathf.Sign(steerAngle);
h = length * (1f / Mathf.Tan(Mathf.Abs(steerAngle) * ((float)Math.PI / 180f)));
tCenter = CoM + tPivot + tOrt * h;
```

`length` is the distance along the vessel from the centre of mass to its farthest wheel, 1 m at least, and `steerAngle`
the stick times `steeringRange`, a value of the wheel's config. Neither the width of the vessel nor the slider of the
wheel's maximum angle is there. `updateSteering` then turns each wheel towards that centre:

```csharp
if (CoMfwdLength > 0f)
{
    steerAngle = 0f - steerAngle;
}
...
return Mathf.Clamp(steerAngle / wheel.maxSteerAngle, -1f, 1f);
```

Two faults follow:

- **Each wheel is cut on its own.** At full lock, the centre may fall beside the inner wheels, or between the wheels:
  the angle asked for is beyond `maxSteerAngle`, the wheel stops there, and the others still point at a centre it cannot
  reach.
- **The side comes from the centre of mass.** `CoMfwdLength` is how far the wheel is ahead of the centre of mass: a
  wheel just ahead of it steers one way, a wheel just behind it the other way, wherever the centre of the turn is. The middle
  wheels of a crane, level with its centre of mass, change side as its load swings.

## What the mod changes

A postfix on `updateSteering` replaces the angle it returns. The centre is worked out once per vessel and per physics
step, from the place, the maximum angle at that moment and the steering setting of every wheel, as told in
[The fix](README.md#the-fix); each wheel is then given the angle of the formula above, its side with it. The speed at
which a wheel turns towards its angle, and how its maximum angle drops with its speed, stay those of the game.
