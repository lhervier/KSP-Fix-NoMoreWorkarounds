# Checking the culprit: a rover on its end-stops

Part of [No More Workarounds](../../../../README.md#wheels), [End-Stop Slide](../README.md#checked):
[a bottomed wheel hides its weight from the tyres](../a-bottomed-wheel-hides-its-weight-from-the-tyres.md), here a
rover whose springs are set soft, driven on flat ground, then braked on a slope, on stock and with this mod as
installed.

The rover and each of its wheels are read at every other physics step through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): its velocity over the ground and its axes, how
deep each suspension is (1 on its end-stop), the load each tyre reads, its mass and the gravity. The share of the weight
is the loads of the four tyres summed, over the rover's mass times the gravity; the speed across the heading, the part
of its velocity over the ground across its nose.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with Harmony, ModuleManager, KSP Community
Fixes 1.41.1 and KSP-Util-MCPServer, which plays the protocol. Two installs: *on stock*, without this mod; *with this
mod*, as installed.

## The protocol

Two saves of the same rover of 2.37 t, a Mk2 lander can on four TR-2L wheels, 19 parts, on the springs the game gives
it (Spring/Damper: Auto). With this mod, which hides the game's sliders, its springs are set as the save loads, from the
rover's mass ([Suspensions never set](../../fixed-tuning/README.md#suspensions-never-set)).

- *Flat ground*: at rest near the space centre, brakes on. On the springs the game gives, it lies still.
- *The slope*: braked on a slope of about 20° west of the space centre. On the springs the game gives, it holds: no
  wheel rests on its end-stop.

On flat ground:

