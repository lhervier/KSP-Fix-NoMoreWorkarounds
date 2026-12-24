# A lifted wheel keeps its last contact

Part of [No More Workarounds](../../../README.md#wheels), [Lifted Wheel Contact](README.md#the-culprits): why a wheel
that leaves the ground can make its vessel lose its landed state at every physics step.

KSP decides whether a vessel is landed in two places, at two different moments of a frame, from the contacts of its
parts with the ground. A wheel tells its part's contact by its tyre; every other collider of a part, a wheel's
included, tells it by the physics engine's collisions. When a tyre leaves the ground, the wheel keeps the last
contact it had, and the code that reads it takes that for a change, again at every physics step. This page follows
the stock code, in the order the game runs it.

## Landed, then the situation

A vessel's landed state is `Vessel.Landed`, a flag. `Vessel.checkLanded` sets it from the parts: the vessel is landed
if one of its parts touches the ground.

```csharp
public bool checkLanded()
{
    if (loaded && !packed && !precalc.isEasingGravity)
    {
        Landed = false;
        ...
        for (int i = 0; i < count; i++)
        {
            Part part = parts[i];
            if (part.GroundContact || part.PermanentGroundContact)
            {
                Landed = true;
                break;
            }
        }
        ...
    }
    return Landed;
}
```

The situation the player sees (`Vessel.situation`: LANDED, FLYING, SUB_ORBITAL...) is drawn from that flag by
`Vessel.updateSituation`. A vessel not landed is FLYING in an atmosphere, SUB_ORBITAL on the Mun:

```csharp
if (Landed)
{
    ...
    situation = Situations.LANDED;
}
else if (Splashed)
{
    situation = Situations.SPLASHED;
}
else if (staticPressurekPa > 0.0)
{
    situation = Situations.FLYING;
}
else if (orbit.eccentricity < 1.0 && orbit.ApR < mainBody.sphereOfInfluence)
{
    if (orbit.PeA < (mainBody.atmosphere ? mainBody.atmosphereDepth : 0.0))
    {
        situation = Situations.SUB_ORBITAL;
    }
    ...
}
```

and fires `GameEvents.onVesselSituationChange` whenever the situation changes. KSP Community Fixes replaces this
method (`StickySplashedFixer`) with the same tests in the same order; what follows holds with it or without it.

`updateSituation` runs once per frame, in `Vessel.LateUpdate`, and also inside `Vessel.UpdateLandedSplashed`, which
checks the flag and draws the situation from it on the spot:

```csharp
public void UpdateLandedSplashed()
{
    checkLanded();
    checkSplashed();
    updateSituation();
}
```

So the situation follows the contacts as they are at the end of a frame, unless something calls
`UpdateLandedSplashed` in between: then it follows them as they are at that moment, until the next `LateUpdate`.

## Two ways a part touches the ground

**By a collision.** Any collider of a part that touches the ground goes through `Part.LandedCollisionChecks`, from
`Part.OnCollisionEnter`, which sets the part's contact and the vessel's flag directly, without touching the
situation:

```csharp
if (c.gameObject.layer == 15 && state != PartStates.DEAD)
{
    GroundContact = true;
    ...
    vessel.Landed = true;
    ...
}
```

**By its tyre.** A wheel's tyre is not a collider: it is a `WheelCollider`, a ray cast along the suspension, which
touches the ground without any collision. `ModuleWheelBase.FixedUpdate` reads it at every physics step, in
`ModuleWheelBase.LandingDetectionUpdate`. It only acts when something changed, as
`ModuleWheelBase.LandedDetectionNeedsUpdate` decides, from the collider the tyre's contact names (`hit.collider`), the
one it named last time, and whether the wheel is on the ground:

```csharp
protected bool LandedDetectionNeedsUpdate(Collider hitCollider, Collider hitColliderPrev, Vessel vContact, bool isGrounded)
{
    if (isGrounded && (bool)vessel && !vessel.Landed)
    {
        return true;
    }
    if (hitColliderPrev != hitCollider)
    {
        return true;
    }
    if (hitCollider != null && !isGrounded)
    {
        return true;
    }
    ...
    return false;
}
```

When it acts, it first takes the part's contact away, then gives it back if the tyre touches the ground. If the tyre
does not, it resets all the part's collisions, and checks the vessel's flag again:

```csharp
private void LandingDetectionUpdate()
{
    if (!LandedDetectionNeedsUpdate(wheel.currentState.hit.collider, gColliderPrev, vSrfContact, wheel.IsGrounded))
    {
        return;
    }
    gColliderPrev = gCollider;
    gCollider = wheel.currentState.hit.collider;
    part.GroundContact = false;
    ...
    if (wheel.IsGrounded)
    {
        ...
        part.GroundContact = true;
        ...
    }
    else
    {
        part.ResetCollisions();
    }
    vessel.checkLanded();
}
```

`Part.ResetCollisions` forgets every collision of the part, takes its contact away, and calls
`UpdateLandedSplashed`, which sets the situation from what is left. The collisions still going on are given back over
the next frames: for three frames, `Part.OnCollisionStay` replays each one as a new collision.

```csharp
public void ResetCollisions()
{
    currentCollisions.Clear();
    GroundContact = false;
    ...
    if (vessel != null)
    {
        vessel.UpdateLandedSplashed();
    }
    checkAfterResetCollisions = true;
    StartCoroutine(CallbackUtil.DelayedCallback(3, ResetCollisionsCheck));
}

public void OnCollisionStay(Collision c)
{
    if (checkAfterResetCollisions)
    {
        OnCollisionEnter(c);
    }
}
```

That is meant for a wheel that just left the ground: once, its tyre's contact is gone, and the part keeps only the
contacts its colliders really have.

## The contact that stays

The tyre's contact is filled by Vehicle Physics Pro (VPP), at every one of its steps, in
`VehicleBase.CalculateSuspensionTravel`:

```csharp
wheel.grounded = wheelCol.GetGroundHit(out wheel.hit);
```

`GetGroundHit` comes down to Unity's `WheelCollider.GetGroundHit`. When the wheel is off the ground, it returns false,
but the contact it gives back still names the ground the tyre last touched, at the point it last touched it. Nothing
in KSP or VPP clears it: VPP reads it only when `grounded` is true. So once a tyre has touched the ground and left it,
`hit.collider` stays set, and the third test of `LandedDetectionNeedsUpdate`, `hitCollider != null && !isGrounded`,
is true at every physics step, for as long as the wheel stays in the air.

At every physics step, then, `LandingDetectionUpdate` takes the part's contact away and calls `ResetCollisions`. What
the vessel shows depends on what else holds it:

- **Another part touches the ground** (a rover held up by its other wheels or its landing legs): `checkLanded` finds
  it, the vessel stays landed, and its situation stays LANDED. Only the lifted wheel's part has its collisions reset,
  and a three-frame callback started, at every step.
- **Only the wheel's own part touches the ground, by its other colliders** (a wheel lying alone on its side, on its
  bracket, its tyre in the air): `checkLanded` finds no contact, the vessel is not landed, and `updateSituation` sets
  SUB_ORBITAL, or FLYING in an atmosphere, firing `onVesselSituationChange`. In the same step, the physics engine
  reports the bracket still on the ground: `OnCollisionStay` replays it as a new collision, and
  `LandedCollisionChecks` sets the flag again, without touching the situation. `LateUpdate` sets it back to LANDED at
  the end of the frame, firing the event again. And at the next physics step, it starts over.

