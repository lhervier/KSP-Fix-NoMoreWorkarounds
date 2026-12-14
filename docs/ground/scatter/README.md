# Scatter

Part of [No More Workarounds](../../../README.md#ground), [Ground](../README.md): the rocks, and around the KSC the
grass and the trees, that stock grows on the terrain. Where the rounding strikes them in the stock code, how this fix
takes it away, how that is checked, what keeps working, what it makes worse, and what is still to check.

> **Fix the ground, and the rocks, the grass and the trees no longer go up and down with it.** On stock,
> they are never placed quite on the ground, but they move with it: the ground and the scatter are drawn
> through the same rounding. Fix the ground alone, and the scatter keeps moving, at every load and every
> 500 m a craft drives, against a ground that no longer does.

> [!WARNING]
> **This fix is not a harmless one, and it can break other mods.** It moves the holders of the scatter
> away from where stock hangs them, and a mod that looks for them there would miss them. None of the mods
> read so far does; if one misbehaves around rocks, grass or trees, `enabled = false` in the `Scatter` node turns this fix off
> ([Settings](../../common/settings.md)).

## Why it matters

Mostly, it would show. Stock scatter has no collider, so nothing rests on it; but with the ground fixed alone,
while a rover drives, every 500 m, the rocks and the grass around it would jump against the ground: a few
centimetres at most, hard to see, but a defect stock does not have. Give the scatter colliders, as some mods do,
and a part or a kerbal resting on a rock can be moved too, and thrown — a small matter next to the ground
itself.

## The culprit

The scatter is built from the vertices of its quad, but hangs from a *holder* that stays under the body, at
the same 600 km vector in a float. The quad is drawn where its position says, the holder where its matrix
says, and the two need not round the same way. The terrain fix makes it worse: the ground stops moving, the
holders do not, at every load and at every move of the world while you drive. Stock scatter has no
collider, so this is visual — unless a mod gives it one.

The rounding itself, shared with the ground and the statics, is told once in
[A float at planet scale](../how-ksp-builds-the-ground/README.md#a-float-at-planet-scale).

**→ Full chapter: [The culprit: the scatter](the-culprit.md)**

## The fix

Two Harmony patches hang each holder from its own quad, at no offset, and hang it back in its pool when the
quad goes: the stock scatter is then drawn with the very matrix of the ground it was built on. It is on by
default, with the terrain fix it completes. It moves stock objects other mods may look for: if one of them
misbehaves around rocks, grass or trees, one line of the settings file turns it off, `enabled = false` in the `Scatter` node
([Settings](../../common/settings.md)).

**→ Full chapter: [The fix: the scatter](the-fix.md)**

## Checked

Each situation is measured twice: on stock, and with this mod as installed, in an install with
[KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes): KSP 1.12.5 with Harmony,
ModuleManager, KSP Community Fixes 1.41.1, [KSP Diag - Scatter](https://github.com/lhervier/KSP-Diag-Scatter),
which reads the scatter against the ground, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer),
which plays the protocols, by scripts.

- **Loading the same save**, twelve times on Kerbin and on the Mun, the object of scatter nearest to the craft
  followed: on stock, the ground under it comes back up to 160 mm elsewhere, and the object up to 65 mm apart
  against it on Kerbin, 27 mm on the Mun; with this mod, both within 0.013 mm.

  **→ Full chapter: [Checking the scatter: loading the same save](checking/loading.md)**

- **Driving on while the world moves**, every 500 m a rover drives on Kerbin: on stock, the ground jumps by up to
  34 mm, and the scatter with it, within 0.04 mm of it; with this mod, nothing jumps, within 0.05 mm.

  **→ Full chapter: [Checking the scatter: driving on while the world moves](checking/driving.md)**

- **In flight**, a pod in orbit 5 km over the Mun, a rock followed for 4 s every two minutes: on stock, it moves
  against the ground under it by 6 to 12 mm; with this mod, by 0.12 mm at most.

  **→ Full chapter: [Checking the scatter: in flight](checking/flight.md)**

**This is also a proof that the culprit is the right one.** The scatter fix changes the transform a holder
hangs from, and nothing about the objects in it, and it removes the holders' offset and nothing else about
where the objects are drawn.

The saves, the scripts and the readings of every session are in
[the runs of the scatter](../../../ksp-auto-tests/ground/scatter/README.md).

### Parallax

Not the same install: [Parallax Continued](https://github.com/Gameslinx/Parallax-Continued) 1.1.2 with its stock
textures and what it requires (Kopernicus among them), and Deferred, on top of the one above, with
[KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel) and
[KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight) as instruments. Parallax adds a
scatter of its own, rocks and trees a craft can hit, and places each object on the mesh stock builds for its terrain
quad, in single precision: on stock, its objects come back at another height at every load. This is a bug of
Parallax, and this mod corrects it by building the quad at the same place.

- **A rock of Parallax**, a capsule resting on a rock of the Mun, loaded twelve times an hour of time warp apart, then
  again after a restart: on stock, the top of the rock comes back 54 mm apart, and once in 24 loads it threw the
  capsule off; with this mod, within 3.6 mm, and the capsule stays on it.

  **→ Full chapter: [Checking the scatter: a rock of Parallax](checking/parallax-rocks.md)**

### BurstPQS

Not the same install: [BurstPQS](https://github.com/Phantomical/BurstPQS) 1.0.36 and what it requires (Kopernicus
1.0.257 among them), on top of the one above. BurstPQS places the ground in double, but lets stock spawn the scatter, and
stock still places each scatter holder through the sphere, rounded at planet scale: with BurstPQS alone, the rocks,
grass and trees move against a ground that no longer does. This mod hangs every holder on its quad, including the
quads BurstPQS builds as a scene opens.

- **Loading and driving under BurstPQS**: with BurstPQS alone, a tuft of grass of Kerbin comes back 141 mm apart
  against its ground from one load to the next, a rock of the Mun 15 mm, and the grass jumps against the ground by up
  to 22.5 mm as the world moves; with this mod, within 0.05 mm.

  **→ Full chapter: [Checking the scatter: under BurstPQS](checking/burst-pqs.md)**

## Non-regression tests

What works without this fix still works with it, one mod at a time: played in game with this fix, and
compared with the game without it where the two have to be told apart. Unless a page says otherwise, each
test is played in KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1 and this fix, plus
the instrument and the mods it names. Two tests cover every fix at once:
[existing saves](../../common/existing-saves.md), told in [what the fixes share](../../common/README.md), and
[this mod's safeguard](../../common/planet-frame/safeguard.md), told with [Planet Frame](../../common/planet-frame/README.md).

### Stock

**The scatter holders: checked with this mod, no problem — every object of scatter comes back where it stood.**
The scatter fix takes each holder out of its pool's container while its quad is in use. A pod put down home, 40 km
away, home and away again finds the same twenty trees and tufts of grass, each within 0.116 mm of where it stood; on
stock, one tree of home is lost, to [the scatter density](../scatter-density/README.md).

**→ Full chapter: [The scatter holders](non-regression/stock/the-scatter-holders.md)**

**A cactus across a move of the world: checked with this mod, no problem — the scatter stays on its ground as the
world moves.** On stock, every 500 m a rover drives, the ground and the scatter jump together, by the same amount;
this mod stops the ground from jumping, and a holder left where stock hangs it would jump against it. Six moves past
a cactus of a desert of Kerbin: the gap between the cactus and the sand changes by 0.018 mm at most with this mod,
0.016 mm on stock, while the ground jumps by up to 56.6 mm.

**→ Full chapter: [A cactus across a move of the world](non-regression/stock/a-cactus-across-a-move.md)**

### Kopernicus

**Scatter with colliders: checked with this mod as installed, no problem.** Kopernicus can give the scatter colliders,
which stock places apart from the objects drawn: over six loads, ten objects, *up* from −94.4 to +82.3 mm without
this mod, from −0.015 to +0.029 mm with it.

**→ Full chapter: [Kopernicus: scatter with colliders](non-regression/kopernicus/scatter-with-colliders.md)**

## Limits and solutions

What this fix makes worse, or would break without a patch of its own, with the solution to each.

### Parallax

**A rock that comes and goes: a limit, two causes, one in Parallax.** With
[Parallax Continued](https://github.com/Gameslinx/Parallax-Continued) 1.1.2, some of its rocks grow at one load and
not at the next, a kerbal standing on one finding bare ground at some loads. Parallax decides from the direction of
the quad's vertices from the center of the body, which it takes in single precision from the scene, and stock builds
those vertices a few centimetres off at every load. This mod, or BurstPQS, takes away the second cause; the first one
takes a change to Parallax we proposed ([pull request #175](https://github.com/Gameslinx/Parallax-Continued/pull/175),
not accepted yet). Three saves: one for each cause, and one where this mod alone is not enough; two of them played by a script on both
installs, 48 loads each: `rock-flips-mun-bob` missing at 13 without this mod and at none with it, `rock-flips-nmw`
missing at 3 without this mod and still at 2 with it.

**→ Full chapter: [Parallax: a rock that comes and goes](limits/parallax/a-rock-that-comes-and-goes.md)**

## Work in progress

What is still to check: why it is a question, what is already known, and the test planned to answer it.
Once played, a point moves to [Non-regression tests](#non-regression-tests) if nothing is worse, or to
[Limits and solutions](#limits-and-solutions) if something is.

### Stock

**Scene changes and time warp, with Jeb on the scatter: planned.** Both are checked on the statics of the
KSC; they are still to play with a kerbal standing on a rock.

**→ Full chapter: [Scene changes and time warp, with Jeb on the scatter](work-in-progress/stock/scene-changes-and-time-warp.md)**

**The scatter fix without the terrain fix: planned.** The scatter fix, on by default, stays on with the
terrain fix turned off, but has only been measured with it.

**→ Full chapter: [The scatter fix without the terrain fix](work-in-progress/stock/the-scatter-fix-without-the-terrain-fix.md)**

### Other mods

**Mods that look for a scatter holder under its sphere: planned.** With the scatter fix on, as by default,
any mod that looks for a scatter holder where stock puts it would miss it. Stock, KSP Community Fixes,
Kopernicus, Parallax, TUFX and Kerbal Planetary Base Systems are read; the others are not.

**→ Full chapter: [Mods that look for a scatter holder under its sphere](work-in-progress/other-mods/mods-that-look-for-a-scatter-holder-under-its-sphere.md)**
