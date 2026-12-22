# Steering Scrub

Part of [No More Workarounds](../../../README.md#wheels), [Wheels](../README.md): a fix of the angles the steered
wheels of a vessel take.

> **In KSP, the wheels of a turning rover do not steer around one point.** Each asks for a turn of its own: a wide
> rover or a crane drags its tyres sideways, and they brake it.

![A rover seen from above, steered to full lock, the axle of each wheel drawn: they part in KSP, they meet with this mod](imgs/axles.gif)

*KSP 1.12.5 and KSP Community Fixes, without this mod, then with it: the rover of the
[checked page](checking/turning.md), at rest, its steering moved from straight to full lock. A line drawn over the
picture extends the axle of each wheel, from the angles read in the game; the ring is the point all four share, the
centre of the turn. In KSP, past two thirds of the lock, there is none: each wheel pulls towards a turn of its own, and
the tyres drag.*

The cause: the game places the centre of the turn from the length of the vessel, never from its width nor from the
maximum angle of its wheels, then cuts the angle of each wheel on its own (see [The culprit](#the-culprit)). This fix
points every wheel at one centre, the nearest they can all reach.

## What changes when you drive

A vessel turns differently than in KSP, closer to what a real one does:

- **It goes faster in a turn**, at the same throttle: its tyres no longer brake it. A light, tall rover steered to full
  lock may tip over where their drag held it back: slow down before you turn hard, on the Mun above all.
- **Its outer wheels steer less than their sliders allow**: they follow a wider circle than the inner ones, which alone
  reach their maximum angle.

The fix sets where the wheels point, not how the tyres grip: taken fast, a turn still widens as the tyres slip
outwards, more so when the lighter axle leads. The rover of the [checked page](checking/turning.md), lighter at the
rear, turns 7 to 10 % wider in reverse than geometry gives at 1.6 to 2 m/s, and within 2 % of it both ways at 0.7 m/s.

## The culprit

### The wheels of a rover steer around different points

A vessel turns without dragging its tyres when the axles of all its wheels meet at one point, the centre of the turn:
the inner wheels steer more than the outer ones. The game does look for such a point, but from the distance between the
wheels and the centre of mass along the vessel alone. On a wide vessel, close to full lock, that point falls beside its
inner wheels or between its wheels: they would have to steer further than they can, each stops at its own maximum
angle, and the axles no longer meet. The game also picks the side a wheel steers to from the centre of mass, not from
the centre of the turn: the middle wheels of a crane may steer the wrong way.

**→ Full chapter: [The wheels of a rover steer around different points](the-wheels-steer-around-different-points.md)**

## Checked

Measured on the Mun, on stock, then with this mod as installed, in an install with KSP Community Fixes, the vessel and
each of its wheels read at every other physics step.

- **A rover and a crane turning**: a rover of 0.6 t on four S2 wheels and a crane of 19 t on six TR-2L wheels, set off
  with their steering held. On stock, at full lock, a wheel points up to 13.6° away from where geometry wants it, and
  the tyres of the crane push sideways with 14.6 kN. With this mod, every wheel points where geometry wants it, both
  follow the turn it gives within 4 %, and the tyres of the crane push with 3.2 kN.

  **→ Full chapter: [Checking the culprit: a rover and a crane turning](checking/turning.md)**

- **A rover moving sideways**: the same rover, the steering of its rear wheels inverted. On stock, its wheels are not
  parallel, up to 34° apart, and it turns by 48° in 8 s. With this mod, they are parallel, and it goes sideways, its
  nose still within 2°.

  **→ Full chapter: [Checking the culprit: a rover moving sideways](checking/crab.md)**

- **A rover steered like a car**: the same rover, the steering and the motor of its rear wheels off. On stock, its front
  wheels steer as if the rear ones did too: at 40 % of the lock, it turns 1.9 times as wide as geometry gives. With this
  mod, it turns around a point level with its rear axle, within 3 % of geometry, forwards and in reverse.

  **→ Full chapter: [Checking the culprit: a rover steered like a car](checking/car.md)**

The saves, the scripts and the `KSP.log` of every session are in
[the runs of Steering Scrub](../../../ksp-auto-tests/wheels/steering-scrub/README.md).

## The fix

At every physics step, the fix works out one centre for all the steered wheels of the vessel, and gives each wheel the
angle that points at it. The centre is the nearest one that every wheel can point at within its share of its own
maximum angle: the stick, times that maximum, which is the wheel's slider, less as it goes faster.

- **Along the vessel**, the centre is level with the wheels that do not steer, as on a car. When all of them steer,
  it is where the turn is the tightest: halfway between the front and the rear when their maximum angles are the same.
- **Inverted steering.** All the steered wheels inverted: the vessel turns to the other side. The front ones or the
  rear ones, all of them: the wheels stay parallel, and the vessel moves sideways, unless some of its wheels do not
  steer. Any other mix: an inverted wheel takes the opposite angle.
- **A wheel off the ground** for more than 3 s no longer counts: the wheels of a rover a crane carries do not change
  how the crane turns.
- **A plane** with a single steered wheel, its nose wheel, keeps the angles of the game: read on the *Aeris 3A*, 30° at
  full lock and 12° at 40 %, as the game asks.

## Settings

Its `SteeringScrub` node in `GameData/KSPFixNoMoreWorkarounds/PluginData/settings.cfg`, read once, when KSP starts:

```
// The steered wheels of a vessel all point at the centre of one turn, the tightest they can make: a wide rover or a
// crane steered to full lock no longer drags its tyres sideways. On stock, that centre is worked out from the wheelbase
// alone, each wheel stops at its own maximum angle, and the tyres fight each other. Writes one line when installed, none
// afterwards.
SteeringScrub
{
    enabled = true
    logLevel = Info
}
```
