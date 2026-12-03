# Checking parts lying alone: on the runway

Part of [No More Workarounds](../../../../README.md#stock-workarounds-squads-own-taken-out),
[Lone Part Mass](../README.md#checked): the measurements that check [its culprit](../the-culprit.md) on a static.
Six parts lie alone on the runway of the KSC, and the same save is loaded ten times on stock, then ten times with
this mod.

A part dropped on the runway lies on a static, not on the terrain, and stock makes it heavier there as anywhere
else. The runway comes back at another height at every load on stock, as the ground does
([the statics](../../../ground/statics/README.md)); this mod puts it back where it was. The readings, the install and
the script are those of [Loading the same save](loading.md).

## The save

[`lone-parts-runway.sfs.zip`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/runway/lone-parts-runway.sfs.zip),
saved without this mod: Bill Kerman on EVA on the runway of the KSC, next to the rover of
[`Diag2-Rover.craft`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/runway/Diag2-Rover.craft), and
around them six parts lying alone, each a craft of a single part, taken off the rover in EVA construction and dropped
there: two TR-2L rover wheels, standing on their tyre, two Z-400 batteries and two OX-STAT photovoltaic panels. Both
installs load it.

## The protocol

Unzip the save into the folder of a sandbox game, then, by hand, ten times:

1. load the save, and wait until every part lying alone lies still, 15 seconds at least;
2. set each part as target in turn and *Record*, and look whether each wheel stands on its tyre;
3. clear the table before the next load.

Once on stock, without this mod, and once with this mod as installed. On stock, a wheel standing on its tyre never
quite stops: it keeps creeping on the runway at a few millimetres a second. A part counts as still below 2 cm a
second.

## On stock

*Highest*, in millimetres:

| load | wheel 1 | wheel 2 | battery 1 | battery 2 | panel 1 | panel 2 |
|---|---|---|---|---|---|---|
| 1 | +14,233.8 | +14,398.7 | +0.0 | +0.0 | +0.0 | +0.0 |
| 2 | +273.9 | +262.0 | +0.0 | +0.7 | +109.0 | +109.0 |
| 3 | +14,408.9 | +14,226.5 | +0.0 | +0.0 | +103.7 | +103.6 |
| 4 | +14,032.0 | +13,989.4 | +125.0 | +38.3 | +185.4 | +185.4 |
| 5 | +13,592.0 | +13,380.1 | +36.6 | +23.2 | +151.2 | +151.1 |
| 6 | +362.6 | +211.0 | +6.0 | +6.4 | +120.4 | +120.5 |
| 7 | +415.2 | +295.3 | +33.1 | +21.4 | +147.6 | +147.6 |
| 8 | +14,932.7 | +14,400.3 | +0.0 | +0.0 | +0.0 | +0.0 |
| 9 | +15,564.3 | +15,561.5 | +0.0 | +0.0 | +0.0 | +0.0 |
| 10 | +14,404.3 | +14,448.4 | +0.0 | +0.0 | +0.0 | +0.0 |

*Moved*, in millimetres:

| load | wheel 1 | wheel 2 | battery 1 | battery 2 | panel 1 | panel 2 |
|---|---|---|---|---|---|---|
| 1 | -32.3 | -39.5 | -31.4 | -242.6 | -23.8 | -23.9 |
| 2 | +1.4 | +7.7 | -5.6 | -216.7 | +2.0 | +1.9 |
| 3 | -14.6 | -15.0 | -11.2 | -222.3 | -3.6 | -3.7 |
| 4 | +67.1 | +66.2 | +70.8 | -140.4 | +78.3 | +78.3 |
| 5 | +35.4 | +30.8 | +36.6 | -174.6 | +44.2 | +44.1 |
| 6 | +18.0 | +13.4 | +5.9 | -205.3 | +13.4 | +13.4 |
| 7 | +46.2 | +46.2 | +33.1 | -178.0 | +40.6 | +40.6 |
| 8 | -62.7 | -61.9 | -58.8 | -270.0 | -51.2 | -51.3 |
| 9 | -85.2 | -89.6 | -81.2 | -292.3 | -73.6 | -73.6 |
| 10 | -31.0 | -40.8 | -33.0 | -244.1 | -25.4 | -25.4 |

The wheels are thrown at every load: 13.4 to 15.6 m up at seven loads, 0.2 to 0.4 m at the other three, and come
down on their tyre. The runway comes back at another height at every load, and the parts end that much higher or
lower, up to 9 cm: in *Moved*, the wheels, battery 1 and the panels read about the same at each load. The batteries
pop out of the runway at four loads, by up to 125 mm.

## This mod as installed

*Highest*, in millimetres:

| load | wheel 1 | wheel 2 | battery 1 | battery 2 | panel 1 | panel 2 |
|---|---|---|---|---|---|---|
| 1 | +0.0 | +0.0 | +0.0 | +0.0 | +103.4 | +103.3 |
| 2 | +0.0 | +0.0 | +0.0 | +0.0 | +103.6 | +103.4 |
| 3 | +0.0 | +0.0 | +0.0 | +0.0 | +103.4 | +103.3 |
| 4 | +0.0 | +0.0 | +0.0 | +0.0 | +103.4 | +103.3 |
| 5 | +0.0 | +0.0 | +0.0 | +0.0 | +103.4 | +103.4 |
| 6 | +0.0 | +0.0 | +0.0 | +0.0 | +103.4 | +103.4 |
| 7 | +0.0 | +0.0 | +0.0 | +0.0 | +103.5 | +103.4 |
| 8 | +0.0 | +0.0 | +0.0 | +0.0 | +103.2 | +103.3 |
| 9 | +0.0 | +0.0 | +0.0 | +0.0 | +95.6 | +95.7 |
| 10 | +0.0 | +0.0 | +0.0 | +0.0 | +107.2 | +107.1 |

*Moved*, in millimetres:

| load | wheel 1 | wheel 2 | battery 1 | battery 2 | panel 1 | panel 2 |
|---|---|---|---|---|---|---|
| 1 | -41.9 | -40.9 | -5.1 | -218.7 | +0.0 | -0.1 |
| 2 | -41.7 | -40.7 | -2.5 | -84.4 | +0.2 | +0.1 |
| 3 | -41.9 | -41.0 | -7.5 | -87.6 | +0.1 | -0.0 |
| 4 | -41.9 | -40.9 | -7.5 | -176.4 | +0.1 | -0.0 |
| 5 | -42.0 | -41.0 | -4.2 | -88.4 | -0.0 | -0.1 |
| 6 | -41.8 | -40.9 | -3.4 | -14.4 | +0.1 | +0.1 |
| 7 | -41.8 | -41.0 | -5.2 | -82.9 | +0.0 | +0.0 |
| 8 | -41.9 | -41.0 | -7.6 | -213.8 | -0.0 | -0.0 |
| 9 | -41.9 | -40.9 | -3.5 | -218.6 | +0.1 | -0.0 |
| 10 | -41.8 | -41.2 | -2.7 | -145.9 | -0.1 | -0.1 |

No wheel is thrown, and no battery goes up. The wheels drop 41 to 42 mm at every load, onto their bracket, their tyre
off the runway: with this mod, the colliders a wheel's suspension carries stay where the suspension is at its highest
([Suspension Colliders](../../../wheels/suspension-colliders/README.md)), and the bracket no longer holds the wheel up
as it did in the save, made without this mod. The panels go 96 to 107 mm up at every load and fall back exactly where they
started. Its `KSP.log` has `[NMW/Terrain] Terrain fix installed` and `[NMW/LonePartMass] Lone part mass fix
installed`.

Battery 2 rests on an edge of its base in the save, and ends lower at every load, on stock as with this mod: 140 to
292 mm on stock, 14 to 219 mm with this mod.

## What the measurements say

- **On stock, the wheels lying alone are thrown at every load**, up to 15.6 m.
- **With this mod, they never go up**: from a save made without this mod, they drop onto their bracket at every
  load.
- **With this mod, the runway comes back where it was**: the panels end where they started.
- **The panels still go about 10 cm up at every load and fall back**, with this mod as on stock: a stock pass
  that puts a craft back on the ground lifts them, whatever the ground
  ([Ground Anchor: the absolute value of the lowest point](../../../construction/ground-anchor/work-in-progress/stock/the-absolute-value-of-the-lowest-point.md)).

## Played by a script

The protocol is played by scripts, as in [Loading the same save](loading.md#played-by-a-script), which tells what
they need and what they change. In
[`ksp-auto-tests/stock-workarounds/lone-parts/automation/`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `lone-parts` and its saves, this one among them | `_setup` | `python setup.py` (`--step 1` is enough here) |
| The install, on stock or with this mod | `runway` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `runway` | `python run.py --install stock --log loads-stock.log.gz > loads-stock.txt` |

`run.py` prints a raw log: one section per load, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables of this page, and `validate.py --install stock` (or `fix`) checks what this
page says of them, one PASS or FAIL per claim. Each script tells how to run it.

The raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/stock-workarounds/lone-parts/checking/runway/`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/runway/):

- on stock: [`loads-stock.txt`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/runway/loads-stock.txt),
  [`loads-stock.log.gz`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/runway/loads-stock.log.gz);
- this mod as installed: [`loads-fix.txt`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/runway/loads-fix.txt),
  [`loads-fix.log.gz`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/runway/loads-fix.log.gz).