In the second case, the situation is SUB_ORBITAL (or FLYING) from each physics step to the end of the frame, and
LANDED only from `LateUpdate` to the next physics step. Whatever reads it in between, in an `Update`, reads
SUB_ORBITAL: saving the game does. The save then holds `sit = SUB_ORBITAL` with `landed = True` beside it, and the
tracking station lists the wheel *On sub-orbital trajectory* while it lies on the ground. The event fires twice per
frame, for every listener of `onVesselSituationChange`: contracts, achievements, the trip logger, and any mod.

Loaded again, the wheel is fine for a while: its tyre has not touched the ground since the load, so its contact is
empty. The first time the tyre touches the ground and leaves it, it starts over.

## On stock, and with this mod

On stock, a TR-2L left alone on the ground is thrown up as it loads, by the extra mass the game gives a part lying
alone for its first seconds ([Lone Part Mass](../../stock-workarounds/lone-parts/README.md)), and bounces and
tumbles for a while. Between bounces, it lands on its bracket with its tyre lifted, and the loop above runs until
the next bounce.

With this mod, the wheel is not thrown, and its suspension no longer carries the bracket's collider with it
([Suspension Colliders](../suspension-colliders/README.md)). A TR-2L lying on its side then settles onto its
bracket, its tyre a few centimetres off the ground for good, after it touched the ground on the way down: without
this fix, the loop would run at every physics step, for as long as it lies there.
