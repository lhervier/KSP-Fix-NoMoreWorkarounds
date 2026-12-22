# Checking the culprit: a rover and a crane turning

Part of [No More Workarounds](../../../../README.md#wheels), [Steering Scrub](../README.md#checked):
[the wheels of a rover steer around different points](../the-wheels-steer-around-different-points.md), here a rover and
a crane that set off with their steering held, on stock and with this mod as installed.

The vessel and each of its wheels are read at every other physics step through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): its velocity over the ground and its axes, the
angle of each wheel, its maximum angle at that speed, and the sideways force of its tyre. The radius is the way the
vessel went over how far it turned, in the last 5 s. The one geometry gives is that of the tightest turn all the wheels
can point at, from their places and the maximum angles read.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with Harmony, ModuleManager, KSP Community
Fixes and KSP-Util-MCPServer, which plays the protocol. Two installs: *on stock*, without this mod; *with this mod*, as
installed. Each run was played once on each.

## The protocol

Two saves, at the same place of the Mun, on a slope of about 1°, at rest, brakes on:

- a rover of 0.6 t on four S2 wheels, 1.9 m wide and 1 m between its axles, all of them steered, by 40° at most;
- a crane of 19 t on six TR-2L wheels, two rows of three 9.2 m apart, 3.2 m between the first axle and the last, all of
  them steered, by 25° at most, with three fuel tanks hanging under its arch.

Three runs, SAS off:

1. Load the save, and wait until the vessel lies still.
2. Hold the steering to the left: at full lock, then in another run at 40 %, for the rover; at full lock for the crane.
   Wait 2.5 s for the wheels to turn.
3. Release the brakes, hold the wheel throttle (12 % for the rover, 100 % for the crane), and read the vessel for 8 s.

The saves made without this mod,
[`steering-scrub-rover.sfs.zip`](../../../../ksp-auto-tests/wheels/steering-scrub/checking/turning/steering-scrub-rover.sfs.zip) and
[`steering-scrub-crane.sfs.zip`](../../../../ksp-auto-tests/wheels/steering-scrub/checking/turning/steering-scrub-crane.sfs.zip), are the starting point: each
loaded once with this mod, the game saved again once the vessel has come to rest, and what this mod wrote into the save
taken out,
[`steering-scrub-rover-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/steering-scrub/checking/turning/steering-scrub-rover-save-again.sfs.zip) and
[`steering-scrub-crane-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/steering-scrub/checking/turning/steering-scrub-crane-save-again.sfs.zip) are the
saves both installs load. Unzip one into the folder of a sandbox game and load it from that game.

## The turns

| | on stock | with this mod |
|---|---|---|
| **The rover, at full lock** (geometry: 1.59 m): radius | 1.50 m | 1.59 m |
| farthest wheel from the angle geometry wants | 13.6° | 0.0° |
| sideways force of the four tyres | 1.41 kN | 0.88 kN |
| speed after 8 s | 0.68 m/s | 1.71 m/s |
| **The rover, at 40 %** (geometry: 2.76 m): radius | 3.32 m | 2.72 m |
| farthest wheel from the angle geometry wants | 7.8° | 0.0° |
| sideways force of the four tyres | 0.63 kN | 0.72 kN |
| speed after 8 s | 2.34 m/s | 2.20 m/s |
| **The crane, at full lock** (geometry: 8.03 m): radius | 7.97 m | 8.34 m |
| farthest wheel from the angle geometry wants | 6.3° | 0.0° |
| sideways force of the six tyres | 14.60 kN | 3.23 kN |
| speed after 8 s | 0.91 m/s | 1.38 m/s |

The angles of the crane, at full lock to the left:

| wheel | on stock | with this mod |
|---|---|---|
| front left, front right | 25.0°, 10.6° to the left | 25.0°, 7.2° to the left |
| middle left, middle right | 6.3°, 1.2° to the right | 0.0°, 0.0° |
| rear left, rear right | 25.0°, 12.9° to the right | 25.0°, 7.2° to the right |

## What the measurements say

**On stock, at full lock, the wheels do not steer around one point.** The left ones stop at their maximum angle, the
right ones still aim at the centre the game placed too close, and the middle wheels of the crane steer. The tyres push
against each other: the crane and the rover are held back. The radius may still come out close to the one geometry
gives, as here for the crane: what the wrong angles cost is the force, not the radius. The crane on stock does not
always end at the same speed: played by hand from other saves, it was slower, 0.35 m/s after 8 s.

**With this mod, every wheel points where geometry wants it**, and both vessels follow the turn it gives, within 4 %. A
sideways force remains: a turning vessel needs one, the faster it turns. That is why the rover at 40 %, where
the stock angles are less wrong and its turn wider, shows about the same force on both installs.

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
| The install: on stock, or with this mod | `turning` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `turning` | `python run.py --install stock --log turning-stock.log.gz > turning-stock.txt` |

`run.py` prints a raw log: a section per run, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables of this page, and `validate.py --install stock` (or `fix`) checks what this page
says of it, one PASS or FAIL per claim: on both installs, three saves loaded, each run read for 8 s, every part
kept, nothing exploded, no wheel damaged; on stock, at full lock, a wheel over 5° from geometry, and the crane under
1.15 m/s at the end, its tyres over 8 kN; with this mod, on every run, every wheel within 1° of geometry and the radius
within 8 %, and the crane over 1.15 m/s at the end, its tyres under 8 kN. The limits on the crane were set from these
runs, between the two installs. Each script tells how to run it.

The raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/wheels/steering-scrub/checking/turning/`](../../../../ksp-auto-tests/wheels/steering-scrub/checking/turning/): `turning-stock` and `turning-fix` (`.txt`,
`.log.gz`).

Steps 2 and 3 of `_setup` make the saves the three pages load; their raw logs, `save-again-rover` and `save-again-crane`
(`.txt`, `.log.gz`), are in the same folder.
