# End-Stop Slide

Part of [No More Workarounds](../../../README.md#wheels), [Wheels](../README.md): a fix of what the tyres read when
a wheel rests on the end of its travel.

> **In KSP, a rover whose wheels rest on their end-stops slides: sideways on flat ground, and down a slope, brakes
> on.**

<img src="imgs/rover.gif" width="640" alt="On stock: a rover on its end-stops, driven on flat ground">

*KSP 1.12.5 and KSP Community Fixes, without this mod, with the window of [KSP Diag - Suspension](https://github.com/lhervier/KSP-Diag-Suspension) open
below the rover: the rover of [A rover on its end-stops](checking/rover.md), 2.4 t on four TR-2L wheels, its springs
set to their lowest in the window of a front wheel and of a rear wheel (Spring/Damper: Manual, Spring Strength 0.05),
then driven on flat ground near the space centre. All four wheels rest on their end-stops (100 % stop), their tyres
read no load (Load kN 0.00), and the suspensions seem to carry none of the rover's weight: the tyres skid, and the
rover slides.*

The cause: the tyres read the load of a wheel in the force of its spring alone, and the end-stop that carries the rest
of the weight reports it nowhere (see [The culprits](#the-culprits)).

## Why it matters

A wheel reaches its end-stop more often than it seems: on a heavy rover on the Mun, under the low wheel of a rover
standing across a slope, under the front wheels when braking, when a crane lifts a heavy load, at a hard landing, or
with springs set soft. The player's setting ([Fixed Tuning](../fixed-tuning/README.md)) changes nothing there: a
setting no longer follows the load, and a crane that lifts a heavy load sinks lower on its wheels, as a real one
would, down to its end-stops if the load is heavy enough. On its end-stops, a rover loses the grip that should hold it
back: it slides sideways as it drives, as on ice, and goes down a slope, brakes on, at a constant speed, without ever
stopping.

## The culprits

### A bottomed wheel hides its weight from the tyres

KSP's tyres go through Vehicle Physics Pro (VPP), which does not weigh the vessel: it reads each wheel's load in the
force of its suspension, and draws from it the tyre's grip, what holds it on a slope and what stops it sliding. When a
wheel reaches its end-stop, the end-stop carries the rest of the weight, but its force is reported nowhere: VPP
believes the wheel carries less than it does. And the end-stop only acts at the steps that start with the wheel
already past the end of its travel: it holds the vessel in jolts, one step on, one step off, and the tyres slip at
each one. VPP is written for a car made of one rigid body; KSP makes each wheel a vehicle of its own, on its own part.

**→ Full chapter: [A bottomed wheel hides its weight from the tyres](a-bottomed-wheel-hides-its-weight-from-the-tyres.md)**

## The fix

The fix holds the end-stops of the wheels on the ground itself, and tells the tyres what it holds. A single mechanism
answers both faults of the end-stop: the force is its own, it no longer has to look for it.

### The vessel taken as one body

At each step where it follows the vessel ([When it works](#when-it-works)), the fix hands every wheel on the ground to
the contact solver of [Vessel Bodies](../../common/vessel-bodies/README.md#the-contact-solver), which takes the vessel as the
rigid body VPP expects, all its wheels at once: its mass, its centre of mass, its inertia, its velocity and its
rotation, and the forces known for the step, among them the spring of each wheel and the force of each tyre, which the
fix hands it too. The solver checks the result through a balance of the whole vessel
([Checking it](../../common/vessel-bodies/README.md#checking-it)).

### The end-stop as a contact

For each wheel on the ground, the fix hands the solver a contact: the wheel's part, pushed at its contact point along
the normal of the ground, and allowed to close the travel the wheel has left before its end-stop. The solver keeps
every wheel from going past the end of its travel by the end of the coming step
([One step ahead](../../common/vessel-bodies/README.md#one-step-ahead)): a wheel resting on its end-stop gets its share of the
load, beyond what its spring carries, and PhysX's end-stop has nothing left to correct, and no longer beats.

The force pushes along the normal of the ground, not along the axis of the suspension as PhysX's end-stop does: the
end-stop passes the ground's reaction on through the tyre, the ground can only push along its normal, and what holds
the wheel along the ground is the tyre's own force. Along the axis, a vessel tilted to the ground, some wheels on their
end-stops and the others still on their springs, would be pushed along the ground by a part of its load, which the
tyres only hold by creeping.

What the wheel touches may itself move: the deck of a truck another rover is parked on. The body it belongs to gets the
opposite force, so that the truck carries the rover's whole weight, as PhysX does for the spring and VPP for the tyre.

Among the endless ways four wheels can carry the same vessel, the solver takes the evenest
([Sharing between the contacts](../../common/vessel-bodies/README.md#sharing-between-the-contacts)).

### Where the wheel is now

The contact the game reports for a wheel is the one found at the start of the last step: the wheel has moved since,
by its speed over that step. For a wheel at rest, it makes no difference. For a wheel coming fast, it does: a lander
falling at 9 m/s onto its LT-1 legs closes a fifth of their travel at each step. Read as reported, a leg seems a step
short of its end-stop when it is already past it; PhysX's end-stop then pushes the whole overshoot back out within
that step, whatever force the fix adds, and the lander bounces back up. So the fix moves each wheel coming towards
its end-stop on by its speed over a step before it measures the travel it has left; a wheel at rest on its end-stop,
or leaving it, is measured as reported. The contacts are read once per step for both fixes
([Vessel Bodies](../../common/vessel-bodies/README.md#one-read-of-the-wheels-contacts-per-vessel-and-per-step)).

The travel is measured along the axis of the suspension, down to the ground. It closes at the wheel's speed towards the
ground, along the ground's normal, divided by the axis's share along that normal: a leg that leans out, as the LT-1
does, closes its travel faster than the lander comes down. The speed along the ground does not count: a plane that
touches down at 60 m/s, sinking at 2 m/s, closes the travel of its gears at about 2 m/s.

A bump, or a seam between two pieces of terrain, can tilt the normal for a single step. The fix works the speed out with
the normal of this step and with that of the step before, and keeps the lower of the two: ground that really rises is
followed one step late.

The speed is the one seen from the collider the wheel touches. The terrain and the runway do not move; the deck of
another vessel does, and only the speed relative to it closes the travel.

### After a time warp

A vessel put on rails, by a time warp or when it is moved, gets new wheels from VPP when it comes back, on the same
parts. The read of the contacts forgets a wheel that VPP has not updated for more than two and a half steps, and the
fix with it: the old one would otherwise be held as a wheel of its own, and take its share of the load away from the
tyres that remain.

### After a docking

At a docking, the game rebuilds every wheel of the two vessels. PhysX knows nothing of where a new wheel was the step before: its
damper pushes, then pulls, for several times the weight the wheel carries, and what it does at one step says nothing of the next.
Taken to last, that pull would be met with a push that throws the vessel up. So the fix holds nothing for three physics steps after
a wheel of the vessel is rebuilt, and PhysX's own end-stop holds the wheels meanwhile. A vessel back from rails is not concerned:
its wheels are new, but the vessel was not under physics the step before.

Checked with the whole mod: [One pair of two undocked](../../common/integration/undocking-one-pair.md).

### What the tyres see

The force the fix applies to a wheel is added, as it is, to the one VPP reads for it, at the same step: grip, holding
on the slope and the pull back against sliding get the whole load back. The wheel damage module, which also reads the
tyre's load to spot impacts in it, keeps the one it read without the fix.

### When it works

The fix only follows a vessel while one of its wheels could reach its end-stop during the coming step: while the travel
the wheel has left is no more than what it would cover in a step, at its speed towards the end-stop plus a step of
free fall. The rest of the time, it only reads the wheels' contacts.

The `EndStopSlide` setting of the mod's `settings.cfg` file turns this fix off. **This fix is not supported with
`enabled = false` in the `FixedTuning` node.**

### In the fix's code

The fix is in [Src/Wheels/EndStopSlide/EndStopSlide.cs](../../../Src/Wheels/EndStopSlide/EndStopSlide.cs); the solver it
hands the wheels to, and how it finds and applies the forces, are in [Vessel
Bodies](../../common/vessel-bodies/README.md#in-the-code).

The work is done in a postfix of `VehicleBase.CalculateSuspensionForces`, which VPP calls at each step for each wheel,
once the spring force is read and before the tyre's load is drawn from it; only once per vessel and per step, at its
first wheel (`Solve`). Each wheel has a probe (`Probe`), which is also its contact for the solver. Each step starts
with the contacts of the vessel's wheels, read once per step for both fixes (`WheelContacts.Of`,
[Vessel Bodies](../../common/vessel-bodies/README.md#wheelcontacts)): the normal of the ground each wheel's force pushes along
(`w.hit.normal`), the axis of each suspension (`w.axis`), how fast the wheel
closes its travel, along the ground normal over the axis's share along it (`w.rate`), the body it touches, if any, and
its velocity there (`w.touched`, `w.touchedVelocity`), and the
travel it has left, moved on by a step for a wheel coming towards its end-stop
([Where the wheel is now](#where-the-wheel-is-now)). The probes of the wheels that read has forgotten are dropped
([After a time warp](#after-a-time-warp)). The fix follows the vessel only if a wheel could reach its end-stop during
the step:

```csharp
WheelContacts read = WheelContacts.Of(vessel);
...
near |= w.gap <= Mathf.Max(0f, w.closing + fall) * dt;
p.gap = Mathf.Max(0f, w.gap);
```

When it does, it hands the solver every wheel of the vessel, those on the ground, and the forces it knows acted on them
over the last step: the spring, along the contact normal, and the tyre force VPP applied, which a postfix of
`VehicleBase.ApplyTireForce` records (`ApplyTireForcePostfix`). `Hold` says whether the solver applies the forces it
finds:

```csharp
known.Add(new ContactSolver.KnownForce { force = p.hit.normal * p.springForce, point = p.hit.point });
if (p.lastTime >= 0f && Mathf.Abs(now - p.lastTime - dt) < dt * 0.25f)
{
    known.Add(new ContactSolver.KnownForce { force = p.lastTyreForce, point = p.lastTyrePoint });
}
normal += p.hit.normal;
touching.Add(p);
...
ContactSolver.Solve(balance, contacts, touching, known, normal, Hold);
```

The force the solver applied to a wheel at this step is added to the force VPP is about to read for it:

```csharp
probe.injected = probe.held;
wheel.hit.force += probe.injected;
```

A postfix of `VehicleBase.CalculateDownforce` keeps the tyre's load as it would have been without the fix, and a
prefix and a postfix of `ModuleWheelDamage.FixedUpdate` show it to the damage module while it updates.

### Limits

- **A wheel landing hard enough to cross its whole travel in a single physics step still meets the game's end-stop.**
  The fix holds an end-stop one step ahead; a wheel that goes from the top of its travel to past the end of it within
  one step is caught by PhysX's end-stop, as without this fix, and held by the fix from the next step on.

## Checked

Measured on stock, then with this mod as installed, in an install with KSP Community Fixes, the vessel and each of its
wheels read at every other physics step.

- **A rover softened onto its end-stops**: a rover of 2.4 t at rest on flat ground, its springs softened step by step.
  On stock, once its wheels rest on their end-stops, its tyres read less and less of its weight, down to nothing on
  the softest springs, and it creeps, brakes on; with this mod, they read its whole weight at every step, and it stays
  still.

  **→ Full chapter: [Checking the culprit: a rover softened onto its end-stops](checking/softened.md)**

- **A rover on its end-stops**: the same rover on its softest springs, driven at 24 m/s on flat ground, then braked on
  a slope of 20°, its springs softened onto its end-stops. On stock, its tyres read none of its weight on flat ground,
  and it slides across its heading; on the slope, they read a quarter of it, and it slides down at 1.2 m/s, where the
  springs the game gives hold it. With this mod, the tyres read its whole weight: it holds its line, and holds on the
  slope.

  **→ Full chapter: [Checking the culprit: a rover on its end-stops](checking/rover.md)**

- **A lander dropped onto its end-stops**: a lander on four LT-1 legs, its springs set soft, let go from its launch
  clamps onto the runway. On stock, the game's end-stop throws it back up at 7.8 m/s as its legs reach it, and at rest
  its feet read none of its weight: it turns by 18° and slides. With this mod, the legs catch it, and it stays still.

  **→ Full chapter: [Checking the culprit: a lander dropped onto its end-stops](checking/lander.md)**

The saves, the scripts and the `KSP.log` of every session are in
[the runs of End-Stop Slide](../../../ksp-auto-tests/wheels/end-stop-slide/README.md).

## Non-regression tests

What works without this fix still works with it.

### Stock

**A rover on its end-stops after a time warp: checked on Kerbin.** The rover of the slope on its end-stops, its time
warped on rails for a minute: once back to normal time, with this mod, its tyres read its whole weight and it holds, as
before the warp. On stock, it slides down after the warp as before it.

**→ Full chapter: [A rover on its end-stops after a time warp](non-regression/stock/warp.md)**

**A rover driving in a straight line: checked on Kerbin.** A rover set off from standstill on flat ground, throttle
held, its steering let go, keeps its line within a quarter of a degree in 30 s, on stock and with this mod.

**→ Full chapter: [A rover driving in a straight line](non-regression/stock/straight-line.md)**
