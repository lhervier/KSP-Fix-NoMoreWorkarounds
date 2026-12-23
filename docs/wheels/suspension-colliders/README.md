# Suspension Colliders

Part of [No More Workarounds](../../../README.md#wheels), [Wheels](../README.md): a fix of what a wheel's suspension
moves as it goes up and down.

> **In KSP, a wheel lying alone on its side, on its tyre and its bracket, can hop on its own suspension without
> end.**

<img src="imgs/wheel-bouncing.gif" width="640" alt="On stock: a TR-2L lying alone on the runway, hopping on its suspension, whose compression cycles">

*KSP 1.12.5 and KSP Community Fixes, without this mod, with the graph of
[KSP Diag - Suspension](https://github.com/lhervier/KSP-Diag-Suspension) open below the wheel: a TR-2L of
[A lone wheel on the runway](checking/lone-wheel.md), lying alone on its side, its springs set by hand (Spring Strength
2, Damper Strength 0.35). Nothing touches it, and it hops by 2 cm, four times a second. The graph is its suspension's
compression over the last 5 seconds.*

The cause: the game draws a suspension by moving a part of the wheel's model, and the colliders under it move too,
into the ground, where the physics engine pushes the whole part out (see [The culprits](#the-culprits)).

## Why it matters

A wheel lying alone is a spare wheel set down by an engineer, or one dropped by a base being built in EVA
construction. One that hops never comes to rest: it keeps moving for as long as it lies there, its tyre leaving the
ground again and again.

On a TR-2L, the springs the game gives hide the culprit: the suspension settles, and the wheel rests on its tyre,
trembling. Set by hand, stiffer and less damped, the same wheel hops on stock for as long as it lies there. So it does
on the spring [Fixed Tuning](../fixed-tuning/README.md) gives a wheel lying alone, stiffer than the game's: this fix is
what lets Fixed Tuning set one.

## The culprits

### A suspension carries colliders with it

At every frame, VPP, the library KSP's wheels are built on, puts a transform of the wheel's model where the
suspension's ray meets the ground: `SuspensionPivot` on the TR-2L. Whatever hangs under it follows, colliders
included: the TR-2L's bracket has one. Moved that way, a collider is not moving for the physics engine, it is
somewhere else: when the suspension extends, the bracket goes into the ground, and the engine pushes the whole part
out, with energy no force paid for. The game knew it for three parts, whose collider it switches off; several other
stock wheels and legs carry one.

**→ Full chapter: [A suspension carries colliders with it](a-suspension-carries-colliders-with-it.md)**

## The fix

When a wheel is set up, every collider under its suspension's transform, but the tyre's, is moved up to the
transform's parent, where the suspension at its highest puts it. The drawing still moves with the suspension; the colliders stay still in their
part, and follow whatever moves the suspension's parent, a landing gear deploying. Held where the suspension is at its
highest, a collider is never lower in its part than the stock game ever puts it: it touches the ground only where it
already could.

The `SuspensionColliders` node of the mod's `settings.cfg` file turns this fix off.

### In the fix's code

The fix is in [Src/Wheels/SuspensionColliders/SuspensionColliders.cs](../../../Src/Wheels/SuspensionColliders/SuspensionColliders.cs):
a postfix of `ModuleWheelSuspension.OnWheelSetup`, which runs once when the wheel is built. It first puts the
suspension's transform where `VPWheelCollider.UpdateVisualWheel` would with the ground touching at full compression,
then moves the colliders, then puts the transform back:

```csharp
pivot.position = vp.disableSuspensionMovement ? host.position : host.position - host.up
    * (vp.groundPenetration - vp.suspensionDistance * (1f - vp.suspensionAnchor) + vp.suspensionOffset);
foreach (Collider collider in pivot.GetComponentsInChildren<Collider>(true))
{
    if (collider is WheelCollider || collider.isTrigger || !collider.enabled)
    {
        continue;
    }
    if (collider.name.Contains("collisionEnhancer"))
    {
        continue;
    }
    Transform t = collider.transform;
    if (tyres.Exists(tyre => t.IsChildOf(tyre)))
    {
        continue;
    }
    ...
    t.SetParent(pivot.parent, true);
}
pivot.position = current;
```

`SetParent` with `true` keeps the collider's pose in the world: it stays where the suspension at its highest put it,
now a child of the transform's parent, which VPP never moves.

Some colliders are left where they are:

- **the tyre's, whole or broken**: everything under the transform that spins (`wheelTransformName`, `WheelPivot` on
  the TR-2L), under the two models the game swaps when the wheel breaks (`damagedTransformName`,
  `undamagedTransformName`), and any `collisionEnhancer`, the shell KSP takes for the bottom of the wheel. It must
  follow the tyre: held still, a whole tyre's shell would stick out under it whenever the suspension compresses, and a
  broken wheel, which stands on its own collider, would sink. The models of the broken wheel alone do not tell it: with
  [ReStock](https://github.com/PorktoberRevolution/ReStocked), the RoveMax Model M1 has its broken wheel's collider
  outside them ([A rover with broken wheels](../../off-rails/wheel-clearance/non-regression/restock/broken-wheels.md));
- **the colliders the game already switched off** (`suspensionColliderName`);
- **a collider on the suspension's transform itself, or on an object that is also drawn**: moving it would freeze
  the drawing. The fix writes a warning for it in `KSP.log`.

The fix writes, once for each kind of part, the colliders it moved:

```
[NMW/SuspensionColliders] wheelMed: obj_bracketCollider no longer moved by SuspensionPivot
```

### Limits

- **A TR-2L lying on its side now rests on its bracket, its tyre off the ground.** Its bracket no longer comes down
  under it as the suspension extends: the wheel settles a little lower, on the bracket alone. A wheel whose tyre left
  the ground used to lose its landed state at every physics step; [Lifted Wheel Contact](../lifted-wheel-contact/README.md)
  fixes that.
- **A wheel saved before this fix drops once, at its first load.** Saved lying on its side, it was held up by the
  bracket the suspension moved: on the runway, it ends 41 to 42 mm lower than the save put it, on the Mun 79 to 82 mm.
  Saved again, it loads where it is.
- **The lower leg of the LT-05 is held where it is with the leg fully extended.** It no longer slides up into the leg
  as the leg compresses: a leg that touches something with its side, rather than with its foot, meets it with its
  lower leg where the fully extended leg has it.

## Checked

Measured on stock, then with this mod as installed, in an install with KSP Community Fixes, the wheels read at every
other physics step.

- **A lone wheel on the runway**: two TR-2L wheels lying alone on the runway, one on the springs the game gives, one on
  springs set by hand. On stock, the second hops by 23 to 26 mm, four times a second, without end; the first only
  trembles, by 3 mm. With this mod, both lie still.

  **→ Full chapter: [Checking the culprit: a lone wheel on the runway](checking/lone-wheel.md)**

The saves, the scripts and the `KSP.log` of every session are in
[the runs of Suspension Colliders](../../../ksp-auto-tests/wheels/suspension-colliders/README.md).

## Non-regression tests

What works without this fix still works with it.

### Stock

**A lone wheel on the Mun: checked on the Mun.** Two TR-2L wheels lying alone, at a sixth of Kerbin's gravity: with
this mod, they stay within a millimetre of where they were saved, for a minute.

**→ Full chapter: [A lone wheel on the Mun](non-regression/stock/lone-wheel-mun.md)**

### Kerbal Planetary Base Systems

**Landing legs: checked on Kerbin.** The collider of the feet of its two landing legs is held still by this fix, and never
touched the ground on stock either: a lander stands on them with this mod as it does on stock, on the runway and on a
slope, and lies still.

**→ Full chapter: [Kerbal Planetary Base Systems: landing legs](non-regression/kerbal-planetary-base-systems/landing-legs.md)**

### ReStock

**A rover with broken wheels: checked with ReStock.** The collider of a broken wheel is left to the tyre: a rover on
four broken wheels rests as high with this mod as on stock.

**→ Full chapter: [A rover with broken wheels](../../off-rails/wheel-clearance/non-regression/restock/broken-wheels.md)**
