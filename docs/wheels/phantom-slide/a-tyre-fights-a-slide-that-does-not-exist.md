# A tyre fights a slide that does not exist

Part of [No More Workarounds](../../../README.md#wheels), [Phantom Slide](README.md#the-culprits): a culprit that makes
vessels creep.

To know whether a tyre slides, VPP reads the velocity of the wheel's body. On a vessel made of several parts, that
velocity lies: it holds a velocity that moves nothing.

## What VPP reads to know whether the tyre slides

At each step, VPP works out the velocity of the tyre's contact point on the ground from the velocity of the wheel's
rigid body, the one Unity's physics gives back. All the tyre's work depends on it: below about 1 m/s, the force that
holds it is proportional to that velocity ([Wheel Creep](../wheel-creep/a-tyre-has-no-static-grip.md)); above, friction follows the
slide. A wrong velocity is a tyre that pushes for nothing.

## The phantom velocities

A KSP vessel is made of parts linked by joints. Under a load, a joint drifts a little from its position, and the
physics corrects it at each step, in two passes:

- **the position iterations** solve the joints and the contacts with a correction term, which brings the parts back
  where their joints want them; the parts move with that velocity, correction included;
- **the velocity iterations** run the same computation again without the correction term; that velocity is the one
  the physics gives back.

The correction therefore moves the parts, but does not show in their velocity. On a joint that carries a steady load,
such as the weight of a parked vessel, the correction comes back at every step, always the same: the part's velocity
keeps a steady offset from its true motion. Two parts pushing against each other have opposite offsets: they cancel
out over the whole vessel, not part by part.

Measured on a crane of 33 t on the Mun, brakes on, at rest for a long time: one wheel really moves forward at
0.38 mm/s while its velocity says 1.71 mm/s; another moves at 0.34 mm/s while its velocity says −2.60 mm/s. The two
wheels move together, and their velocities report two opposite slides, steady from one step to the next.

## Why KSP suffers from it

VPP is written for a car made of a single rigid body: without joints, the body's velocity is its motion. KSP does it
differently: each wheel is a VPP vehicle of its own, on its own part, linked to the rest by joints that carry the
vessel's weight. Each wheel inherits the phantom velocity of its part, and its tyre takes it for a slide.

## What you see

Parked with its brakes on, a heavy vessel of many parts drifts slowly, at a constant speed, always in the same
direction. Too slowly to notice at a glance: the Mun crane slides at 1.1 mm/s, but after twenty minutes it has moved
more than a metre.

![The Mun crane, brakes on, drifting sideways for twenty minutes](imgs/crane-without-fix.gif)

*KSP 1.12.5, KSP Community Fixes, the Ground fixes, Auto Strut Fix, Fixed Tuning, Damper Bounce and End-Stop Slide,
without this fix:
the crane of 33 t of the save
[diag/PhantomSlideCraneMun.sfs](../../../ksp-auto-tests/wheels/phantom-slide/PhantomSlideCraneMun.sfs), brakes on,
Parking Brake released. Twenty minutes, sped up about 200 times; the camera follows the crane, so the ground seems to slide: watch
the rock on the right. It drifts at 1.12 mm/s, never speeding up or slowing down, sideways to its left: 1.32 m in
19 min 30 s, turning by 3.3°. The shadow moves a little too: the sun rises during these twenty minutes.*

This is no lack of grip: no tyre of the crane uses more than a quarter of its own (next chapter). Below 1 m/s, a
tyre's force follows the slide it reads. The vessel finds its balance when its tyres hold the slope; with the phantom
velocity, they hold it while the vessel really slides, at a constant speed.

## Seeing it

[KSP Diag - Suspension](https://github.com/lhervier/KSP-Diag-Suspension) shows, wheel by wheel, the tyre's force and the
share of its grip it uses (column *Used*). With the save [diag/PhantomSlideCraneMun.sfs](../../../ksp-auto-tests/wheels/phantom-slide/PhantomSlideCraneMun.sfs),
without this fix:

1. Load the save; with Parking Brake installed, release it.
2. Show the Diag's window (Mod+F6), and scroll its list down to the six wheels.
3. Wait three minutes, for the tanker hanging from the crane to stop swinging.

![KSP Diag - Suspension on the crane, without this fix](imgs/diag-used-without-fix.png)

*KSP 1.12.5, KSP Community Fixes, the Ground fixes, Auto Strut Fix, Fixed Tuning, Damper Bounce, End-Stop Slide and KSP
Diag -
Suspension, without this fix: the crane of the save, three minutes after loading.*

The tyres are far from letting go, and yet the crane slides. With this fix, the tyres are at the same point, and the
crane no longer slides:

![KSP Diag - Suspension on the crane, with this fix](imgs/diag-used-with-fix.png)

*As above, with this fix.*

## In the code

In `VehiclePhysics.VehicleBase.CalculateLocalFrame`, the contact's velocity comes from the wheel:

```csharp
wheel.wheelVelocity = wheel.wheelCol.GetTangentVelocity(wheel.hit.point, wheel.hit.normal, wheel.hit.collider.attachedRigidbody);
wheel.localWheelVelocity.y = Vector3.Dot(wheel.hit.forwardDir, wheel.wheelVelocity);
wheel.localWheelVelocity.x = Vector3.Dot(wheel.hit.sidewaysDir, wheel.wheelVelocity);
```

and `VPWheelCollider.GetTangentVelocity` reads it in the velocity of the wheel's rigid body:

```csharp
Vector3 pointVelocity = m_rigidbody.GetPointVelocity(contactPoint);
if (surfaceRigidbody != null)
{
    pointVelocity -= surfaceRigidbody.GetPointVelocity(contactPoint);
}
return pointVelocity - Vector3.Project(pointVelocity, surfaceNormal);
```

The physics is PhysX's, whose source for version 4.1, the one of Unity 2019, is public. Each row of a joint has two
constants: with the correction term (`geomError`), and without it (`forInternalUse`, zero for a joint)
([DyConstraintSetup.cpp](https://github.com/NVIDIAGameWorks/PhysX/blob/4.1/physx/source/lowleveldynamics/src/DyConstraintSetup.cpp)
and [DySolverConstraint1D.h](https://github.com/NVIDIAGameWorks/PhysX/blob/4.1/physx/source/lowleveldynamics/src/DySolverConstraint1D.h)):

```cpp
rows[i].forInternalUse = rows[i].flags & Px1DConstraintFlag::eKEEPBIAS ? rows[i].geometricError : 0;
...
constant = recipResponse * (c.velocityTarget - geomError*recipdt);
unbiasedConstant = recipResponse * (c.velocityTarget - c.forInternalUse*recipdt);
```

The last position iteration replaces each row's constant with the one without correction; the velocity that will move
the bodies is then set aside, and the velocity iterations go on without the correction
([DySolverControl.cpp](https://github.com/NVIDIAGameWorks/PhysX/blob/4.1/physx/source/lowleveldynamics/src/DySolverControl.cpp)
and [DySolverConstraints.cpp](https://github.com/NVIDIAGameWorks/PhysX/blob/4.1/physx/source/lowleveldynamics/src/DySolverConstraints.cpp)):

```cpp
c.constant = c.unbiasedConstant;
...
Cm::SpatialVector& motionVel = motionVelocityArray[baIdx];
motionVel.linear = atom.linearVelocity;
motionVel.angular = atom.angularState;
```

The bodies move with `motionVel`; the velocity given back is the one of the iterations that follow, without the
correction.

## What the fix changes

The tyre reads its contact's velocity in the wheel's true motion: the position and orientation of its body at this
step and at the step before, divided by the step's length. That is the velocity the physics really integrated,
correction included. The fix rewrites nothing in the physics: only what VPP reads changes.

VPP reads the velocity the physics gives back, without the joints' correction (`VPWheelCollider.GetTangentVelocity`):

```csharp
Vector3 pointVelocity = m_rigidbody.GetPointVelocity(contactPoint);
```

The fix gives it instead the way the wheel really travelled during the step (`PoseMotion.OriginVelocity`; the rotation
is read the same way):

```csharp
velocity = (pose.origin - pose.lastOrigin) / dt;
```

- The position is taken at the body's origin, not at its centre of mass, which KSP moves when it unpacks a vessel: the
  velocity of the centre of mass follows from the rotation.
- Without a position at the step before (first step, skipped step, shift of the floating origin, Krakensbane moving the
  world), the tyre reads Unity's velocity, as without the fix.
- A velocity more than 0.5 m/s away from Unity's is that of a vessel the game moved, not the physics: the tyre then
  reads Unity's velocity for that step.

On the crane, brakes on, Parking Brake released, the tyres hold the slope with the same share of their grip as before
(*Seeing it*). Once settled, after a minute and a half, the crane drifts at 0.002 mm/s instead of 1.1. The heavy rover
of the Mun, parked brakes on, drifts at 0.004 mm/s; the one of Eve, at 0.001 mm/s. Driving, acceleration, braking and
turns are the same within 1 %.

The `PhantomSlide` setting of the mod's `settings.cfg` file turns this fix off.

## In the fix's code

Everything is in [Src/Wheels/PhantomSlide/PoseMotion.cs](../../../Src/Wheels/PhantomSlide/PoseMotion.cs).

A prefix of `VehicleBase.CalculateLocalFrame` takes the position of each wheel's body at every step, on the ground or
not, so that it has the one of the step before when it touches the ground. The velocity follows from the two positions
(`OriginVelocity`):

```csharp
velocity = (pose.origin - pose.lastOrigin) / dt;
Quaternion turn = pose.rotation * Quaternion.Inverse(pose.lastRotation);
...
angularVelocity = new Vector3(turn.x, turn.y, turn.z) * (2f / dt);
```

A prefix of `VPWheelCollider.GetTangentVelocity` gives it to VPP, in place of the rigid body's:

```csharp
if (!PointVelocity(WheelBody(__instance), contactPoint, out pointVelocity))
{
    return true;
}
if (surfaceRigidbody != null)
{
    pointVelocity -= surfaceRigidbody.GetPointVelocity(contactPoint);
}
__result = pointVelocity - Vector3.Project(pointVelocity, surfaceNormal);
return false;
```