1. Load the save, and wait until the rover lies still.
2. Set its springs to the softest: on stock, Spring/Damper set by hand and Spring Strength 0.05, in the window of a
   front wheel and of a rear wheel (the game sets each wheel's symmetry pair); with this mod, in its Suspensions window
   (the button with a spring on the toolbar), Kerbin as the body, 0.01 t typed, the weight shared equally,
   *Compression* 99 %, then *Auto*. All four wheels sink onto their end-stops.
3. Wait 6 s, then drive the rover 800 m at 24 m/s, heading 201°, and read it all along.

On the slope:

1. Load the save.
2. Soften its springs: on stock, Spring Strength 0.3 the same way; with this mod, 0.01 t typed, the weight shared by
   the vessel's centre of mass, *Compression* 33 %, then *Auto*. The wheels sink onto their end-stops, brakes on.
3. Watch the rover for 30 s from there.

The saves made without this mod,
[`end-stop-slide-rover.sfs.zip`](../../../../ksp-auto-tests/wheels/end-stop-slide/checking/rover/end-stop-slide-rover.sfs.zip)
and [`end-stop-slide-rover-slope.sfs.zip`](../../../../ksp-auto-tests/wheels/end-stop-slide/checking/rover/end-stop-slide-rover-slope.sfs.zip),
are the starting point: each loaded once with this mod, the game saved again once the rover has come to rest, and what
this mod wrote into the save taken out,
[`end-stop-slide-rover-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/end-stop-slide/checking/rover/end-stop-slide-rover-save-again.sfs.zip)
and [`end-stop-slide-rover-slope-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/end-stop-slide/checking/rover/end-stop-slide-rover-slope-save-again.sfs.zip)
are the saves both installs load. Unzip one into the folder of a sandbox game and load it from that game.

## The rover, on its end-stops

| | on stock | with this mod |
|---|---|---|
| **Flat ground, above 20 m/s**: all four wheels on their end-stops | 94 % of the time | 96 % of the time |
| share of the weight the tyres read (5th percentile, median, 95th) | −0.4 %, 0 %, 0.5 % | 98.2 %, 99.6 %, 100.3 % |
| speed across the heading, 95th percentile | 0.19 m/s | 49 mm/s |
| angle between the speed and the heading, 95th percentile | 0.46° | 0.12° |
| **The slope**: all four wheels on their end-stops | 94 % of the time | 98 % of the time |
| share of the weight the tyres read (median) | 27 % | 96 % |
| top speed over the ground, from 2 s on | 1.19 m/s | 0.81 mm/s |
| how far it turned in 30 s | −0.72° | 0.00° |
| top speed over the last 10 s | 1.19 m/s | 0.42 mm/s |
| parts at the end | 19 of 19 | 19 of 19 |

On the slope, the rover sinks onto its end-stops within the first second after its springs are softened, at up to
0.34 m/s with this mod: the top speed is read from 2 s on.

## What the measurements say

**On stock, the tyres of a rover on its end-stops read a fraction of its weight**: on flat ground, on the softest
springs, none of it. Each tyre reads only what its spring pushes, and the end-stop that carries the rest reports it
nowhere. On flat ground, the rover slides across its heading as it drives, as on ice; on the slope, it slides down,
brakes on, at 1.2 m/s. On the springs the game gives, the same rover holds on the same slope: it slides once its wheels
rest on their end-stops.

**With this mod, a wheel on its end-stop tells its tyre the load it carries.** The tyres read the rover's whole weight
(less on the slope, where part of it bears along the ground): it holds its line on flat ground, four times closer to
its heading, and holds on the slope, its wheels on their end-stops.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/wheels/end-stop-slide/automation/`](../../../../ksp-auto-tests/wheels/end-stop-slide/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `end-stop-slide`, and the saves made without this mod put into it | `_setup` | `python setup.py --step 1` |
| The saves saved again with this mod | `_setup` | `python setup.py --step 2` and `--step 3` |
| The install: on stock, or with this mod | `rover` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `rover` | `python run.py --install stock --log rover-stock.log.gz > rover-stock.txt` |

`run.py` prints a raw log: a section per scene, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the table of this page, and `validate.py --install stock` (or `fix`) checks what this page
says of it, one PASS or FAIL per claim: on both installs, two saves loaded, the drive above 20 m/s for 10 s at least,
every wheel on its end-stop half the time at least on flat ground, every part kept, nothing exploded; on stock, the
tyres under 20 % of the weight and over 0.1 m/s across the heading on flat ground, and the rover over 0.3 m/s on the
slope; with this mod, the tyres reading 90 % of the weight at least and under 0.08 m/s across the heading on flat
ground, and on the slope every wheel on its end-stop half the time at least, the tyres reading 90 % of the weight at
least, the rover under 0.02 m/s from 2 s on and under 1 mm/s over the last 10 s. Each script tells how to run it.

Steps 2 and 3 of `_setup` make the saves this page loads: they install this mod, load the save made without it, wait
until the rover lies still, save the game and take out of the save what this mod wrote, the `ModuleSuspensionTuning` of
each wheel among it. They check what they made, one PASS or FAIL per claim: this mod running, the rover at rest and
loaded, the save holding it, nothing of this mod left in it, and every suspension still left to the game.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/wheels/end-stop-slide/checking/rover/`](../../../../ksp-auto-tests/wheels/end-stop-slide/checking/rover/):

- saving them again (steps 2 and 3 of `_setup`): `save-again-rover` and `save-again-rover-slope` (`.txt`, `.log.gz`);
- on stock: [`rover-stock.txt`](../../../../ksp-auto-tests/wheels/end-stop-slide/checking/rover/rover-stock.txt),
  [`rover-stock.log.gz`](../../../../ksp-auto-tests/wheels/end-stop-slide/checking/rover/rover-stock.log.gz);
- with this mod: [`rover-fix.txt`](../../../../ksp-auto-tests/wheels/end-stop-slide/checking/rover/rover-fix.txt),
  [`rover-fix.log.gz`](../../../../ksp-auto-tests/wheels/end-stop-slide/checking/rover/rover-fix.log.gz).
