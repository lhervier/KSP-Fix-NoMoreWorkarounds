# Terrain

Part of [No More Workarounds](../../../README.md#ground), [Ground](../README.md): the terrain quads a craft stands
on, and every vertex inside them. Where the rounding strikes them in the stock code, how this fix takes it away, how
that is checked, what keeps working, what it makes worse, and what is still to check.

> **The ground KSP builds under a craft is never built at the same height twice.** Load a save, come back
> to a craft left parked, switch to a craft far away, drive a few hundred metres: each time the ground is
> built again, the surface the craft stands on comes back a little higher or a little lower — a few
> centimetres on Kerbin, less on smaller worlds, and up to seventy on Earth in Real Solar System.

**We recommend [BurstPQS](https://github.com/Phantomical/BurstPQS), next to this mod.** It builds the terrain in
place of stock, far faster (its authors give about six times, in parallel and compiled by KSPBurst), and in double
precision: on the bodies it builds, the ground holds still without this fix, and the
[seam between subdivision levels](limits/stock/the-seam-between-subdivision-levels.md) closes. This fix steps back by
itself on those bodies, and goes on correcting the statics, the scatter, and the bodies BurstPQS leaves to stock.

## Why it matters

It throws crafts into the air. Each time the ground is built again, it is a coin toss: if it comes back
lower, the craft drops a centimetre or two, and nothing happens; if it comes back higher, the craft starts
inside it, and the physics engine pushes it out, hard, upwards. That is the lander that hops the moment a
load ends, the base that tears itself apart at its first load, the rover that jumps over nothing. Every
moment the ground is built again is told in
[Why the moving ground matters](../how-ksp-builds-the-ground/README.md#why-the-moving-ground-matters).

## The culprit

Stock places a terrain quad, and every vertex inside it, through a Unity `Transform`: a vector 600 km long
stored in a float. Each value is rounded on its own, through the frame of the moment.

The rounding itself, shared with the statics and the scatter, is told once in
[A float at planet scale](../how-ksp-builds-the-ground/README.md#a-float-at-planet-scale).

**→ Full chapter: [The culprit: the ground](the-culprit.md)**

## The fix

Two Harmony patches redo in double the two placements that go through a float at planet scale: the origin
of each quad, and each vertex inside it. The two 600 km vectors cancel before anything reaches a float,
which is then only asked to hold a distance within the quad. Only the quads a craft can stand on are
touched. It is on by default; `enabled = false` in the `Terrain` node turns it off ([Settings](../../common/settings.md)).

**→ Full chapter: [The fix: the ground](the-fix.md)**

## Checked

Each situation where a craft meets the ground is measured twice, without this fix and with it, in an
install with [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run: KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1, the instruments and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocols — and this fix, or
not. [KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel) reads the craft,
[KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight) the ground under it, and
in flight [KSP Diag - Terrain Quads](https://github.com/lhervier/KSP-Diag-TerrainQuads) the quads it is
made of. In each summary, the first figure is without this fix, the second with it.

- **Loading the same save**, six times, on the four stock worlds and the Moon and Earth of
  [Real Solar System](https://github.com/KSP-RO/RealSolarSystem), on stock then with this mod: the ground
  comes back over 192 mm on Kerbin and 923 mm on Earth on stock, within 0.03 mm and 0.40 mm with this mod;
  the craft comes to rest within 0.4 mm, and KSP no longer has to move it.

  **→ Full chapter: [Checking the ground: loading the same save](checking/loading.md)**

- **Coming back to a craft left parked**, driving away until it unloads, then back, six times in one
  flight, on stock then with this mod: its ground comes back over 51.5 mm on stock, within 0.019 mm with this
  mod, and the craft within 0.005 mm.

  **→ Full chapter: [Checking the culprit: coming back to a craft left parked](checking/approach.md)**

- **Switching to a craft far away**, the same save loaded six times, then a capsule 1.97 km away switched to, on
  stock then with this mod: its ground spreads over 122.1 mm on stock, within 0.002 mm with this mod, and the
  capsule within 0.034 mm; the switch itself moves nothing.

  **→ Full chapter: [Checking the culprit: switching to a craft far away](checking/switching.md)**

- **Driving on while the world moves**: every 500 m a rover drives, KSP moves the floating origin back onto
  it, and the ground with it. Read on the same spot across three such moves, on stock then with this mod, the
  ground under the rover jumps by up to 14.9 mm on Kerbin and 163.9 mm on Earth on stock, and stays within
  0.033 mm and 0.105 mm with this mod.

  **→ Full chapter: [Checking the ground: driving on while the world moves](checking/driving.md)**

- **In flight**, a rocket from the launchpad to the sea, its quads of the highest level written about once
  a second, on stock then with this mod: two quads built at different moments step by up to 33.6 mm where they meet
  on Kerbin and 424 mm on Earth, and by 0.69 mm and 1.6 mm at most with this mod.

  **→ Full chapter: [Checking the ground: in flight](checking/flight.md)**

**This is also the last proof that the culprit is the right one.** The fix changes where a subtraction
happens, and nothing else about the values placed; were the cause elsewhere, reordering that subtraction
would have left the spread untouched.

The saves, the scripts and the `KSP.log` of every session, both ways, are in
[the runs of the ground](../../../ksp-auto-tests/ground/terrain/README.md).

## Non-regression tests

What works without this fix still works with it, one mod at a time: played in game with this fix, and
compared with the game without it where the two have to be told apart. Unless a page says otherwise, each
test is played in KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1 and this fix, plus
the instrument and the mods it names. Two tests cover every fix at once:
[existing saves](../../common/existing-saves.md), told in [what the fixes share](../../common/README.md), and
[this mod's safeguard](../../common/planet-frame/safeguard.md), told with [Planet Frame](../../common/planet-frame/README.md).

### Stock

**The map view: nothing to test, read in the code.** The map draws the bodies from scaled space, which this
fix does not touch. While it is open, the terrain around the active craft is hidden and frozen: no quad is
built, moved or dropped.

**→ Full chapter: [The map view](non-regression/stock/the-map-view.md)**

**Colliders below the highest subdivision level: not a regression, not corrected either; read in the code,
nothing in KSP makes such a collider.** This fix corrects the quads of the highest level only: a lower-level quad
with a collider would jump at every load as in stock. The collider offset that would allow one is 0 by default, no
code of KSP changes it, and Kopernicus cannot either.

**→ Full chapter: [Colliders below the highest subdivision level](non-regression/stock/colliders-below-the-highest-subdivision-level.md)**

### KSP Community Fixes

**Its own terrain patches: checked, in the source and in every campaign.** None of its patches places a
terrain quad or a terrain vertex, or names a scatter holder, and every measurement of this fix was taken
with KSP Community Fixes 1.41.1 installed.

**→ Full chapter: [KSP Community Fixes: its own terrain patches](non-regression/ksp-community-fixes/its-own-terrain-patches.md)**

### Kopernicus

**The terrain: checked, no problem.** Most planet packs go through
[Kopernicus](https://github.com/Kopernicus/Kopernicus), which changes the terrain of existing bodies, so
this fix has to still find the ground where it expects it. Played by
[Kopernicus: a landed craft reloaded in flight](non-regression/kopernicus/a-landed-craft-reloaded-in-flight.md):
the ground holds as without Kopernicus.

**→ Full chapter: [Kopernicus: the terrain](non-regression/kopernicus/the-terrain.md)**

**A landed craft reloaded in flight: checked, no problem.** Kopernicus places the floating origin from the
craft's orbit when a landed craft is reloaded in flight, which stock does not. Over six loads, on four
bodies, the ground under the capsule spreads over up to 49 mm without this fix and 0.034 mm with it,
and the capsule, which pops up by up to 749 mm as the flight loads without it, rises by 0.044 mm at most.

**→ Full chapter: [Kopernicus: a landed craft reloaded in flight](non-regression/kopernicus/a-landed-craft-reloaded-in-flight.md)**

### Real Solar System

The defect grows with the body: a float's step is 62.5 mm at the radius of Kerbin, 125 mm on the Moon,
500 mm on Earth.

**The ground workaround: checked, no problem — with this fix, it never fires.** Real Solar System moves a
landed craft back onto the ground when it is more than 10 cm off. Over six loads on the Moon and six on Earth, it
runs at every load: without this fix, it moves the craft at 8 loads of 12, by up to 0.852 m; with it, at none, the
ground under the craft coming back within 0.388 mm.

**→ Full chapter: [Real Solar System: the ground workaround](non-regression/real-solar-system/the-ground-workaround.md)**

**Coming back to a craft left parked, on the Moon: checked, no problem.** Over six round trips of a rover,
the ground under the parked capsule comes back within 0.043 mm with this fix, against 96.6 mm without it.

**→ Full chapter: [Real Solar System: coming back to a craft left parked, on the Moon](non-regression/real-solar-system/coming-back-to-a-craft-left-parked-on-the-moon.md)**

**Switching to a craft left parked, on the Moon: checked, no problem.** Switched to from 3 km away, a craft
left parked is loaded again and handed back to physics, where Real Solar System's ground workaround runs.
Over six switches, the ground under the capsule comes back within 0.024 mm with this fix, against 58.1 mm
without it; the workaround never moved it.

**→ Full chapter: [Real Solar System: switching to a craft left parked, on the Moon](non-regression/real-solar-system/switching-to-a-craft-left-parked-on-the-moon.md)**

### Deferred

**Drawing the ground: checked, no problem.** [Deferred](https://github.com/LGhassen/Deferred) replaces the
way KSP draws everything, the terrain included, and it is the mod that broke KSP Community Fixes' own
`PQSOnlyStartOnce`. It draws the ground wherever it is placed and patches nothing this mod patches. With
Deferred, over six loads on each of four bodies, the ground comes back within 0.017 mm with this mod and the
capsule within 0.039 mm; after six trips out of range and back, the parked craft within 0.008 mm. Without this
mod, the ground moves by up to 90 mm and the capsule pops up by up to 483 mm, as without Deferred.

**→ Full chapter: [Deferred: drawing the ground](non-regression/deferred/drawing-the-ground.md)**

### Kerbal Planetary Base Systems

**A base on the ground: checked on Kerbin, and read in the source.** One of the most popular part mods,
built for bases on the ground. Its plugin touches nothing of the ground, and its parts are held up by stock
modules. A base of 28 parts, loaded six times on a slope of Kerbin, comes back with the ground under it within
0.008 mm with this mod, itself within 0.459 mm; without this mod, the ground moves by 120 mm and the base pops up by
up to 237 mm.

**→ Full chapter: [Kerbal Planetary Base Systems: a base on the ground](non-regression/kerbal-planetary-base-systems/a-base-on-the-ground.md)**

### Parallax

[Parallax Continued](https://github.com/Gameslinx/Parallax-Continued) draws the terrain with shaders of its
own and sets rocks and trees on the ground this mod places. Its scatter is in [the scatter](../scatter/README.md#parallax).

**What it does with the ground: read in the source of Parallax Continued 1.1.2.** Parallax draws the ground this
mod places, and hangs its objects from the terrain quads, so they follow it.

**→ Full chapter: [Parallax: what it does with the ground](non-regression/parallax/what-it-does-with-the-ground.md)**

**Loading a craft on its ground: checked on Kerbin and Minmus.** A capsule loaded six times comes
back as it does without Parallax: the ground under it within 155 mm without this mod, and within 0.024 mm with it.

**→ Full chapter: [Parallax: loading a craft on its ground](non-regression/parallax/loading-a-craft-on-its-ground.md)**

**Coming back to a craft on its ground: checked in the tundra of Kerbin, clear of its objects with a
collider.** A capsule left parked while a rover drives away and back comes back as it does without Parallax: the
ground under it within 36.7 mm without this mod, and within 0.047 mm with it.

**→ Full chapter: [Parallax: coming back to a craft on its ground](non-regression/parallax/coming-back-to-a-craft-on-its-ground.md)**

## Limits and solutions

What this fix makes worse, or would break without a patch of its own, with the solution to each. Unless a
page says otherwise, each limit is measured in KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes
1.41.1 and this fix, plus the instrument and the mods it names.

### Stock

**The seam between subdivision levels: a stock crack this fix widens, visual only; BurstPQS closes it.** Where
the quads this fix corrects meet coarser ones, stock already leaves a crack, and this fix widens it: the
median of the mean gap of a load goes from 67 mm to 148 mm on Kerbin, and from 0.52 m to 0.85 m on Earth. [BurstPQS](https://github.com/Phantomical/BurstPQS) closes it on the bodies it builds. The scatter, too,
would be drawn further off the corrected ground, but for this mod's scatter fix, on by default:
see [the scatter](../scatter/README.md#limits-and-solutions).

**→ Full chapter: [The seam between subdivision levels](limits/stock/the-seam-between-subdivision-levels.md)**

### BurstPQS

[BurstPQS](https://github.com/Phantomical/BurstPQS) builds the terrain in place of stock and places it in
double on its own. It holds the ground still on the bodies it builds, but not the statics nor the scatter,
which this fix still corrects. **This fix supports it by itself**: its terrain fix steps back on the bodies
BurstPQS builds, and takes over on the Earth, which BurstPQS still leaves to stock with the latest Real Solar
System (20.2.0.0).

**→ Full chapter: [Limits and solutions: BurstPQS](limits/burst-pqs/README.md)**, with
[the bodies it leaves to stock](limits/burst-pqs/the-bodies-it-leaves-to-stock.md) and
[the campaigns played with it](limits/burst-pqs/the-campaigns.md)

## Work in progress

What is still to check: why it is a question, what is already known, and the test planned to answer it.
Once played, a point moves to [Non-regression tests](#non-regression-tests) if nothing is worse, or to
[Limits and solutions](#limits-and-solutions) if something is.

### Stock

**Asteroids and comets held by a claw: planned.** At the first load with this fix, the ground under an
asteroid or a comet resting on it moves once, with a mass on the other end of a joint. A landed comet
also keeps the floating origin from moving within 150 km of it.

**→ Full chapter: [Asteroids and comets held by a claw](work-in-progress/stock/asteroids-and-comets-held-by-a-claw.md)**

**Breaking Ground's deployed experiments: planned.** Each one is put back on the ground, then let go
for a few seconds, every time time warp stops. Seen jumping in a play save; read in the code, that
comes from stock, not from this fix.

**→ Full chapter: [Breaking Ground's deployed experiments](work-in-progress/stock/breaking-grounds-deployed-experiments.md)**

**The ocean: planned.** Read in the logs, this fix corrected terrain quads only, never the ocean; how the
ocean sphere is flagged has not been read, and a craft floating near a coast has not been watched.

**→ Full chapter: [The ocean](work-in-progress/stock/the-ocean.md)**

**Crafts spawned by a contract: planned — read in the code, not measured.** A craft to repair and a wreck
holding a kerbal to rescue are placed at the height the ground should have, not on the ground built, and
not in `PRELAUNCH`; some have been seen to jump when reached. Read in the code, that jump is stock's own.

**→ Full chapter: [Crafts spawned by a contract](work-in-progress/stock/crafts-spawned-by-a-contract.md)**

**A craft landed on a summit: planned — seen in game, read in the code.** On a summit or a ridge, the ground
built passes below the relief, and stock raises a landed craft to the relief at every load: a craft of several
parts then falls back onto the ground. Stock's own, the same with this fix.

**→ Full chapter: [A craft landed on a summit](work-in-progress/stock/a-craft-landed-on-a-summit.md)**

### KSP Community Fixes

**Its own ground fix: planned — announced, not released.** One of its maintainers plans a ground fix for
it, which this mod's terrain fix would have to step back from.

**→ Full chapter: [KSP Community Fixes: its own ground fix](work-in-progress/ksp-community-fixes/its-own-ground-fix.md)**

### Kopernicus

**A body from a planet pack: planned — nothing has been measured on one.** The campaign is prepared on
Outer Planets Mod.

**→ Full chapter: [Kopernicus: a body from a planet pack](work-in-progress/kopernicus/a-body-from-a-planet-pack.md)**

### Kerbal Konstructs

**The ground it flattens: planned — read in the source, not measured.** Kerbal Konstructs flattens the
ground with stock decals, which edit the height before this fix places it, so the flattening should be
kept.

**→ Full chapter: [Kerbal Konstructs: the ground it flattens](work-in-progress/kerbal-konstructs/the-ground-it-flattens.md)**

### Promised Worlds

**Its bodies: planned — read in the source, not played.** Promised Worlds shapes its bodies with terrain
mods of its own and puts its star systems far from the Sun; read in the code, neither should reach the
ground this fix places.

**→ Full chapter: [Promised Worlds: its bodies](work-in-progress/promised-worlds/its-bodies.md)**

### Parallax

**Loading a craft on the Mun: planned — the save has to be made again with Parallax.** The save of the
Mun was made without Parallax, and the spread it reads with Parallax comes from a Parallax collider at
that spot: with Parallax's colliders off, the capsule comes back as without Parallax.

**→ Full chapter: [Parallax: loading a craft on the Mun](work-in-progress/parallax/loading-a-craft-on-the-mun.md)**
