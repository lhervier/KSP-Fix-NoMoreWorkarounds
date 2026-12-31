# Fixed Tuning

Part of [No More Workarounds](../../../README.md#wheels), [Wheels](../README.md): each suspension keeps the setting it
has, whatever docks, burns or lifts off. By default, the fix works that setting out by itself, and there is nothing to
do; the player who wants to can set each suspension.

**→ How to play with it: [the player's guide to suspensions](https://lhervier.github.io/KSP-Fix-NoMoreWorkarounds/wheels/fixed-tuning/en/)**
([en français](https://lhervier.github.io/KSP-Fix-NoMoreWorkarounds/wheels/fixed-tuning/fr/)): four short illustrated
pages, from what the default setting does for you to setting a crane that carries more than its own weight.

> **In KSP, suspensions push vessels up when something else carries them, and have no spring when a vessel loaded in
> the air touches down.** A rover docked to a base standing on its own legs or girders jumps up on its wheels, a crane
> that grabs a vessel still resting on the ground is pushed up, and a plane loaded on its approach bounces back into
> the air as it lands.

<img src="imgs/docking-stock.gif" width="49%" alt="A rover docking to a base standing on girders, on stock: its rear jumps up, its rear wheels break, and it goes on bouncing"> <img src="imgs/loaded-in-flight-stock.gif" width="49%" alt="A plane loaded in the air, on stock: its gears touch with no spring, and it bounces back into the air">

*KSP 1.12.5 and KSP Community Fixes, without this mod, filmed by hand. Left: a rover docking to a base standing on
girders; its springs stiffen for the base's weight, its rear jumps up and its rear wheels break
([save and protocol](checking/docking.md)). Right: a plane loaded on its approach and landed by MechJeb; its gears
touch with no spring, and it bounces back into the air for nearly five seconds
([save and protocol](checking/loaded-in-flight.md)).*

The cause: KSP sizes every spring for the whole vessel's weight shared among the wheels on the ground, whatever else
carries the vessel, and no rule could size it right in every case; and it does not save the spring, which a vessel
loaded in the air only gets back once a wheel touches (see [The culprits](#the-culprits)).

## Why it matters

To size a spring, you must know the weight it carries. KSP's answer is a simple rule, worked again at every physics
step: each wheel on the ground carries the whole vessel's weight, divided by the number of wheels on the ground. That
is close enough for a rover standing on its wheels alone. It goes wrong as soon as something else carries part of the
vessel:

- **A rover docks to a base that stands on its own legs or girders.** Both become one vessel: each wheel of the rover
  now gets a share of the base's weight too, though the base still stands on its own legs. The rover's springs stiffen
  many times over, at once, and push it up off the ground.
- **A crane grabs a vessel still resting on the ground.** Its springs stiffen for a weight the ground still carries,
  and push the crane up.

## The culprits

### The whole vessel's weight on the wheels on the ground

KSP shares the whole vessel's weight equally among its wheels on the ground, again at every physics step, whatever
else carries the vessel ([the base model](../how-ksp-sets-a-suspension/the-base-model.md)).
`SuspensionLoadBalancer.FixedUpdate`, a vessel module, gives each suspension the weight it carries,
`sprungMassGravity`: the vessel's mass times the surface gravity in g, rounded to the tenth, shared equally between the
wheels on the ground:

```csharp
num = Math.Round(num * vessel.gravityMultiplier * vessel.mainBody.GeeASL * 10.0) / 10.0;
...
share = Mathf.Round(100f / divisor) / 100f;
suspensionModules[j].sprungMassGravity = Mathf.Max((float)(num * (double)share * (double)multiplier), minMass);
```

`ModuleWheelSuspension.SuspensionSpringUpdate` then turns that weight into a spring, and the spring into a damper.

### No rule can do better

A better rule would not do. There are only two ways to know what a wheel carries:

- **Work it out**, from the vessel's mass and the wheels' positions. That holds while the vessel stands on its wheels
  alone. Once a base's legs, or the ground under a grabbed vessel, carry part of it, how the weight splits between them
  and the wheels no longer follows from the masses: it depends on how stiff each support is, so on the very springs
  being sized.
- **Measure it**: the physics engine knows the force on each wheel. But that force is the one the spring gives now: a
  spring sized from it follows its own output, not the weight. Done at every step, it chases a compression, whatever
  holds the vessel. Done once, on a vessel standing still on its wheels alone, it gives the right springs, provided it
  aims at how the vessel stands, not at the same compression for every wheel: with one axle mounted higher, that would
  pile the weight onto the others ([Level on the ground](#the-suspension-window)).

Real suspensions do not follow the load either: a coil spring or a torsion bar keeps its stiffness, and a loaded car
sits lower.

### No spring until the wheel touches

KSP does not save the spring it worked out. A suspension it loads starts with a spring of zero
(`ModuleWheelSuspension.spring`, not persistent), and only gets one from `SuspensionSpringUpdate`, which `FixedUpdate`
calls while the wheel is on the ground. A vessel loaded in the air, a plane on its approach, touches with no spring.

The wheel is late to notice, too: VehiclePhysics moves the spring's rest position by at most 0.02 of the travel per physics
step (`springSlerpRate`), and without a spring, that position is all the way in. The vessel sinks unopposed for the
first steps, then meets the whole spring at once, near the end of the travel, and is thrown back up.

## Checking the culprit

Each case has its page: the craft or save it starts from, the protocol, what it shows on stock and with this mod as
installed, and the scripts that play it, through [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer),
in an install of KSP 1.12.5 with KSP Community Fixes (and MechJeb, for the plane). A light probe on the runway,
a light rover on Eve and a landing leg swung against a fuel tank are checked in
[Damper Bounce](../damper-bounce/README.md#checked): their damper throws them. The craft and the saves were made
without this mod: with this mod, their suspensions have the default setting, and the fix works it out at the first
physics step that sees them ([Default or manual](#default-or-manual)).

### A rover docking to a base standing on girders

A rover of 1.17 t driven into the docking port of a base of about 45 t standing on four girders, the docking filmed at
the top of this page: on stock, its springs stiffen 30 to 150 times over as it docks, its two rear wheels break and
three leave the ground; with this mod, each keeps its spring, and the rover stays on its four wheels, still.

**→ Full chapter: [Checking the culprit: a rover docking to a base standing on girders](checking/docking.md)**

### A plane loaded in the air

A plane of 5.5 t, saved on its approach, loaded and landed by an autopilot: on stock, its gears have no spring as they
touch, and it bounces back into the air for five seconds; with this mod, the springs are there, and it stays on the
runway.

**→ Full chapter: [Checking the culprit: a plane loaded in the air](checking/loaded-in-flight.md)**

## Features

This fix adds to the game what stock does not have: a window to set the suspensions, a levelling, warnings, a ramp.
Each feature has its page, played by a script with this mod only (stock has nothing to compare with), so that a
regression, a new version of KSP or of this mod, shows at once.

[The default setting](#default-or-manual), and what the player says or takes over:

- **[The default setting in the hangar](features/editor.md)**: a lander on four tanks with a leg each, set without a click; one
  tank said apart, one leg set by hand, kept by the craft file and by the launch.
- **[The default setting worked out again](features/reworked.md)**: once a decoupler has fired, and at another body; not when a
  save loads.
- **[Who carries whom](features/links.md)**: across a docking port, each vessel set for itself until the player says
  otherwise; kept by the save, forgotten once undocked.
- **[Default and manual](features/modes.md)**: from one to the other and back, no spring changed on the way to manual;
  a levelling leaves the vessel in manual.
- **[A leg put back in EVA construction](features/eva-leg.md)**: set as the legs around it, or left as the player set
  it.
- **[A tall lander with its tanks full](features/tall-lander.md)**: it leans with the default setting, *Full* stands it up again.
- **[A broken wheel](features/broken-wheel.md)**: shown broken, its setting and the others' left as they were.
- **[A truck whose load is moved](features/moved-load.md)**: all its ore moved to one end of its deck, it tilts;
  *Current* brings the deck back to the horizontal, with the springs *Level on the ground* measures.
- **[A plane, on the runway and landed](features/plane.md)**: its nose gear carries half of what a main gear does; the
  three sink alike all the same, full before take-off and nearly empty once landed.
- **[Legs off the ground](features/off-ground.md)**: the default setting shares the lander among all its legs; in *Manual*,
  the legs off the ground unticked, *Current* brings the others back to the target; the save keeps the ticks.

The window's tools and the warnings, all on the light rover of Damper Bounce's
[a light rover on Eve](../damper-bounce/checking/light-rover.md), made again with this mod:

- **[Level on the ground](features/level.md)**: its springs made six times too stiff, then levelled: the
  rover parallel to the ground, every wheel back to a third of its travel in 3 passes, the warning gone.
- **[The warnings in flight](features/warnings.md)**: too stiff, then too soft, then set for its mass: one warning
  each time, on screen and on the toolbar icon, none while nothing changes, gone once set right.
- **[A change of spring spread over time](features/ramp.md)**: its springs raised twentyfold at once: the wheels take
  them over 0.83 s, never more than ×1.07 a step, none broken.
- **[A spring set in the part's window](features/by-hand.md)**: the wheel and its symmetry counterpart set, marked set
  by hand.

## The fix

Each suspension gets a spring, in kN/m, and a damping ratio, saved with the craft and the vessel, that no longer follow
the load from one moment to the next: not a docking, not a grab, not a burn, not a wheel leaving the ground changes
them. A rover docked to a base keeps the springs it had, and each of its wheels goes on carrying what it carried before:
it stays where it was.

<img src="imgs/docking-modded.gif" width="49%" alt="The same docking with this mod: the spring of the rover's wheels, circled in red, reads 49.9 kN/m before and after, and the rover does not move"> <img src="imgs/loaded-in-flight-modded.gif" width="49%" alt="The same landing with this mod: the plane touches the runway and stays on it">

*The same with this mod, filmed by hand. Left: the docking; the spring of the rover's wheels, circled in red, reads
49.9 kN/m before and after, and the rover does not move. Right: the landing; the gears have their springs as they
touch, and the plane stays on the runway.*

In return, a setting no longer follows the load. A crane that lifts a heavy load sinks lower on its wheels, as a real
one would; a lander that has burnt its fuel stands higher. A tall and narrow vessel leans more with its tanks full, 12°
from the vertical against 3° with the game's springs, for one that *Full* stands up again; nearly empty, as it lands, it
stands as with them ([a tall lander with its tanks full](features/tall-lander.md)).

The damper comes from the damping ratio and the mass the suspension was set to carry, with no floor: it grows as the
mass, and a light vessel gets a damper sized for it, not the game's damper of half a ton a wheel
([a damper too strong for a light vessel](../damper-bounce/a-damper-too-strong-for-a-light-vessel.md)). With
[Damper Bounce](../damper-bounce/README.md#the-fix), which bounds every damper for what it moves within a physics
step, this fix writes the damper that bound turns into the damping ratio asked for; where the leg and the part it
hangs from are too light for that, it stops at 90 % of the most a step can take for them.

### Default or manual

Every suspension has the **default** setting until the player takes it over. The fix works that setting out:

- **For which mass**: halfway between empty and full tanks, that of its piece, the parts that stay together when the
  vessel separates. What a decoupler holds counts with it when it has no suspension of its own: the ascent stage above a
  descent stage, the rocket a rover is launched on. Several pieces around the same one, side tanks with a leg each,
  share it. What a docking port or a claw holds does not count, unless the player says so ([Who carries
  whom](#the-suspension-window)).
- **Which share each carries**: the one that balances the vessel about its centre of mass, broken wheels included, so
  that all sink alike: the nose gear of a plane, far from it, gets a softer spring than the main gears. Halfway
  between empty and full, a suspension gets halfway between its two loads. A tank counts half full whatever it holds:
  the default setting does not see a load moved from one to another, *Current* does. A piece that would not balance on its
  own suspensions, because something else holds it too, half of a docked vessel for example, has its mass shared
  equally among them.
- **At rest, not braking**: a plane that brakes hard throws its weight onto its nose gear, which may reach its end-stop
  for a moment, as that of the Aeris 3A does ([a plane, on the runway and landed](features/plane.md)). To go further,
  in *Manual*, tick the nose gear alone and stiffen its spring with the slider, a landing at a time; set in the hangar,
  the value found is saved with the craft.
- **On which body**: the one the vessel is at.
- **When**: at the launch; when a decoupler of the vessel fires; when the vessel reaches another body one can land on;
  when a port or a claw the player said carries something lets go. Loading the vessel again, burning fuel, docking, or
  adding and removing parts in EVA construction change nothing.

A third of the travel is aimed at for that mass: a vessel lands a little stiffer than that, its tanks nearly empty, and
stands a little lower than that with its tanks full.

In **manual**, the fix never changes a setting. Going manual starts from the default setting, for the player to adjust.
**Going back to the default replaces the player's setting**, spring, damping ratio and body: going manual again does not
bring it back.

A wheel or a leg mounted in EVA construction keeps the default setting when the others of its piece have it; on a
piece the player set, it becomes manual, set for its share of the mean mass. One the player had set keeps its setting.

### The suspension window

A button with a spring on the toolbar, in the editors and in flight, opens the *Suspensions* window. It cuts the vessel
into pieces, from its root part: a new piece starts past each decoupler not fired yet, each pair of docking ports
docked, and each claw holding something. A piece is named after the name the player gave it, the name it had before
docking, or its command module, and shows a badge for what separates it from its parent. Hovering its name turns all
its parts green on the vessel; the gear beside it opens the window of the part it is named after. A piece is listed
when it, a piece under it or its parent has suspensions.

For each piece:

- **Default** or **Manual**, for all its suspensions. In *Default*, only the bars, who carries whom and what the piece
  is set for (its mass halfway between empty and full, its mass now, the body) are shown; the rest of this list,
  the spring, *Level on the ground*, the body, the damping ratio and the ticks, comes with *Manual*.
- **One bar per suspension**, with a tick, in *Manual*: ticked, the suspension carries its share of the piece and the
  buttons set it; unticked, it carries nothing, a leg off the ground, and is left as it is (*All* and *None* tick or
  untick them all; in the editor, a tick follows the symmetry; the craft and the save keep it). *Default* counts them all
  ticked. The whole bar is the leg stretched out, filled from the bottom with what is left of it once pushed in, the
  figure under it the compression, a line at the target; under that figure, its spring in kN/m, ticked or not. In the editor, the fill is a band: how far the leg would sink
  with its piece landing empty and full, with what it carries, on the body it is set for (the home body in *Default*);
  *END-STOP* when it would bottom out even empty. In flight, it is the compression measured. Red where the flight warns: under
  15 % of the travel (too stiff) or past 90 % (too soft, near or on the end-stop); amber as it comes near either, under
  20 % or past 75 %; green in between; full and grey in the air, the leg stretched out; full and red when the wheel is
  broken, no spring left. A folded leg shows, in grey and without a warning, what the editor predicts. Hovering a
  bar turns its part green on the vessel; the gear under it opens the part's window.
- **Dry**, **Mean**, **Current** and **Full** set the ticked suspensions for the piece's mass with its tanks empty,
  halfway to full, as they are now, or full (whatever they hold now), shared among its ticked suspensions by
  the centre of mass, as by default, so that they all sink to the compression aimed at. A button stays lit while the ticked
  suspensions hold what it sets for the mass, the body and the compression chosen now.
- **The body** those buttons work for, *Gravity of*, picked with the arrows; in flight, *HERE* brings back the body the
  vessel is at. Changing it changes what is predicted, not the springs, until a button or the slider is used. When the
  vessel leaves the body chosen for another, the choice follows; a body chosen ahead, the one to land on, stays.
- **The spring slider** sets the ticked suspensions to one spring, from 0.05 to 2 times the one *Full* gives. When their
  springs differ, it shows a line at each, the softest and the stiffest beside it, and a warning triangle; its handle
  stands at their mean, and pressing or moving it gives them all the same spring.
- **The damping ratio**: 1 stops a wheel without a bounce, 0.7, the default, lets it overshoot a little, below 0.3 it
  bounces.
- **Level on the ground**, in *Manual* and in flight only, is for what the masses do not tell: wheels mounted at
  different heights, a part to control from mounted at an angle, a load the vessel does not count as its own. It
  measures what each
  ticked wheel of a piece standing still on its legs carries, its centre of mass included, and sets the springs so that
  the part the vessel is controlled from stands parallel to the ground under the wheels, and so that they sink to the
  compression aimed at on average, in a few passes. On flat ground, the navball ends up level. *Control from here* picks
  the part to level. With wheels all mounted at the same height, and that part mounted parallel to them, each sinks to
  the compression aimed at; a wheel mounted higher sinks less, and carries its share all the same. The levelling keeps
  each wheel between 20 and 60 % of its travel: when that is not enough, for a part mounted at an angle, it gets as
  close as it can, and the foot of the window tells the angle left. When a pass no longer brings it closer, it puts back
  the best springs it found. On a slope, it follows the ground, not the horizon, and tells the slope, from 1°. The
  button stays lit while every ticked wheel on the ground still sinks close to where the levelling left it: a load taken
  on or off puts it out.
- **Who carries whom**, for a piece under another: *on its parent*, its mass counts in its parent's setting; *apart*,
  each is set for its own mass; *carries its parent*, the mass of its parent, and of what that parent carries, counts in
  its own setting, as for a landing stage that sets down what sits above it. Across a decoupler, a piece without
  suspensions is by default carried by the one that has some; across a docking port or a claw, they are apart. Only the
  choices that make sense are shown. The choice changes the setting, *Default* or *Manual*, not the load. It is saved with
  the craft and the vessel, and forgotten when the port or the claw lets go.
- **BY HAND** marks a piece one of whose suspensions was set in its part's window.

The foot of the window holds the compression *Manual* aims at, a third of the travel by default, for every piece.

How to play with it, case by case: [the player's guide to suspensions](https://lhervier.github.io/KSP-Fix-NoMoreWorkarounds/wheels/fixed-tuning/en/).

With [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer) installed, a script drives this window
through tools: `suspension_pieces_read` reads it as it shows the pieces, and `suspension_piece_set` does what a click
on a piece does (*Default*, *Manual*, *Dry*, *Mean*, *Current*, *Full*, *Level on the ground*, the spring, the body, the
damping ratio, the link to its parent, the ticks).
`suspension_tuning_read` reads every suspension of the vessel; `suspension_tuning_level` levels them all; and
`suspension_tuning_auto` sets them all for a body and a mass, the vessel's or a typed one, shared by the vessel's
centre of mass or equally. Each stays within the window's bounds (a
compression above 0 and below 100 %). This fix runs the same without the server.

### The part's window

The part's window no longer shows the game's *Spring Strength* and *Damper Strength* sliders, nor its automatic mode,
but a line, *Suspension: Default*, which a click turns into *Suspension: Manual* and back, with the symmetry counterparts.
In manual, it shows *Spring* and *Damping ratio*, as sliders that also take a typed value. The *Spring* slider runs
from 0.05 to 2 times the spring the suspension would get by default, as the game's *Spring Strength* runs from 0.05 to
2 times its own: from soft enough to rest the wheel on its end-stop to twice as stiff as by default. It follows the
vessel's mass while the window is open, and widens to hold a spring set from the suspension window outside it.

### A change of spring, spread over time

A new spring is not put on the wheel at once: it takes over from the old one gradually, over three natural periods
of the suspension, 2π √(m / k), m the mass the suspension carries and k the softer of the two springs. The spring is
multiplied by the same factor at each physics step, from the old value to the new one.

Changed at once, a spring would push with a force many times the weight it carries, the moment it changes, and throw
the vessel: a rover of a quarter of a ton on Eve, its springs raised from 29 to 600 kN/m in one go, jumped and broke
three of its four wheels. Spread over a time longer than the suspension takes to respond, the change lets the vessel
follow it: it rises or sinks gently as the spring stiffens or softens, and the force stays close to its weight. The
same rover, the same change: nothing broken. The time is short for a light suspension (under a second for that
rover) and longer for a heavy one (about three seconds for a leg carrying 23 t at 900 kN/m).

Every setting goes through it: the buttons and the slider of the suspension window, the part's window, the
levelling (which waits until the springs hold their new value before it measures again), and every default
setting, the first one starting from the spring the game had given the suspension.

### Warnings in flight

A setting that does not fit what a suspension carries shows once the vessel stands still: a rover set by hand for Kerbin
sinks less on the Mun, a base lifted by a small crane weighs far more than the crane was set for. When the active vessel
has stood still on the ground for 3 s, its legs and wheels down and touching the ground are judged on their compression
over that time:

- **too stiff** under 15 % of the travel. The game's wheel keeps its rest point at 10 % of the travel at least: a
  spring far too stiff still reads 10 to 12 %, never less. A rover set for a third of its travel on Kerbin sinks about
  14 % on the Mun.
- **too soft** over 90 %, near or on its end-stop.

Then a message shows on screen, once per landing: *Suspensions: 4 too stiff for what they carry. Open the Suspensions
window to level them.* It names only what was found. The toolbar button of the suspension window bears an orange
warning triangle for as long as the fault lasts. A wheel bumping as the vessel moves or touches down is no warning:
only a vessel standing still is judged. The warning is armed again when the vessel leaves the ground, another vessel
becomes active, or a spring changes.

### The settings

In the mod's `settings.cfg` file: `enabled = false` in the `FixedTuning` node gives the suspensions back to the game, as
without this fix; the mod's other fixes are not supported then. `FixedTuning`'s `compression` and `FixedTuning`'s
`damping` are the compression and the damping ratio the default setting aims at, and the compression the window offers by default.
`FixedTuning`'s `tipMargin` is how many times the springs' righting moment must exceed the weight's tipping moment for a
prediction made with the centre of mass (`suspension_tuning_auto`); 0 removes the bound.

### In the fix's code

Everything is in [Src/Wheels/FixedTuning/FixedTuning.cs](../../../Src/Wheels/FixedTuning/FixedTuning.cs), with the
window in [Src/Wheels/FixedTuning/UI/](../../../Src/Wheels/FixedTuning/UI/), the vessel cut into its pieces in
[Src/Wheels/FixedTuning/Pieces/](../../../Src/Wheels/FixedTuning/Pieces/), the levelling in
[Src/Wheels/FixedTuning/Leveller.cs](../../../Src/Wheels/FixedTuning/Leveller.cs) and the default setting in
[Src/Wheels/FixedTuning/AutoTuning.cs](../../../Src/Wheels/FixedTuning/AutoTuning.cs). The setting itself is a part
module, `ModuleSuspensionTuning`, which [ModuleManager](https://github.com/sarbian/ModuleManager) adds to every part
with a `ModuleWheelSuspension`. Another, `ModuleSuspensionLink`, added to decouplers, docking ports and claws, keeps who
carries whom.

A prefix of `ModuleWheelSuspension.SuspensionSpringUpdate` skips the game's setting of a suspension that has one:

```csharp
ModuleSuspensionTuning tuning = Tuning(__instance);
return tuning == null || !tuning.IsTuned;
```

A prefix of `ModuleWheelSuspension.FixedUpdate` writes the spring at every step, its wheel on the ground or in the
air, and the damper in the module's own field, which Damper Bounce starts from; on the wheel too, while Damper Bounce
is off. The damper aims at 2 ζ √(k m), ζ the damping ratio, k the spring, m the mass the suspension was set to carry:

```csharp
double aimed = 2.0 * damping * Math.Sqrt(Math.Max(spring, 0f) * Math.Max(share, 0f));
```

Damper Bounce makes a damper c into c / (1 + c dt / m) on the wheel, m the mass the leg and its parent move within a
step: while it is on, the fix writes the c that comes out as the damper aimed at, that aim held to 90 % of m / dt:

```csharp
if (aimed >= ImplicitCeiling * most)
{
    aimed = ImplicitCeiling * most;
    capped = true;
}
damper = aimed / (1.0 - aimed * dt / movedMass);
```

The spring is written at every step, because the game sets it back:

```csharp
// The game sets the spring back to 0 when the vessel's part count changes, or it docks: write at every step.
if (wheel.wheelCollider.springRate != spring)
{
    wheel.wheelCollider.springRate = spring;
}
```

## Work in progress

- **The setting the suspension follows.** If the spring or the damping ratio applied were not the player's, a vessel
  would sit higher or lower than set, and settle with more or less bounce than chosen. To check it, with
  [KSP Diag - Suspension](https://github.com/lhervier/KSP-Diag-Suspension):
  - the spring: a rover at rest on flat ground, its spring changed from the suspension window; each wheel's
    compression moves with it, and where it settles, the compression times the wheel's travel equals the load the
    wheel carries over its spring;
  - the damping ratio: a capsule on landing legs dropped from a few tens of centimetres, once for each damping ratio
    set; the Diag's graph, which draws each suspension's compression at every physics step, overshoots and settles
    as that ratio says, not at all at 1, a little below it.
- **The checked cases with levelled suspensions.** The checked cases of every fix were played with suspensions set
  by prediction: as the vessel loads, or by `suspension_tuning_auto`. Played again with their suspensions set
  by *Level on the ground*, a vessel that bounces, slides or tips over where it stood still would be a fault of the
  levelling.
- **Vessels docked by [KAS](https://github.com/ihsoft/KAS).** Read in its code, not played. A cable let out, a tow bar or
  a link left undocked keeps two vessels, each with its own setting: nothing to do. But a winch with its connector locked
  on its load, or a TJ-1, TJ-2 or RTS-1 link set to docked, makes one vessel of the two without a docking port, and this
  fix sees a single piece. Nothing changes as they dock, but a setting worked out while they are docked (a decoupler
  fired, another body reached, a button of the window) shares the mass of both among all their suspensions, and stays
  once they part. To do: cut the vessel at such a link as at a docking port, each side set for itself unless the player
  says who carries whom; then play it, with a winch crane and with a rover linked by a TJ-1.
