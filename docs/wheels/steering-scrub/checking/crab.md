# Checking the culprit: a rover moving sideways

Part of [No More Workarounds](../../../../README.md#wheels), [Steering Scrub](../README.md#checked):
[the wheels of a rover steer around different points](../the-wheels-steer-around-different-points.md), here a rover
whose rear wheels have their steering inverted, so that it moves sideways, on stock and with this mod as installed.

The rover and each of its wheels are read as on [the page of the turns](turning.md). The way it goes is that of its
velocity over the ground, from its nose, over the last 5 s.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with Harmony, ModuleManager, KSP Community
Fixes and KSP-Util-MCPServer, which plays the protocol. Two installs: *on stock*, without this mod; *with this mod*, as
installed. Each run was played once on each.

## The protocol

The rover of [the page of the turns](turning.md#the-protocol), and its save.

1. Load the save, and wait until the rover lies still. SAS off.
2. Invert the steering of the rear wheels, in the window of one of them (the game sets the other alike).
3. Hold the steering at 70 % to the left, and wait 2.5 s for the wheels to turn.
4. Release the brakes, hold the wheel throttle at 12 %, and read the rover for 8 s.

With the front and the rear steering to the same side, by the same angle, a rover goes that way without turning.

## The rover, sideways

| | on stock | with this mod |
|---|---|---|
| angle of the front wheels, left and right | 20.9° and 5.8° to the left | 26.1° and 26.1° to the left |
| angle of the rear wheels, left and right | 16.0° and 40.0° to the left | 26.1° and 26.1° to the left |
| way it goes, from its nose | 21.0° to the left | 27.1° to the left |
| how far it turned in 8 s | 47.6° to the right | 2.0° to the left |
| how far it went in 8 s | 4.18 m | 11.74 m |
| speed after 8 s | 0.62 m/s | 2.67 m/s |
| sideways force of the four tyres | 1.66 kN | 0.06 kN |

## What the measurements say

**On stock, the wheels are not parallel**: the game works out the angles of a turn, then inverts those of the rear
wheels. Each wheel pulls its own way: the rover drags its tyres, and turns as it goes.

**With this mod, the four wheels are parallel**, and the rover goes where they point, within 1°, almost without
turning, its tyres hardly dragged. The angle is 70 % of the maximum of the most limited wheel, which drops as the rover
speeds up: 28° at first, 26° over the last 5 s.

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
| The install: on stock, or with this mod | `crab` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `crab` | `python run.py --install stock --log crab-stock.log.gz > crab-stock.txt` |

`run.py` prints a raw log: a section per run, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables of this page, and `validate.py --install stock` (or `fix`) checks what this page
says of it, one PASS or FAIL per claim: on both installs, the save loaded, the run read for 8 s, every part kept,
nothing exploded, no wheel damaged; on stock, the wheels over 10° apart, the rover turned by over 20° and gone under
7 m; with this mod, the wheels within 0.5° of each other, the rover going where they point within 5°, turned by 5° at
most and gone over 7 m. The limits on how far it turned and went on stock were set from these runs. Each script tells how to run it.

The raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/wheels/steering-scrub/checking/crab/`](../../../../ksp-auto-tests/wheels/steering-scrub/checking/crab/): `crab-stock` and `crab-fix` (`.txt`,
`.log.gz`).
