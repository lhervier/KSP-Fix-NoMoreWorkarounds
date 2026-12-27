# Fixed Tuning

Part of [No More Workarounds](../../../README.md#wheels), [Wheels](../README.md): the player sets each suspension,
and nothing changes that setting behind the player's back. A change of how suspensions are set, which changes how you
play with them.

**→ How to play with it: [the player's guide to suspensions](https://lhervier.github.io/KSP-Fix-NoMoreWorkarounds/wheels/fixed-tuning/en/)**
([en français](https://lhervier.github.io/KSP-Fix-NoMoreWorkarounds/wheels/fixed-tuning/fr/)): five short illustrated
chapters, from why the stock springs cannot work to levelling a truck you have just unloaded.

> **In KSP, suspensions throw light vessels off the ground, and push vessels up when something else carries them.** A
> light probe leaves the runway on its own legs, a light rover that stands still on Kerbin bounces on and on on Eve, a
> leg swung against a fuel tank throws its vessel sideways, a rover docked to a base standing on its own legs or
> girders jumps up on its wheels, and a crane that grabs a vessel still resting on the ground is pushed up.

![A rover docking to a base standing on girders, on stock: its rear jumps up, its rear wheels break, and it goes on bouncing](imgs/docking-stock.gif)

The cause: KSP sizes every spring for the whole vessel's weight shared among the wheels on the ground, whatever else
carries the vessel, and no rule could size it right in every case; and it works the damper out from that spring alone,
too strong for a light vessel (see [The culprits](#the-culprits)).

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

The damper is no better off. KSP works it out from the spring alone, and from a weight of at least half a ton: for a
vessel of a few hundred kilograms, it is so strong that it throws the vessel off the ground, on Eve more than
anywhere.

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

### A damper too strong for a light vessel

KSP works a suspension's damper out from its spring alone, so that it only grows as the square root of the mass, and
acts as if each wheel carried at least half a ton: a probe of 100 kg gets the damper of a far heavier vessel, and is
thrown by it. On Eve, the automatic sliders and the high gravity patch make that damper stronger still, and a light
rover never comes to rest there. Against the side of a fuel tank, a light vessel's leg reads a compression it does not
make, and its damper throws it sideways.

**→ Full chapter: [A damper too strong for a light vessel](a-damper-too-strong-for-a-light-vessel.md)**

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
in an install of KSP 1.12.5 with KSP Community Fixes (and MechJeb, for the plane). The craft and the saves were made
without this mod, their suspensions never set: with this mod, the fix sets them at the first physics step that sees
them, from the vessel's mass shared equally among them ([Suspensions never set](#suspensions-never-set)). The bench of a
rover docked to a base standing on the ground is in [Work in progress](#work-in-progress).

### A light probe on the runway

A probe of 100 kg on three LT-05 legs, launched onto the runway: on stock, it leaves the runway the moment physics
starts, no leg on the ground 99 % of the time, at up to 101 m/s; with this mod, it settles on its legs within half a
second, and stays there.

**→ Full chapter: [Checking the culprit: a light probe on the runway](checking/probe.md)**

### A light rover on Eve

A rover of a quarter of a ton on four RoveMax S2 wheels, loaded on Eve: on stock, it bounces and never comes to rest,
no wheel on the ground 64 % of the time; with this mod, it stays on its wheels, under 4 mm/s.

**→ Full chapter: [Checking the culprit: a light rover on Eve](checking/rover-eve.md)**

### A landing leg swung against a fuel tank

A light vessel swings a landing leg on a rotation servo against the side of a fuel tank, ten times in a row: on stock,
it is thrown sideways at up to 14 m/s, and breaks apart in seven trials out of ten; with this mod, it is pushed aside
at 2.4 m/s (median), undamaged, in ten trials out of ten.

**→ Full chapter: [Checking the culprit: a landing leg swung against a fuel tank](checking/tank-graze.md)**

### A plane loaded in the air

A plane of 5.5 t, saved on its approach, loaded and landed by an autopilot: on stock, its gears have no spring as they
touch, and it bounces back into the air for five seconds; with this mod, the springs are there, and it stays on the
runway.

**→ Full chapter: [Checking the culprit: a plane loaded in the air](checking/loaded-in-flight.md)**

## Features

This fix adds to the game what stock does not have: a window to set the suspensions, a levelling, warnings, a ramp.
Each feature has its page, played by a script with this mod only (stock has nothing to compare with), so that a
regression, a new version of KSP or of this mod, shows at once. All of them on the light rover of
[a light rover on Eve](checking/rover-eve.md), made again with this mod:

- **[Level on the ground](features/level.md)**: its springs made six times too stiff, then levelled: the
  rover parallel to the ground, every wheel back to a third of its travel in 3 passes, the warning gone.
- **[The warnings in flight](features/warnings.md)**: too stiff, then too soft, then set for its mass: one warning
  each time, on screen and on the toolbar icon, none while nothing changes, gone once set right.
- **[A change of spring spread over time](features/ramp.md)**: its springs raised twentyfold at once: the wheels take
  them over 0.83 s, never more than ×1.07 a step, none broken.
- **[A spring set in the part's window](features/by-hand.md)**: the wheel and its symmetry counterpart set, marked set
  by hand.

## The fix

Each suspension gets a spring, in kN/m, and a damping ratio, saved with the craft and the vessel. Nothing changes them
behind the player's back: not a docking, not a grab, not a burn, not a wheel leaving the ground. A rover docked to a
base keeps the springs it had, and each of its wheels goes on carrying what it carried before: it stays where it was.

![The same docking with this mod: the spring of the rover's wheels, circled in red, reads 49.9 kN/m before and after, and the rover does not move](imgs/docking-modded.gif)

In return, a setting no longer follows the load. A crane that lifts a heavy load sinks lower on its wheels, as a real
one would; a lander that has burnt its fuel stands higher; a rover set for Kerbin sinks less on the Mun. When the load
changes for good, set the suspensions again.

The damper comes from the damping ratio and the mass the suspension was set to carry, with no floor: it grows as the
mass, and a light vessel gets a damper sized for it ([a damper too strong for a light vessel](a-damper-too-strong-for-a-light-vessel.md)).
[Damper Bounce](../damper-bounce/README.md#the-fix) then sizes it for what it moves within a physics step.

### The suspension window

A button with a spring on the toolbar, in the editors and in flight, opens the *Suspensions* window. It cuts the vessel
into pieces, from its root part: a new piece starts past each decoupler not fired yet, each pair of docking ports
docked, and each claw holding something. A piece is named after the name the player gave it, the name it had before
docking, or its command module, and shows a badge for what separates it from its parent: hovered, that part turns
green on the vessel; clicked, its window opens. A piece is listed when it, a piece under it or its parent has
suspensions.

For each piece:

- **One bar per suspension**, with a tick that chooses which ones the buttons set (*All* and *None* tick or untick
  them all; in the editor, a tick follows the symmetry). In the editor, the bar is a band: how far the leg would sink
  with its piece landing empty (bottom) and full (top), with what it carries, on the body chosen; *END-STOP* when full
  it would bottom out. In flight, it is the compression measured: amber past three quarters of the travel, red on the
  end-stop, grey in the air; a folded leg shows, in grey and without a warning, what the editor predicts. The gear
  under a bar opens its part's window.
- **Dry**, **Current** and **Full** set the ticked suspensions for the piece's mass with its tanks empty, as they are
  now, or full (whatever they hold now), shared equally among its suspensions, without the centre of mass, so that they
  sink to the compression aimed at. A button stays lit while the ticked suspensions hold what it sets for the mass, the
  body, the compression and the damping ratio chosen now.
- **The spring slider** sets the ticked suspensions to one spring, from 0.05 to 2 times the one *Full* gives.
- **Level on the ground**, in flight only, measures what each ticked wheel of a piece standing still on its legs
  carries, its centre of mass included, and sets the springs so that the part the vessel is controlled from stands
  parallel to the ground under the wheels, and so that they sink to the compression aimed at on average, in a few
  passes. On flat ground, the navball ends up level. *Control from here* picks the part to level.
  With wheels all mounted at the same height, and that part mounted parallel to them, each sinks to the compression aimed
  at; a wheel mounted higher sinks less, and carries its share all the same. The levelling keeps each wheel between 20
  and 60 % of its travel: when that is not enough, for a part mounted at an angle, it gets as close as it can, and the
  foot of the window tells the angle left. When a pass no longer brings it closer, it puts back the best springs it
  found. On a slope, it follows the ground, not the horizon, and tells the slope, from 1°. The button stays lit while every ticked wheel on the ground still sinks close to where the
  levelling left it: a load taken on or off puts it out.
- **Who carries whom**, for a piece under another: *on its parent*, its mass counts in its parent's *Dry*, *Current* and
  *Full* (the default for a piece without suspensions); *apart*, each is set for its own mass (the default for a piece with
  suspensions); *carries its parent*, the mass of its parent, and of what that parent carries, counts in its own
  setting, as for a landing stage that sets down what sits above it. Only the choices that make sense are shown. The
  choice changes the setting, not the load.
- **BY HAND** marks a piece one of whose suspensions was set in its part's window.

The foot of the window holds what every piece shares: the body the springs are predicted for, picked with the arrows
(*Predict on* in the editor; *Gravity of* in flight, where *HERE* brings back the body the vessel is at), the
compression aimed at (a third of the travel by default) and the damping ratio (0.7 by default: 1 stops a wheel without
a bounce, 0.7 lets it overshoot a little, below 0.3 it bounces).

How to play with it, case by case: [the player's guide to suspensions](https://lhervier.github.io/KSP-Fix-NoMoreWorkarounds/wheels/fixed-tuning/en/).

With [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer) installed, a script drives this window
through tools: `suspension_pieces_read` reads it as it shows the pieces, and `suspension_piece_set` does what a click
on a piece does (*Dry*, *Current*, *Full*, *Level on the ground*, the spring, the link to its parent, the ticks).
`suspension_tuning_read` reads every suspension of the vessel; `suspension_tuning_level` levels them all; and
`suspension_tuning_auto` sets them all for a body and a mass, the vessel's or a typed one, shared by the vessel's
centre of mass or equally, a setting the window itself no longer offers. Each stays within the window's bounds (a
compression above 0 and below 100 %). This fix runs the same without the server.

### Suspensions never set

A vessel launched from the editor with suspensions never set stops on a question, *Suspensions not set*: *Set them for
&lt;body&gt; and launch*, the body chosen in the window, from the vessel's full mass shared equally among all its
suspensions; *Launch as they are*; or *Cancel*.

A suspension never set is set at the first physics step the fix sees it: a part placed alone in EVA construction, a
leg taken out of a container and attached by a Kerbal, a vessel from before the fix was installed, a vessel launched
as it is. It gets the setting predicted from the vessel's mass shared equally among all its suspensions, on the body
the vessel is at, at the default compression and damping ratio (0.7).

### The part's window

The part's window no longer shows the game's *Spring Strength* and *Damper Strength* sliders, nor its automatic mode,
but *Spring* and *Damping ratio* (see [Work in progress](#work-in-progress)). The *Spring* slider runs from 0.05 to 2
times the spring a suspension never set would get on this vessel, as the game's *Spring Strength* runs from 0.05 to 2
times its own: from soft enough to rest the wheel on its end-stop to twice as stiff as the default. It follows the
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
levelling (which waits until the springs hold their new value before it measures again), and the first setting of a
suspension never set, which starts from the spring the game had given it.

### Warnings in flight

A setting that does not fit what a suspension carries shows once the vessel stands still: a rover set for Kerbin
sinks less on the Mun, a lander set for its full tanks stands high once it has burnt them. When the active vessel has
stood still on the ground for 3 s, its legs and wheels down and touching the ground are judged on their compression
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

In the mod's `settings.cfg` file: `enabled = false` in the `FixedTuning` node gives the suspensions back to the game, as without this fix;
the mod's other fixes are not supported then. `FixedTuning`'s `compression` and `FixedTuning`'s `damping` are the compression
and the damping ratio the window offers by default, and that a suspension never set gets. `FixedTuning`'s `tipMargin` is
how many times the springs' righting moment must exceed the weight's tipping moment for a prediction made with the
centre of mass (`suspension_tuning_auto`); 0 removes the bound.

### In the fix's code

Everything is in [Src/Wheels/FixedTuning/FixedTuning.cs](../../../Src/Wheels/FixedTuning/FixedTuning.cs), with the
window in [Src/Wheels/FixedTuning/UI/](../../../Src/Wheels/FixedTuning/UI/), the vessel cut into its pieces in
[Src/Wheels/FixedTuning/Pieces/](../../../Src/Wheels/FixedTuning/Pieces/), the levelling in [Src/Wheels/FixedTuning/Leveller.cs](../../../Src/Wheels/FixedTuning/Leveller.cs) and the question
at launch in [Src/Wheels/FixedTuning/LaunchCheck.cs](../../../Src/Wheels/FixedTuning/LaunchCheck.cs). The setting itself is a part module,
`ModuleSuspensionTuning`, which [ModuleManager](https://github.com/sarbian/ModuleManager) adds to every part with a
`ModuleWheelSuspension`.

A prefix of `ModuleWheelSuspension.SuspensionSpringUpdate` skips the game's setting of a suspension that has one:

```csharp
ModuleSuspensionTuning tuning = Tuning(__instance);
return tuning == null || !tuning.IsTuned;
```

A prefix of `ModuleWheelSuspension.FixedUpdate` writes the spring at every step, and the damper in the module's own
field, which Damper Bounce starts from. The damper aims at 2 ζ √(k m), ζ the damping ratio, k the spring, m the mass
the suspension was set to carry:

```csharp
double aimed = 2.0 * damping * Math.Sqrt(Math.Max(spring, 0f) * Math.Max(share, 0f));
```

The spring is written at every step, because the game sets it back:

```csharp
// The game sets the spring back to 0 when the vessel's part count changes, or it docks: write at every step.
if (wheel.wheelCollider.springRate != spring)
{
    wheel.wheelCollider.springRate = spring;
}
```

### Limits

- **A leg against the side of another vessel still gets kicks.** The suspension takes the side of a tank for ground;
  its ray, nearly parallel to a curved side, can meet it already deep inside from one step to the next, and the damper
  pushes back against a compression the leg does not make. The vessel is pushed aside, but no longer broken apart:
  [A landing leg swung against a fuel tank](checking/tank-graze.md).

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
- **A rover docked to a base standing on the ground.** The docking filmed at the top of this page and in
  [The fix](#the-fix) was driven by hand: on stock, the rover's rear jumps up and its rear wheels break; with this mod,
  it stays where it was. It has no page played by a script yet, on stock and with this mod, as the other cases have.
  Its save is in [`ksp-auto-tests/wheels/fixed-tuning/guide/`](../../../ksp-auto-tests/wheels/fixed-tuning/guide/).
- **The default setting of a vessel made of several pieces.** Suspensions never set share the mass of the whole vessel
  equally, whichever piece they are on. A rover launched on its rocket without having been set, or already docked to a
  base in a game from before the fix was installed, is then set for its share of the rocket or the base, far too stiff
  for the rover alone, and keeps that setting once separated: read in the code, not played yet. Each piece should be
  set for its own mass. The difficulty is a base without suspensions: a piece without suspensions counts by default as
  resting on its parent, so its mass could still end up on the rover's wheels. Until then, set the rover in the
  suspension window, *Full* or *Dry* on its own piece.
- **The default setting and the centre of mass.** Suspensions never set share the vessel's mass equally, wherever its
  centre of mass is: a wheel close to it carries more than its share, and sinks deeper than aimed at. The two planes of
  [Integration: planes landing](../../common/integration/planes-landing.md), never set, stand with their main gears
  pushed in by 40 %, and their nose gear by about 20 %, where 33 % is aimed at. To study: whether the default setting
  should follow the centre of mass, on top of the vessel's mass.
- **Typing a value in the part's window.** The spring and the damping ratio shown in the part's window do not take a
  typed value reliably yet: set them from the suspension window.
- **The checked cases with levelled suspensions.** The checked cases of every fix were played with suspensions set
  by prediction: as the vessel loads, or by `suspension_tuning_auto`. Played again with their suspensions set
  by *Level on the ground*, a vessel that bounces, slides or tips over where it stood still would be a fault of the
  levelling.
