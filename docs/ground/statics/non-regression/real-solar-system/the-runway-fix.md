# Real Solar System: the runway fix

Part of [No More Workarounds](../../../../../README.md#ground), [Statics](../../README.md#non-regression-tests): one
non-regression test, on Real Solar System.

**Status: checked on Earth. Real Solar System's runway fix is a workaround this fix makes useless, and this mod turns
it off; the runway holds without it.** As released, the runway fix holds what it means to: no step between two pieces
of the runway, and no move of the floating origin while a craft rolls on it; the runway still comes back at another
height at each load, over 558.6 mm in six loads. With this mod, the runway fix is turned off (the
`RealSolarSystemCompat` node of [the settings](../../../../common/settings.md)): the colliders of the runway's pieces
stay on, with no step between them; the runway comes back within 0.175 mm at every load; and the origin moves every
500 m on the runway, moving the deck by 0.010 mm at most. The runway is a static, placed like the buildings of the KSC
([The culprit: the statics](../../the-culprit.md)), and this fix places it in double while a craft is near
([The fix: the statics](../../the-fix.md)).

## What Real Solar System does

Real Solar System ships a component of its own for the runway of the KSC, `RSSRunwayFix`
([its source, release 20.1.3.0](https://github.com/KSP-RO/RealSolarSystem/blob/v20.1.3.0/Source/RSSRunwayFix.cs)).
It does two things:

- **It turns off the colliders of the runway's sections.** Stock builds the runway in sections, each
  with a deck and a collider of its own, and gives the whole runway one more collider, `runway_collider`,
  in one piece (`RunwayCollisionHandler`). Once the sections are loaded, Real Solar System turns their
  colliders off, and leaves `runway_collider` alone to hold a craft.
- **It holds the floating origin while a craft rolls on the runway.** While the active craft is landed
  or in prelaunch, and a ray cast down from it hits `runway_collider`, it raises the distance at which
  KSP moves the floating origin back onto the craft to 2,700 m, and calls
  `FloatingOrigin.SetSafeToEngage(false)` every 25 physics frames: the origin does not move.

No setting turns either half off.

## What the runway does without either

The decks and colliders of the runway are separate objects hanging from the KSC, and each is placed through a float
`Transform` at planet scale, so each is rounded on its own: on Earth, by up to a float step of 500 mm at that distance
from the centre, anew at every load and at every move of the floating origin. A craft on the runway may then find a
step between the colliders of two of its pieces, which a wheel climbs, and the deck at another height after a move of
the origin. The runway fix works around both: with the colliders of the pieces off, only `runway_collider` is left, in
one piece; and with the origin held, it does not move under the craft. It does not bring the runway back to the same
height from one load to the next. This fix removes the cause: placed in double, the pieces line up and stay where they
are when the origin moves, and the runway comes back to the same place at every load.

## The test

KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1, [Real Solar
System](https://github.com/KSP-RO/RealSolarSystem) and what it requires (Kopernicus, Modular Flight Integrator,
KSPTextureLoader, the RSS textures at 2048) at the latest version CKAN offers (Real Solar System 20.2.0.0 and Kopernicus
1.0.257 in the runs below), and three instruments:

- [KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight) reads, under a craft, the first
  surface a ray pointed straight down meets, here the deck of the runway, and the height KSP computes for the ground
  at the same spot. Every figure below is one of its lines: *Difference*, the first minus the second, in millimetres;
- [KSP Diag - Colliders](https://github.com/lhervier/KSP-Diag-Colliders) lists the colliders of the statics near the
  craft, and whether each is on: `runway_collider`, the collider of the whole runway; `End09_Mesh`, that of its end;
  `Section4_Mesh`, that of its fourth section;
- [KSP Diag - Floating Origin](https://github.com/lhervier/KSP-Diag-FloatingOrigin) tells when the world moves.

In a sandbox game with no craft in it, the rover of the driving protocol,
[`Diag2-Rover`](../../../../../ksp-auto-tests/ground/statics/non-regression/real-solar-system/the-runway-fix/Diag2-Rover.craft), is launched onto the runway at Cape Canaveral and driven to 8 m before the edge
between `End09` and `Section4`, all its wheels on `End09`, and the game is saved there. Then:

1. that save is loaded six times. At each load, once the rover lies still, Diag Terrain Height records the deck under
   it and Diag Colliders lists the colliders of the runway; then the rover drives 18 m east across the edge, all its
   wheels on `Section4`, and Diag Terrain Height records again. The step between the two pieces is the second reading
   minus the first: the deck slopes by about 3 mm over those 18 m;
2. from the last load, the rover drives east along the runway, and is read on the same spot just before and just
   after each move of the floating origin, three times, as in [the driving protocol](../../checking/driving-protocol.md):
   line 1 at 499.5 m from the origin, line 2 back on the same spot, to within 3 cm, once the origin has moved. When the
   origin does not move, line 2 is read all the same, and the next line 1 lies 500 m further on.

That is played on Real Solar System as released, without this mod, then with it.

## Real Solar System as released

At each load, in millimetres:

| load | 8 m before the edge | 10 m past it | the step, past − before | colliders of the runway on |
|---|---|---|---|---|
| 1 | +3,856.240 | +3,853.113 | -3.127 | runway_collider |
| 2 | +3,991.469 | +3,988.319 | -3.150 | runway_collider |
| 3 | +4,212.407 | +4,209.260 | -3.147 | runway_collider |
| 4 | +3,743.585 | +3,740.463 | -3.121 | runway_collider |
| 5 | +4,116.632 | +4,113.504 | -3.128 | runway_collider |
| 6 | +3,653.833 | +3,650.724 | -3.109 | runway_collider |

Over the loads:

| what | lowest | highest | spread |
|---|---|---|---|
| 8 m before the edge | +3,653.833 | +4,212.407 | 558.574 |
| 10 m past it | +3,650.724 | +4,209.260 | 558.537 |
| the step | -3.150 | -3.109 | 0.040 |

Across each move of the world, in millimetres:

| move | the world moved | the deck | line 1 from the origin |
|---|---|---|---|
| 1 | no | **+0.008** | 499.5 m |
| 2 | no | **+0.011** | 999.5 m |
| 3 | no | **+0.022** | 1499.5 m |

| what | value |
|---|---|
| distance to the centre | 6,371.1 km |
| float step there | 500 mm |

The runway fix holds what it means to. `runway_collider` alone is on at every load: the colliders of `End09` and
`Section4` are off, and the edge between them reads the slope of the deck, 3.1 mm, with no step. And the world does not
move while the rover rolls on the runway: Diag FloatingOrigin reads no move over 1.5 km, the rover 1,499.5 m from the
origin at the last stop. But the runway comes back at another height at each load, over 558.6 mm, more than the step of
a float there: the workaround cannot reach that. The digits of the deck never stopped moving within half a thousandth
of a millimetre in 30 seconds.

## With this mod

At each load, in millimetres:

| load | 8 m before the edge | 10 m past it | the step, past − before | colliders of the runway on |
|---|---|---|---|---|
| 1 | +3,778.248 | +3,775.173 | -3.074 | End09_Mesh, Section4_Mesh, runway_collider |
| 2 | +3,778.253 | +3,775.132 | -3.121 | End09_Mesh, Section4_Mesh, runway_collider |
| 3 | +3,778.078 | +3,774.965 | -3.113 | End09_Mesh, Section4_Mesh, runway_collider |
| 4 | +3,778.152 | +3,775.018 | -3.134 | End09_Mesh, Section4_Mesh, runway_collider |
| 5 | +3,778.161 | +3,775.070 | -3.091 | End09_Mesh, Section4_Mesh, runway_collider |
| 6 | +3,778.147 | +3,775.047 | -3.100 | End09_Mesh, Section4_Mesh, runway_collider |

Over the loads:

| what | lowest | highest | spread |
|---|---|---|---|
| 8 m before the edge | +3,778.078 | +3,778.253 | 0.175 |
| 10 m past it | +3,774.965 | +3,775.173 | 0.208 |
| the step | -3.134 | -3.074 | 0.060 |

Across each move of the world, in millimetres:

| move | the world moved | the deck | line 1 from the origin |
|---|---|---|---|
| 1 | yes | **+0.008** | 499.5 m |
| 2 | yes | **-0.008** | 499.5 m |
| 3 | yes | **+0.010** | 499.6 m |

| what | value |
|---|---|
| distance to the centre | 6,371.1 km |
| float step there | 500 mm |

`KSP.log` says the runway fix is turned off, once, as KSP starts. The colliders of `End09` and `Section4` are on at
every load, beside `runway_collider`, as stock leaves them: the edge still reads the slope of the deck, 3.1 mm, with no
step, the pieces placed in double lining up. The runway comes back within 0.175 mm at every load. The world moves every
500 m, as anywhere else, and the deck under the rover moves by 0.010 mm at most across a move.

## What the results show

**The runway fix works around a runway that moves; this fix keeps it from moving.** As released, Real Solar System
hides the two ways a craft meets the moving runway while it rolls: a step between two pieces, by leaving one collider
in one piece, and a jump of the deck at a move of the origin, by keeping the origin from moving. It cannot keep the
runway from coming back elsewhere at each load. With this fix, the runway is placed in double while a craft is near:
its pieces line up with their own colliders on, it stays put when the origin moves, and it comes back to the same
place at every load. Neither half of the runway fix has anything left to do, so this mod turns it off, and the origin
moves at 500 m on the runway as it does everywhere else.

## Played by a script

The test is played by scripts, through [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): no AI,
nothing but Python 3 and the command line of [CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods, those of
other authors at the latest version it offers on the day of the run. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock install,
kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/statics/automation/`](../../../../../ksp-auto-tests/ground/statics/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `statics-rss`, with no craft in it, and the rover put into its `Ships/VAB` | `_setup` | `python setup.py --step 1` |
| The install: Real Solar System as released, without this mod or with it | `the-runway-fix` | `python setup.py --install rss-stock` (or `rss-fix`) |
| The test, on the same install | `the-runway-fix` | `python run.py --install rss-stock --log runway-rss-stock.log.gz > runway-rss-stock.txt` |

`run.py` launches the rover, saves the game before the edge and prints a raw log: one section per line, one line per
reading of the game. From it and the `KSP.log` of the session, `extract.py` writes the tables of this page, and
`validate.py --install rss-stock` (or `rss-fix`) checks what this page says of them, one PASS or FAIL per claim: every
line on the deck where the test puts it, the rover landed and whole, no step at the edge; as released, that only
`runway_collider` is on, that the world does not move on the runway, and that the runway comes back over more than a
tenth of a float step; with this mod, that the runway fix is turned off, that the runway comes back within half a
millimetre, that the world moves at every stop, the deck moving by no more than half a millimetre across each move. Each script
tells how to run it. Without this mod, the rover may still creep by a few millimetres a second two minutes after a load:
the test reads it all the same, and the raw log says so.

The game, the rover, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/statics/non-regression/real-solar-system/the-runway-fix/`](../../../../../ksp-auto-tests/ground/statics/non-regression/real-solar-system/the-runway-fix/):

- the game: [`statics-the-runway-fix-earth.sfs.zip`](../../../../../ksp-auto-tests/ground/statics/non-regression/real-solar-system/the-runway-fix/statics-the-runway-fix-earth.sfs.zip);
- the rover: [`Diag2-Rover.craft`](../../../../../ksp-auto-tests/ground/statics/non-regression/real-solar-system/the-runway-fix/Diag2-Rover.craft);
- Real Solar System as released: [`runway-rss-stock.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/real-solar-system/the-runway-fix/runway-rss-stock.txt),
  [`runway-rss-stock.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/real-solar-system/the-runway-fix/runway-rss-stock.log.gz);
- with this mod: [`runway-rss-fix.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/real-solar-system/the-runway-fix/runway-rss-fix.txt), [`runway-rss-fix.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/real-solar-system/the-runway-fix/runway-rss-fix.log.gz).
