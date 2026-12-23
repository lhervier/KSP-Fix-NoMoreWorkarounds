# A suspension carries colliders with it

Part of [No More Workarounds](../../../README.md#wheels), [Suspension Colliders](README.md#the-culprits): why a wheel
lying alone on its side hops without end.

A wheel's suspension is drawn by moving a part of its model up and down at every frame, and whatever hangs under that
part of the model moves with it, colliders included. The physics engine does not see a collider moved that way as a
motion, but as a shape that is suddenly somewhere else: when it is pressed into the ground, the engine pushes the
whole part out, and the part gains the energy of a hop it never made. This page follows the stock code.

## The suspension is drawn by moving a transform

A wheel or a landing leg of KSP is a vehicle of Vehicle Physics Pro (VPP), the library KSP's wheels are built on,
with a single wheel. Its suspension is a `WheelCollider` of Unity: a ray cast down from the wheel, not a shape. What
the player sees move is a transform of the part's model, named by the part's `ModuleWheelSuspension`:

```
MODULE
{
    name = ModuleWheelSuspension
    baseModuleIndex = 0
    suspensionTransformName = SuspensionPivot
    ...
}
```

`SuspensionPivot` on the TR-2L, `leg` on the LT-05, `Piston` on the LT-1. At every frame, VPP casts its own ray from
the wheel, and puts that transform where the ray meets the ground, in `VPWheelCollider.UpdateVisualWheel`:

```csharp
visualGrounded = Physics.Raycast(origin, down, out m_visualHit, lastRuntimeSuspensionTravel + radius * 2f, layerMask, ...);
if (visualGrounded)
{
    m_contactDistance = Mathf.Clamp(m_visualHit.distance - radius * 2f, 0f, lastRuntimeSuspensionTravel);
}
...
m_suspensionPosition = m_transform.position + down * (m_contactDistance + groundPenetration
    - suspensionDistance * (1f - suspensionAnchor) + suspensionOffset);
...
if (suspensionTransform != null && updateSuspension)
{
    suspensionTransform.position = m_suspensionPosition;
}
```

The suspension compresses: the ray meets the ground nearer, and the transform goes up into the part. It extends: the
transform goes down. Everything under it in the model follows: the tyre, the hub, and on many parts the bracket or
the lower leg that holds them.

## Colliders under the transform move with it

A part touches the ground by its colliders, the shapes the physics engine (PhysX) sees, and a part of a model can
carry one. On the TR-2L, the bracket that holds the tyre has its own, `obj_bracketCollider`, under `SuspensionPivot`:
it moves up and down inside the part with the suspension. On a rover standing on its wheels the bracket is in the
air, and touches nothing. On a wheel lying on its side, it rests on the ground, beside the tyre.

Moving a collider by setting its transform's position is a teleport: PhysX gets no velocity for it, and does not
treat the part as moving. When the suspension extends, the bracket goes down, into the ground. At the next physics
step, PhysX finds the part's collider inside the ground, and pushes the whole part out: a correction of position,
which no force pays for. Then gravity brings the part back down, the suspension compresses, the bracket goes up,
then down again into the ground: the part gains, at every cycle of its suspension, the energy of a lift it was never
given. A wheel lying on its side, its weight shared between its tyre and its bracket, hops on its own suspension.

The bracket can only pump while the suspension cycles. On a TR-2L lying alone on its side, on the springs the game
gives, the suspension settles half compressed, and the wheel only trembles on its tyre. Stiffer and less damped, it
never settles: on stock, with *Spring Strength* 2 and *Damper Strength* 0.35 set by hand, the wheel hops by 2 to 3 cm
without end ([A lone wheel on the runway](checking/lone-wheel.md)). The spring [Fixed Tuning](../fixed-tuning/README.md)
gives a wheel lying alone, stiffer than the game's, does the same on Kerbin without this fix.

## The game knew it for a few parts

`ModuleWheelSuspension` has a field for one collider that would move with the suspension, `suspensionColliderName`,
and switches that collider off when the wheel is set up, in `ModuleWheelSuspension.OnStart`:

```csharp
if (!string.IsNullOrEmpty(suspensionColliderName))
{
    Transform transform = base.part.FindModelTransform(suspensionColliderName);
    if (transform != null)
    {
        suspensionCollider = transform.GetComponent<Collider>();
        suspensionCollider.enabled = false;
    }
}
```

Three stock parts use it: the LT-1 and LT-2 landing struts (`piston_collider`), and the LY-99 extra large landing gear
(`DamperCollider`). The other parts never name one: their colliders under the suspension's transform still move with
it.

## The stock parts concerned

Each stock wheel and landing leg was launched alone on the runway with this fix, whose log names, once for each
kind of part, the colliders it finds under the suspension's transform (the lines below, from `KSP.log`):

```
[NMW/SuspensionColliders] wheelMed: obj_bracketCollider no longer moved by SuspensionPivot
[NMW/SuspensionColliders] roverWheel1: bracketCollider no longer moved by suspensionPivot
[NMW/SuspensionColliders] roverWheel3: collider, collider no longer moved by SuspensionPivot
[NMW/SuspensionColliders] GearFree: meshCollider no longer moved by suspension
[NMW/SuspensionColliders] miniLandingLeg: leg_collider no longer moved by leg
```

The TR-2L (`wheelMed`), the RoveMax Model M1 (`roverWheel1`) and Model XL3 (`roverWheel3`), the LY-05 steerable
landing gear (`GearFree`) and the LT-05 micro landing strut (`miniLandingLeg`, its lower leg). The RoveMax Model S2,
the LY-10, LY-35 and LY-60 landing gears, and the LT-1, LT-2 and LY-99, whose collider the game already switches off,
have none.
