# Lifted Wheel Contact

Part of [No More Workarounds](../../../README.md), [the wheels](../README.md): a fix of how a wheel tells the game it
touches the ground. Here is what it fixes:

> **In KSP, a wheel that touched the ground and left it can make its vessel lose its landed state at every physics
> step: a wheel lying alone on the ground is then saved, and listed by the tracking station, on a sub-orbital
> trajectory.**

<table>
<tr>
<td width="33%"><img src="imgs/tracking-station-stock.jpg" alt="The tracking station after the save is played on stock: both wheels on a sub-orbital trajectory"></td>
<td width="33%"><img src="imgs/tracking-station-no-fix.jpg" alt="The same with this fix, this fix turned off: both wheels on a sub-orbital trajectory"></td>
<td width="33%"><img src="imgs/tracking-station-fix.jpg" alt="The same with this fix: both wheels landed on the Mun"></td>
</tr>
<tr>
<td valign="top"><em>On stock.</em></td>
<td valign="top"><em>With this fix, <code>enabled = false</code> in the <code>LiftedWheelContact</code> node.</em></td>
<td valign="top"><em>With this fix and its default settings.</em></td>
</tr>
</table>

*KSP 1.12.5 played in French, KSP Community Fixes: the save of
[A lone wheel resting on the Mun](checked/a-lone-wheel-resting-on-the-mun.md) loaded, the game left to run for 30
seconds, then the tracking station, *Unknown* objects shown. The two TR-2L wheels lying alone are listed under the
kerbal; below them, two batteries, solar panels and a strut lying alone too.*

The cause: a tyre that leaves the ground keeps its last contact, which the game reads as a change at every physics
step, and answers by taking the wheel's contact with the ground away (see [The culprits](#the-culprits)).

## Why it matters

The situation of a vessel is what the game, its contracts and its achievements, and the mods, go by to know where it
is. A wheel lying on the ground that is saved on a sub-orbital trajectory is listed so in the tracking station, and
whatever reads the save reads it so. In flight, the situation changes twice per frame, and `GameEvents.onVesselSituationChange` fires each time, for
every listener: the contracts that ask for a vessel landed somewhere, the achievements, the trip logger, any mod.

A rover is spared the wrong situation, because its other wheels or its legs keep it landed, but not the loop: each
wheel it lifts after touching the ground, on a hinge, over a bump, on a rover lifted on its legs, has all its part's
collisions reset at every physics step, for as long as it stays in the air.

## The culprits

### A lifted wheel keeps its last contact

KSP reads whether a wheel touches the ground from its tyre's contact, `hit`, which Unity's `WheelCollider` fills. When
the tyre leaves the ground, `hit` still names the ground it last touched. `ModuleWheelBase.LandedDetectionNeedsUpdate`
takes a contact named on a wheel off the ground for a change, at every physics step, and
`ModuleWheelBase.LandingDetectionUpdate` answers each time by resetting all the part's collisions, which sets the
vessel's situation from what is left at that moment. A wheel resting alone on its other colliders has nothing left,
and is SUB_ORBITAL, or FLYING in an atmosphere, until the end of the frame.

**→ Full chapter: [A lifted wheel keeps its last contact](a-lifted-wheel-keeps-its-last-contact.md)**

## Checking the culprit

The case has its page: the save it starts from, how to play it by hand, the script that plays it, and what it shows
on stock, with this fix and this fix turned off, and with this fix. It was played with KSP's terrain detail on *High*
(*Settings*, *Graphics*): loaded at another detail, its save puts the parts on a ground a little off.

### A lone wheel resting on the Mun

The save of six parts lying alone on the Mun, two of them TR-2L wheels, loaded and left to run for 30 seconds before
the tracking station saves it and lists it. On stock, the wheels are thrown up as the save loads, bounce, and land
on their brackets: five times out of six they are saved on a sub-orbital trajectory, four of them while the game
holds them landed. With this fix and this fix turned off, they rest on their brackets, their tyres in the air:
six out of six. With this fix, none: they are landed on the Mun.

**→ Full chapter: [A lone wheel resting on the Mun](checked/a-lone-wheel-resting-on-the-mun.md)**

## The fix

A wheel that is not on the ground has its tyre's contact cleared, before the game reads it: as a wheel that never
touched the ground has it. `LandedDetectionNeedsUpdate` then sees the tyre leave the ground once, as it should, and
`LandingDetectionUpdate` resets the part's collisions once; the part's colliders then keep its contact with the
ground, and the vessel its situation.

The `LiftedWheelContact` node of the mod's `settings.cfg` file turns this fix off.

### In the fix's code

The fix is in [Src/Wheels/LiftedWheelContact/LiftedWheelContact.cs](../../../Src/Wheels/LiftedWheelContact/LiftedWheelContact.cs):
a prefix of `ModuleWheelBase.LandingDetectionUpdate`, which runs at each physics step of each wheel, before it reads
the contact:

```csharp
private static void LandingDetectionUpdatePrefix(ModuleWheelBase __instance)
{
    KSPWheelController wheel = Wheel(__instance);
    VehicleBase.WheelState state = wheel?.currentState;
    if (state == null || state.grounded || state.hit.collider == null)
    {
        return;
    }
    state.hit = default;
}
```

`currentState` is the wheel's state in VPP (`VehicleBase.WheelState`), whose `hit` is the contact
`LandingDetectionUpdate` reads (`wheel.currentState.hit.collider`). VPP copies Unity's contact into it again at each of
its own steps (`VehicleBase.CalculateSuspensionTravel`): the contact is cleared at every step the wheel is off the
ground, not once. A wheel on the ground is left as it is.

What else reads that contact, in KSP and in this mod, reads it only when the wheel is on the ground: the tyre's forces
and its rolling friction (`VehicleBase`, `VPRollingFriction`), the bogeys (`ModuleWheelBogey`), the wheel damage
(`ModuleWheelBase.FixedUpdate`), this mod's end-stops ([End-Stop Slide](../end-stop-slide/README.md)), which read
Unity's contact on their own. One reader does not: `ModuleWheelSteering` slows the steering by the tyre's sideways
slip, which a wheel in the air now reads as zero instead of the slip of its last contact.

### Limits

- **A wheel that leaves the ground still resets its part's collisions as it leaves**, as on stock: a wheel that
  comes to rest alone on its bracket is SUB_ORBITAL (or FLYING) for a physics step or two each time its tyre leaves
  the ground. A save made at that very moment holds it so.

## Checked

The case has its page: the save it starts from, how to play it by hand, the script that plays it, and what it shows
on stock, with this fix and this fix turned off, and with this fix.

### A lone wheel resting on the Mun

Two TR-2L wheels lying alone on the Mun, saved by the tracking station after 30 seconds, three times in each install:
on a sub-orbital trajectory five times out of six on stock, six out of six with this fix turned off, never with this
fix.

**→ Full chapter: [A lone wheel resting on the Mun](checked/a-lone-wheel-resting-on-the-mun.md)**
