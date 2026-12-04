# Checking the ground: driving on while the world moves

Part of [No More Workarounds](../../../../README.md#ground), [Terrain](../README.md#checked): the measurements that
check [the culprit](../the-culprit.md) under a rover that keeps driving while the game moves its whole world. A rover
alone on the grass south of the runway of the KSC drives due south, and the ground under it is read on one spot just
before the floating origin moves, then on that same spot once it has moved: three moves in one drive, on Kerbin, and
on Earth in Real Solar System, on stock, then with this mod.

Every 500 m the craft you fly travels, KSP moves the floating origin back onto it, and with it the terrain sphere: the
translation of the frame the ground is converted through
([A frame that moves: the floating origin](../../how-ksp-builds-the-ground/README.md#a-frame-that-moves-the-floating-origin)).
Stock places the landed quads again at each of those moves (`CelestialBody.PreciseUpdateQuadPositions`), through
that new frame. Nothing is loaded, and the scene does not change.

Two instruments take the readings, at the same moments.
[KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight) reads the ground under the rover: the
collision surface a ray pointed straight down hits, against the height KSP computes for that same spot; *Difference*
is the first minus the second. [KSP Diag - Floating Origin](https://github.com/lhervier/KSP-Diag-FloatingOrigin) tells
when the world moves: *Origin distance*, how far the rover is from the origin of the world, and *Shifts*, how many
times the world moved since its previous line. Each instrument's page has its method.

This fix is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so every run on this page is played in an install that has it: KSP 1.12.5 with Harmony, ModuleManager,
KSP Community Fixes 1.41.1, both instruments, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer),
which plays the protocol — and this mod, or not; on Earth,
[Real Solar System](https://github.com/KSP-RO/RealSolarSystem) 20.1.3.0, what it requires, and its textures at 2048.

## The saves

[`Diag2-Rover`](../../../../ksp-auto-tests/ground/terrain/checking/driving/Diag2-Rover.craft), a crewed rover on four
wheels, with batteries and solar panels to recharge them, alone on the grass south of the runway of the KSC, facing
due south, no target set:

- `terrain-driving-kerbin`, a sandbox game of KSP 1.12.5, at latitude −0.0581°, longitude −74.7241°;
- `terrain-driving-earth`, the same rover on Earth, on the grass south of the runway of the KSC at Cape Canaveral, at
  latitude 28.6119°, longitude −80.6176°: it only loads in an install with Real Solar System.

**The rover is alone, and has to be.** While another landed craft is loaded nearby, the game does not move the world
at all, however far the rover drives; it only catches up when that craft is unloaded, 2500 m away
([Diag FloatingOrigin, a rover near a parked craft](https://github.com/lhervier/KSP-Diag-FloatingOrigin/blob/main/docs/the-measurements-parked-craft.md)).

To make your own, copy the craft into the `Ships/SPH` folder of a sandbox game, launch it from the Spaceplane Hangar
onto the runway, and drive due south until it is off the runway and on the grass. Stop, put the brakes on, and save
once. Real Solar System keeps the origin of the world from moving while a craft rolls on the runway of the KSC: the
whole drive is on the grass.

## The protocol

Load the save and **do not change scene again** — no save, no load, no trip back to the space centre. Turn on
*Infinite Electricity* in the cheats (`Alt+F12`, *Cheats*). Diag FloatingOrigin reads an *Origin distance* near zero:
the origin of the world is on the rover. Drive due south, away from the runway and the buildings; then, for each move
of the world, two records, in both instruments, without moving in between:

| line | when | what the line is worth |
|---|---|---|
| 1 | stopped 499 m from the origin, the digits of Diag TerrainHeight still | the ground just before the move |
| 2 | crept on until *Origin distance* drops back near zero, then back onto the spot of line 1 in reverse, within 5 cm, the digits still | **the same spot, after the move** |

Then drive on to the next move, 500 m farther, and do it again: three moves in all. Line 2 reads 1 in *Shifts*, line 1
reads 0 (the first line of the drive also counts the moves the game makes as the scene opens).

**Both lines are read on the same spot**, so the ground changes between them only by what the move did to it: a few
metres would change the reading on their own, the collision mesh being made of flat triangles that miss what the
ground does between two vertices
([KSP Diag - Terrain Height explains why a correct reading is not zero](https://github.com/lhervier/KSP-Diag-TerrainHeight/blob/main/docs/this-mods-demonstration.md#why-a-correct-reading-is-not-zero)),
by tens of millimetres on Earth.

**The measurement is the ground itself**: the height of the collision surface the ray hits, line 2 minus line 1.
*Difference* is shown next to it. On Kerbin the two read the same, the height KSP computes not changing by a
thousandth of a millimetre from one line to the other. On Earth it does: over the two centimetres or so between the
lines, it changes by up to 11 mm, and *Difference* with it, while the collision surface under the rover, standing
still, moves by tenths of a millimetre. There, the ground alone tells what the move did.

⚠️ **Stay on the grass.** The ray stops at the first surface it meets: on the runway or a building, it reads a
structure, not the ground.

⚠️ **Do not save while the drive is running.** The readings are only comparable if they are all taken in the one
flight the save opened.

If nothing were wrong, the ground would stay where it is when the world moves, and *Difference* would read the same
on both lines.

## On Kerbin

### On stock

Across each move of the world, on the same spot, in millimetres:

| shift | the ground | the height KSP computes | *Difference* |
|---|---|---|---|
| 1 | **-13.530** | +0.000 | -13.530 |
| 2 | **+3.908** | +0.000 | +3.908 |
| 3 | **+14.885** | +0.000 | +14.885 |

The rover is 600.1 km from the centre of Kerbin, where the step of a float is 62.5 mm; line 2 is read within 0.024 m
of the spot of line 1. Each move puts the ground somewhere else, by up to 14.885 mm, though nothing is loaded, the
scene does not change, the rover stands on the same spot and the height KSP computes there has not changed.

### This mod as installed

The same save, the same protocol; this mod is the only difference.

| shift | the ground | the height KSP computes | *Difference* |
|---|---|---|---|
| 1 | **+0.004** | +0.000 | +0.004 |
| 2 | **+0.005** | +0.000 | +0.005 |
| 3 | **-0.033** | +0.000 | -0.033 |

The ground stays where it is across every move, within 0.033 mm; line 2 within 0.030 m of the spot of line 1. Its
`KSP.log` has `[NMW/Terrain] Terrain fix installed`.

## On Earth, in Real Solar System

### On stock

| shift | the ground | the height KSP computes | *Difference* |
|---|---|---|---|
| 1 | **-69.603** | +0.414 | -70.017 |
| 2 | **-375.867** | -0.336 | -375.532 |
| 3 | **-30.073** | -11.343 | -18.730 |

The rover is 6,371.1 km from the centre of Earth, where the step of a float is 500 mm; line 2 within 0.023 m of the
spot of line 1. Each move puts the ground somewhere else, by up to 375.867 mm.

### This mod as installed

| shift | the ground | the height KSP computes | *Difference* |
|---|---|---|---|
| 1 | **+0.122** | -0.063 | +0.185 |
| 2 | **-0.101** | +3.273 | -3.374 |
| 3 | **-0.042** | +3.029 | -3.071 |

The ground stays where it is across every move, within 0.122 mm; line 2 within 0.025 m of the spot of line 1. The
height KSP computes changes by up to 3.273 mm over those few centimetres, and *Difference* with it: the ground did not
move.

## What the measurements say

- **On stock, a move of the world moves the ground under a rover in the middle of a drive.** Nothing is loaded and
  the scene does not change: the quads under the rover are placed again through a new rounding of the frame, and land
  somewhere else, by up to 14.9 mm on Kerbin and 375.9 mm on Earth.
- **With this mod, a move changes nothing**: the ground stays where it is, within 0.033 mm on Kerbin and 0.122 mm on
  Earth.
- **On Earth, the height KSP computes is no steady reference over a few centimetres**: it changes by millimetres where
  the collision surface under the same spot does not. There, read *Difference* only where those millimetres do not
  matter.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/terrain/automation/`](../../../../ksp-auto-tests/ground/terrain/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox games `terrain` and `terrain-rss`, and the saves put into them | `_setup` | `python setup.py` |
| The install: on stock or with this mod, on Earth with Real Solar System too | `driving` | `python setup.py --install stock` (or `fix`, `rss-stock`, `rss-fix`) |
| The protocol, on the same install | `driving` | `python run.py --install stock --log shifts-kerbin-stock.log.gz > shifts-kerbin-stock.txt` |

`run.py` drives the rover as the protocol says, and waits for the digits as a player would: until they move by less
than half a thousandth of a millimetre over two seconds, thirty seconds at most (on Earth, they never quite stop). It
prints a raw log: one section per line of the protocol, one line per reading of the game. From it and the `KSP.log` of
the session, `extract.py` writes the tables of this page, and `validate.py --install stock` (or `fix`, `rss-stock`,
`rss-fix`) checks what this page says of them, one PASS or FAIL per claim. Each script tells how to run it. A run takes
about seven minutes.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/terrain/checking/driving/`](../../../../ksp-auto-tests/ground/terrain/checking/driving/):

- the saves: [`terrain-driving-kerbin.sfs.zip`](../../../../ksp-auto-tests/ground/terrain/checking/driving/terrain-driving-kerbin.sfs.zip),
  [`terrain-driving-earth.sfs.zip`](../../../../ksp-auto-tests/ground/terrain/checking/driving/terrain-driving-earth.sfs.zip);
- on Kerbin, on stock: [`shifts-kerbin-stock.txt`](../../../../ksp-auto-tests/ground/terrain/checking/driving/shifts-kerbin-stock.txt),
  [`shifts-kerbin-stock.log.gz`](../../../../ksp-auto-tests/ground/terrain/checking/driving/shifts-kerbin-stock.log.gz);
- on Kerbin, this mod as installed: [`shifts-kerbin-fix.txt`](../../../../ksp-auto-tests/ground/terrain/checking/driving/shifts-kerbin-fix.txt),
  [`shifts-kerbin-fix.log.gz`](../../../../ksp-auto-tests/ground/terrain/checking/driving/shifts-kerbin-fix.log.gz);
- on Earth, on stock: [`shifts-earth-rss-stock.txt`](../../../../ksp-auto-tests/ground/terrain/checking/driving/shifts-earth-rss-stock.txt),
  [`shifts-earth-rss-stock.log.gz`](../../../../ksp-auto-tests/ground/terrain/checking/driving/shifts-earth-rss-stock.log.gz);
- on Earth, this mod as installed: [`shifts-earth-rss-fix.txt`](../../../../ksp-auto-tests/ground/terrain/checking/driving/shifts-earth-rss-fix.txt),
  [`shifts-earth-rss-fix.log.gz`](../../../../ksp-auto-tests/ground/terrain/checking/driving/shifts-earth-rss-fix.log.gz).
