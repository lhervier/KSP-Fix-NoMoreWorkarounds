# Checking the culprit: a rover softened onto its end-stops

Part of [No More Workarounds](../../../../README.md#wheels), [End-Stop Slide](../README.md#checked):
[a bottomed wheel hides its weight from the tyres](../a-bottomed-wheel-hides-its-weight-from-the-tyres.md), here a
rover at rest on flat ground whose springs are softened step by step until its wheels rest on their end-stops, on
stock and with this mod as installed.

<img src="../imgs/rover-softened.gif" width="640" alt="On stock: the rover's front springs softened by hand, the load their tyres read falls once the wheels reach their end-stops">

*KSP 1.12.5 and KSP Community Fixes, without this mod, with the window of [KSP Diag - Suspension](https://github.com/lhervier/KSP-Diag-Suspension)
open below the rover: the springs of the front wheels softened by hand in their window (Spring/Damper: Manual, Spring
Strength lowered from 1 to 0.05). Their load (Load kN) holds while the softer spring only sinks the wheel, drops once
the compression reaches 100 % (the wheel rests on its end-stop), and falls to nothing on the softest springs.*

If the tyres were told the wrong weight, a rover on its end-stops would grip less than it should: it would slide where
it should hold. The rover and each of its wheels are read at every other physics step through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): how deep each suspension is (1 on its
end-stop), the load each tyre reads, the rover's speed over the ground, its mass and the gravity. The share of the
weight is the loads of the four tyres summed, over the rover's mass times the gravity.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with Harmony, ModuleManager, KSP Community
Fixes 1.41.1 and KSP-Util-MCPServer, which plays the protocol. Two installs: *on stock*, without this mod; *with this
mod*, as installed.

## The protocol

A rover of 2.37 t, a Mk2 lander can on four TR-2L wheels, 19 parts, at rest on flat ground near the space centre,
brakes on, on the springs the game gives it (Spring/Damper: Auto). With this mod, which hides the game's sliders, its
springs are in automatic, set as the save loads for the rover's mass halfway between empty and full tanks, shared
equally among its wheels
([Automatic or manual](../../fixed-tuning/README.md#automatic-or-manual)).

1. Load the save, and wait until the rover lies still.
2. Soften the springs, each step held 6 s:
   - on stock, in the window of a front wheel and of a rear wheel (the game sets each wheel's symmetry pair):
     Spring/Damper set by hand, then Spring Strength 0.8, 0.6, 0.4, 0.3, 0.2, 0.1 and 0.05;
   - with this mod, in its Suspensions window (the button with a spring on the toolbar): Kerbin as the body, the
     weight shared equally, *Compression* 33 %, then a mass typed and *Auto*: 1.2 t, 0.8 t, 0.6 t, 0.55 t, 0.3 t and
     0.01 t, then 0.01 t with a *Compression* of 99 %. The lighter the mass typed, the softer the springs.
3. Read each step over its last 2 s.

The save made without this mod,
[`end-stop-slide-rover.sfs.zip`](../../../../ksp-auto-tests/wheels/end-stop-slide/checking/rover/end-stop-slide-rover.sfs.zip),
is the starting point: loaded once with this mod, the game saved again once the rover has come to rest, and what this
mod wrote into the save taken out,
[`end-stop-slide-rover-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/end-stop-slide/checking/rover/end-stop-slide-rover-save-again.sfs.zip)
is the save both installs load. Unzip it into the folder of a sandbox game and load it from that game.

## The rover, softened

On stock:

| Spring Strength | Deepest compression | Load of a wheel | Share of the weight the tyres read | Top speed |
|---|---|---|---|---|
| as the game sets it | 0.747 | 5.78 to 5.79 kN | 100 % | 0.19 mm/s |
| 0.8 | 0.940 | 5.78 to 5.79 kN | 100 % | 0.14 mm/s |
| 0.6 | 1.006, end-stop | 4.35 kN | 75 % | 2.8 mm/s |
| 0.4 | 1.013, end-stop | 2.60 kN | 45 % | 4.0 mm/s |
| 0.3 | 1.016, end-stop | 1.73 kN | 30 % | 4.9 mm/s |
| 0.2 | 1.019, end-stop | 0.73 kN | 12.5 % | 9.6 mm/s |
| 0.1 | 1.015, end-stop | 0.00 kN | 0 % | 18 mm/s |
| 0.05 | 1.022, end-stop | 0.00 kN | 0 % | 12 mm/s |

With this mod:

| Mass typed, *Compression* | Spring | Deepest compression | Load of a wheel | Share of the weight the tyres read | Top speed |
|---|---|---|---|---|---|
| none, as loaded | about 195 kN/m | 0.337 | 5.78 kN | 100 % | 0.10 mm/s |
| 1.2 t, 33 % | 102 kN/m | 0.552 | 5.78 kN | 100 % | 0.04 mm/s |
| 0.8 t, 33 % | 72.5 kN/m | 0.751 | 5.78 kN | 100 % | 0.04 mm/s |
| 0.6 t, 33 % | 60.6 kN/m | 0.898 | 5.78 kN | 100 % | 0.04 mm/s |
| 0.55 t, 33 % | 57.7 kN/m | 0.945 | 5.78 kN | 100 % | 0.05 mm/s |
| 0.3 t, 33 % | 42.8 kN/m | 1.000, end-stop | 5.71 to 5.85 kN | 99.9 % | 0.10 mm/s |
| 0.01 t, 33 % | 25.6 kN/m | 1.000, end-stop | 5.68 to 5.88 kN | 99.9 % | 0.12 mm/s |
| 0.01 t, 99 % | 8.5 kN/m | 1.000, end-stop | 5.72 to 5.84 kN | 99.9 % | 0.20 mm/s |

## What the measurements say

**Off its end-stop, a wheel reads the same load whatever its spring**, on stock and with this mod alike: a softer
spring only sinks the wheel deeper.

**On stock, once a wheel rests on its end-stop, its tyre reads only what its spring pushes.** The rest of the weight
is carried by the end-stop, which reports it nowhere: the softer the spring, the less the tyre reads, down to nothing
from Spring Strength 0.1 on. The rover, brakes on, starts to creep on flat ground, at up to 18 mm/s.

**With this mod, a wheel on its end-stop still tells its tyre the load it carries:** the tyres read the whole weight of
the rover at every step, and it stays still.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/wheels/end-stop-slide/automation/`](../../../../ksp-auto-tests/wheels/end-stop-slide/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `end-stop-slide`, and the saves made without this mod put into it | `_setup` | `python setup.py --step 1` |
| The rover's save saved again with this mod | `_setup` | `python setup.py --step 2` |
| The install: on stock, or with this mod | `softened` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `softened` | `python run.py --install stock --log softened-stock.log.gz > softened-stock.txt` |

`run.py` prints a raw log: a section per scene, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables of this page, and `validate.py --install stock` (or `fix`) checks what this
page says of them, one PASS or FAIL per claim: on both installs, the save loaded once, eight steps each sampled for 6 s,
a wheel on its end-stop by the softest springs, nothing exploded; on stock, the tyres under 20 % of the weight on the
softest springs; with this mod, the tyres reading 90 % of the weight at least at every step, and the rover under
5 mm/s. Each script tells how to run it.

Step 2 of `_setup` makes the save this page loads: it installs this mod, loads the save made without it, waits until
the rover lies still, saves the game and takes out of the save what this mod wrote, the `ModuleSuspensionTuning` of
each wheel among it. It checks what it made, one PASS or FAIL per claim: this mod running, the rover at rest and
loaded, the save holding it, nothing of this mod left in it, and every suspension still left to the game.

The raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/wheels/end-stop-slide/checking/softened/`](../../../../ksp-auto-tests/wheels/end-stop-slide/checking/softened/):
on stock, [`softened-stock.txt`](../../../../ksp-auto-tests/wheels/end-stop-slide/checking/softened/softened-stock.txt)
and [`softened-stock.log.gz`](../../../../ksp-auto-tests/wheels/end-stop-slide/checking/softened/softened-stock.log.gz);
with this mod, [`softened-fix.txt`](../../../../ksp-auto-tests/wheels/end-stop-slide/checking/softened/softened-fix.txt)
and [`softened-fix.log.gz`](../../../../ksp-auto-tests/wheels/end-stop-slide/checking/softened/softened-fix.log.gz).
Saving the rover again (step 2 of `_setup`): `save-again-rover` (`.txt`, `.log.gz`), in
[`checking/rover/`](../../../../ksp-auto-tests/wheels/end-stop-slide/checking/rover/).
