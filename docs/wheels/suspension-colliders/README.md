# Suspension Colliders

Part of [No More Workarounds](../../../README.md), [the wheels](../README.md): a fix of what a wheel's suspension
moves as it goes up and down. Here is what it fixes:

> **In KSP, a wheel lying alone on its side, on its tyre and its bracket, can hop on its own suspension without
> end.**

<table>
<tr>
<td width="50%"><img src="imgs/wheel-bouncing.gif" alt="A TR-2L lying alone on the runway with this fix turned off: it hops on its suspension, whose compression cycles"></td>
<td width="50%"><img src="imgs/runway-fix.jpg" alt="The same with this fix: no compression, it went no higher than where it was loaded"></td>
</tr>
<tr>
<td valign="top"><em>With this fix, <code>enabled = false</code> in the <code>SuspensionColliders</code> node.</em></td>
<td valign="top"><em>With this fix and its default settings.</em></td>
</tr>
</table>

*KSP 1.12.5 played in French, KSP Community Fixes, KSP Diag - Suspension and KSP Diag - Landed Vessel: the save of
[A lone wheel on the runway](checked/a-lone-wheel-on-the-runway.md) loaded, a TR-2L lying alone made the active
vessel, the game left to run: 41 minutes on the left, 45 seconds on the right. The graph is its suspension's
compression over the last 10 seconds.*

The cause: the game draws a suspension by moving a part of the wheel's model, and the colliders under it move too,
into the ground, where the physics engine pushes the whole part out (see [The culprits](#the-culprits)).

## Why it matters

A wheel lying alone is a spare wheel set down by an engineer, or one dropped by a base being built in EVA
construction. One that hops never comes to rest: it keeps moving for as long as it lies there, its tyre leaving the
ground again and again.

The culprit is in the stock code, but the game's own spring hides it on a TR-2L: soft enough, the suspension settles,
and the wheel rests on its tyre. [Fixed Tuning](../fixed-tuning/README.md) gives a wheel lying alone a stiffer
spring, which keeps its suspension cycling on Kerbin: with Fixed Tuning and without this fix, the wheel hops for as
long as it lies there. This fix is what lets Fixed Tuning set a wheel lying alone.

## The culprits

### A suspension carries colliders with it

At every frame, VPP, the library KSP's wheels are built on, puts a transform of the wheel's model where the
suspension's ray meets the ground: `SuspensionPivot` on the TR-2L. Whatever hangs under it follows, colliders
included: the TR-2L's bracket has one. Moved that way, a collider is not moving for the physics engine, it is
somewhere else: when the suspension extends, the bracket goes into the ground, and the engine pushes the whole part
out, with energy no force paid for. The game knew it for three parts, whose collider it switches off; several other
stock wheels and legs carry one.

**→ Full chapter: [A suspension carries colliders with it](a-suspension-carries-colliders-with-it.md)**

## Checking the culprit

The case has its page: the save it starts from, how to play it by hand, the script that plays it, and what it shows
on stock, with this fix and this fix turned off, and with this fix. It was played with KSP's terrain detail on *High*
(*Settings*, *Graphics*): loaded at another detail, its save puts the parts on a ground a little off.

### A lone wheel on the runway

Two TR-2L wheels lying alone on the runway, each made the active vessel in turn, read for 30 seconds by KSP Diag -
Suspension and KSP Diag - Landed Vessel. With this fix turned off, the suspension cycles and the wheel hops, up to
52 to 54 mm above where it was loaded. With this fix, it rests on its bracket and never goes up.

**→ Full chapter: [A lone wheel on the runway](checked/a-lone-wheel-on-the-runway.md)**

## The fix

When a wheel is set up, every collider under its suspension's transform is moved up to the transform's parent, where
the suspension at its highest puts it. The drawing still moves with the suspension; the colliders stay still in their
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
    ...
    t.SetParent(pivot.parent, true);
}
pivot.position = current;
```

`SetParent` with `true` keeps the collider's pose in the world: it stays where the suspension at its highest put it,
now a child of the transform's parent, which VPP never moves.

Some colliders are left where they are:

- **the tyre's shell**, `collisionEnhancer`, which KSP takes for the bottom of the wheel: it must follow the tyre, or
  it would stick out under it whenever the suspension compresses;
- **the tyre the game swaps in when the wheel breaks** (`bustedwheel` on the RoveMax Model XL3, hidden while the wheel
  is whole), for the same reason;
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
  bracket the suspension moved: on the runway, it ends 41 to 42 mm lower than the save put it, on the Mun 79 to 82 mm
  ([A lone wheel on the runway](checked/a-lone-wheel-on-the-runway.md)). Saved again, it loads where it is.
- **The lower leg of the LT-05 is held where it is with the leg fully extended.** It no longer slides up into the leg
  as the leg compresses: a leg that touches something with its side, rather than with its foot, meets it with its
  lower leg where the fully extended leg has it.

## Checked

The case has its page: the save it starts from, how to play it by hand, the script that plays it, and what it shows
on stock, with this fix and this fix turned off, and with this fix.

### A lone wheel on the runway

Two TR-2L wheels lying alone on the runway, each read for 30 seconds, six times in each install: with this fix turned
off, a top vertical speed of 342 to 345 mm/s, the wheel up to 52 to 54 mm above where it was loaded; with this fix,
3.2 mm/s at most, never above it.

**→ Full chapter: [A lone wheel on the runway](checked/a-lone-wheel-on-the-runway.md)**
