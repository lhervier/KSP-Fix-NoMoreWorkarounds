# Checking the culprit: a rover steered like a car

Part of [No More Workarounds](../../../../README.md#wheels), [Steering Scrub](../README.md#checked):
[the wheels of a rover steer around different points](../the-wheels-steer-around-different-points.md), here a rover
whose front wheels steer and drive, and whose rear wheels only follow, as on a front-wheel-drive car, on stock and with
this mod as installed.

The rover and each of its wheels are read, and its radius worked out, as on [the page of the turns](turning.md). Rear
wheels that do not steer can only roll straight ahead: geometry puts the centre of the turn level with their axle, and
the radius it gives is that of the nearest such centre the front wheels can point at.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with Harmony, ModuleManager, KSP Community
Fixes and KSP-Util-MCPServer, which plays the protocol. Two installs: *on stock*, without this mod; *with this mod*, as
installed. Each run was played once on each.

## The protocol

The rover of [the page of the turns](turning.md#the-protocol), and its save. Three runs, SAS off:

1. Load the save, and wait until the rover lies still.
2. Turn the steering and the motor of the rear wheels off, in the window of one of them (the game sets the other alike).
3. Hold the steering to the left: at full lock, in another run at 40 %, in the last at full lock again. Wait 2.5 s for
   the wheels to turn.
4. Release the brakes, hold the wheel throttle at 12 %, in reverse in the last run, and read the rover for 8 s.

## The turns

| | on stock | with this mod |
|---|---|---|
| **At full lock** (geometry: 2.28 m): radius | 2.40 m | 2.26 m |
| angle of the front wheels, left and right (geometry: 40.0° and 18.0°) | 40.0° and 4.5° | 40.0° and 18.0° |
| sideways force of the four tyres | 0.96 kN | 0.35 kN |
| speed after 8 s | 0.45 m/s | 1.30 m/s |
| **At 40 %** (geometry: 4.57 m): radius | 8.75 m | 4.44 m |
| angle of the front wheels, left and right (geometry: 16.0° and 10.5°) | 8.2° and 4.6° | 16.0° and 10.5° |
| sideways force of the four tyres | 0.27 kN | 0.16 kN |
| speed after 8 s | 1.53 m/s | 1.52 m/s |
| **At full lock, in reverse** (geometry: 2.28 m): radius | 2.40 m | 2.31 m |
| angle of the front wheels, left and right (geometry: 40.0° and 18.0°) | 40.0° and 4.5° | 40.0° and 18.0° |
| sideways force of the four tyres | 0.81 kN | 0.57 kN |
| speed after 8 s | 0.40 m/s | 1.21 m/s |

## What the measurements say

**On stock, the front wheels steer as if the rear ones did too**: they take the angles they have on
[the same rover with four steered wheels](turning.md#the-turns). At 40 %, the rover turns almost twice as wide as its
front wheels could make it. At full lock, the right front wheel steers by 4.5° where its circle asks for 18°: it is
dragged, and the rover is held back.

**With this mod, the rover turns around a point level with its rear axle**, as a car does, within 3 % of geometry,
forwards and in reverse.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/wheels/steering-scrub/automation/`](../../../../ksp-auto-tests/wheels/steering-scrub/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `steering-scrub`, and the saves made without this mod put into it | `_setup` | `python setup.py --step 1` |
| The saves saved again with this mod | `_setup` | `python setup.py --step 2` and `--step 3` |
| The install: on stock, or with this mod | `car` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `car` | `python run.py --install stock --log car-stock.log.gz > car-stock.txt` |

`run.py` prints a raw log: a section per run, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables of this page, and `validate.py --install stock` (or `fix`) checks what this page
says of it, one PASS or FAIL per claim: on both installs, three saves loaded, each run read for 8 s, every part
kept, nothing exploded, no wheel damaged, the rear wheels never steered; on stock, on every run, a wheel over 5° from
geometry, and at 40 % the radius over 1.5 times the one geometry gives; with this mod, on every run, every wheel within
1° of geometry and the radius within 8 %. Each script tells how to run it.

The raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/wheels/steering-scrub/checking/car/`](../../../../ksp-auto-tests/wheels/steering-scrub/checking/car/): `car-stock` and `car-fix` (`.txt`,
`.log.gz`).
