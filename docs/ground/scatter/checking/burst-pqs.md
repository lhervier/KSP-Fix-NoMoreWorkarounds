# Checking the scatter: under BurstPQS

Part of [No More Workarounds](../../../../README.md#ground), [Scatter](../README.md#burstpqs): the measurements that
check its fix under BurstPQS, loading the same save and driving on while the world moves, with BurstPQS alone and
with this mod.

**Status: checked with this mod as installed, no problem — under BurstPQS, the grass and the rocks come back at the
same place against the ground at every load, and stay on it as the world moves.**
[BurstPQS](https://github.com/Phantomical/BurstPQS) builds the ground in double precision, but lets stock spawn the
scatter, and stock still places each scatter holder through the sphere, rounded at planet scale: with BurstPQS alone,
the ground holds, and the scatter moves against it. This mod hangs every holder on its quad, the quads BurstPQS
builds as a scene opens among them.

The protocols are those of [loading the same save](loading.md) and of
[driving on while the world moves](driving.md), read by [KSP Diag - Scatter](https://github.com/lhervier/KSP-Diag-Scatter)
at the root point of the object of scatter nearest to the craft. Every run is played in an install with KSP 1.12.5,
Harmony, ModuleManager, [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes) 1.41.1, BurstPQS
1.0.36 with what it requires (Kopernicus 1.0.257, ModularFlightIntegrator 1.3.0.0, KSPTextureLoader 1.0.47,
KSPBurst 1.7.4.15), the instrument, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which
plays the protocols — and this mod as installed, or not. *BurstPQS alone* means that install without this mod.

KSP Diag - Scatter reads the ground right under the root point of the object: when the object moves, the ground is
read at another place, and its slope moves the reading too. With BurstPQS alone, the column of the ground moves by a
millimetre or a few for that reason, while the ground itself holds.

**No flight here.** Above 500 m/s of speed over the ground, BurstPQS builds the terrain one level short of its finest
(by design, its `PrepareSubdivisionTargetsJob`), and the Mun grows its rocks only on that finest level: the pod of
[the flight page](flight.md), 554 m/s in its orbit 5 km over the Mun, has no scatter around it once the quads built
as the scene opened are gone, with or without this mod.

## Loading the same save

The saves of the loading page, under other names: `scatter-burst-pqs-loading-kerbin` and
`scatter-burst-pqs-loading-mun`, a single Mk1 command pod landed on Kerbin, where the scatter is grass, and on the
Mun, where it is rocks. Each is loaded twelve times, and after each load the object of scatter nearest to the pod is
pinned and its line recorded.

### BurstPQS alone

#### The object followed

| series | the nearest object, pinned at every load | from the craft (m) |
|---|---|---|
| Kerbin | `Kerbin Zn3010000130 / Grass00 #73` | 83.98 |
| the Mun | `Mun Zp211333000 / Rock00 #12` | 71.35 |

#### Kerbin

| load | root point, from the centre of the body (mm) | ground under it, from the centre of the body (mm) | root point above the ground (mm) |
|---|---|---|---|
| 1 | 600,188,583.266 | 600,188,559.443 | +23.823 |
| 2 | 600,188,475.404 | 600,188,558.712 | -83.309 |
| 3 | 600,188,532.909 | 600,188,558.602 | -25.693 |
| 4 | 600,188,534.304 | 600,188,558.776 | -24.472 |
| 5 | 600,188,610.928 | 600,188,559.127 | +51.801 |
| 6 | 600,188,470.007 | 600,188,558.728 | -88.721 |
| 7 | 600,188,609.712 | 600,188,559.051 | +50.661 |
| 8 | 600,188,533.565 | 600,188,558.823 | -25.258 |
| 9 | 600,188,485.455 | 600,188,558.424 | -72.970 |
| 10 | 600,188,598.556 | 600,188,559.103 | +39.453 |
| 11 | 600,188,563.997 | 600,188,558.822 | +5.174 |
| 12 | 600,188,578.828 | 600,188,559.034 | +19.793 |
| **range** | **140.920** | **1.019** | **140.522** |

#### The Mun

| load | root point, from the centre of the body (mm) | ground under it, from the centre of the body (mm) | root point above the ground (mm) |
|---|---|---|---|
| 1 | 202,143,072.925 | 202,142,282.777 | +790.148 |
| 2 | 202,143,075.195 | 202,142,282.791 | +792.403 |
| 3 | 202,143,072.399 | 202,142,282.766 | +789.632 |
| 4 | 202,143,067.925 | 202,142,282.732 | +785.193 |
| 5 | 202,143,079.979 | 202,142,282.823 | +797.156 |
| 6 | 202,143,073.280 | 202,142,282.769 | +790.511 |
| 7 | 202,143,076.479 | 202,142,282.793 | +793.686 |
| 8 | 202,143,072.614 | 202,142,282.763 | +789.851 |
| 9 | 202,143,075.368 | 202,142,282.787 | +792.581 |
| 10 | 202,143,071.128 | 202,142,282.764 | +788.364 |
| 11 | 202,143,073.656 | 202,142,282.783 | +790.872 |
| 12 | 202,143,083.068 | 202,142,282.842 | +800.227 |
| **range** | **15.143** | **0.109** | **15.034** |

**The ground holds, the object does not.** The tuft of grass on Kerbin comes back 140.522 mm apart against the ground
under it, the rock of the Mun 15.034 mm apart: BurstPQS leaves the holders where stock hangs them, each drawn off its
quad by a draw of its own at every load ([The culprit](../the-culprit.md)).

### This mod as installed

#### The object followed

| series | the nearest object, pinned at every load | from the craft (m) |
|---|---|---|
| Kerbin | `Kerbin Zn3010000130 / Grass00 #73` | 84.03 |
| the Mun | `Mun Zp211333000 / Rock00 #12` | 71.35 |

#### Kerbin

| load | root point, from the centre of the body (mm) | ground under it, from the centre of the body (mm) | root point above the ground (mm) |
|---|---|---|---|
| 1 | 600,188,517.698 | 600,188,558.835 | -41.138 |
| 2 | 600,188,517.694 | 600,188,558.847 | -41.152 |
| 3 | 600,188,517.697 | 600,188,558.847 | -41.150 |
| 4 | 600,188,517.698 | 600,188,558.844 | -41.146 |
| 5 | 600,188,517.702 | 600,188,558.846 | -41.144 |
| 6 | 600,188,517.691 | 600,188,558.844 | -41.153 |
| 7 | 600,188,517.698 | 600,188,558.838 | -41.140 |
| 8 | 600,188,517.698 | 600,188,558.842 | -41.144 |
| 9 | 600,188,517.705 | 600,188,558.839 | -41.134 |
| 10 | 600,188,517.698 | 600,188,558.837 | -41.139 |
| 11 | 600,188,517.701 | 600,188,558.853 | -41.152 |
| 12 | 600,188,517.704 | 600,188,558.851 | -41.147 |
| **range** | **0.014** | **0.017** | **0.019** |

#### The Mun

| load | root point, from the centre of the body (mm) | ground under it, from the centre of the body (mm) | root point above the ground (mm) |
|---|---|---|---|
| 1 | 202,143,077.946 | 202,142,282.801 | +795.144 |
| 2 | 202,143,077.946 | 202,142,282.802 | +795.143 |
| 3 | 202,143,077.947 | 202,142,282.804 | +795.143 |
| 4 | 202,143,077.947 | 202,142,282.801 | +795.146 |
| 5 | 202,143,077.947 | 202,142,282.802 | +795.145 |
| 6 | 202,143,077.947 | 202,142,282.804 | +795.143 |
| 7 | 202,143,077.948 | 202,142,282.805 | +795.143 |
| 8 | 202,143,077.946 | 202,142,282.801 | +795.145 |
| 9 | 202,143,077.947 | 202,142,282.802 | +795.145 |
| 10 | 202,143,077.946 | 202,142,282.799 | +795.147 |
| 11 | 202,143,077.947 | 202,142,282.802 | +795.145 |
| 12 | 202,143,077.946 | 202,142,282.800 | +795.145 |
| **range** | **0.003** | **0.006** | **0.004** |

**Everything comes back**, within 0.019 mm on Kerbin and 0.006 mm on the Mun: the same object, on the same ground,
at the same place against it.

## Driving on while the world moves

The save of the driving page, under another name: `scatter-burst-pqs-driving-kerbin`, a rover on the grass south of
the runway of the KSC, driving due south; the object of scatter nearest to it is pinned just before a move of the
origin of the world, and recorded just after it and as far on again with no move. Six loads, one move each.

### BurstPQS alone

#### The object followed, across a move of the world

| load | the nearest object, pinned | from the rover (m) | root point (mm) | ground under it (mm) | root point above the ground (mm) | with no move, largest change (mm) |
|---|---|---|---|---|---|---|
| 1 | `Kerbin Zn3010000113 / Grass00 #9` | 5210.72 | -22.451 | +0.055 | -22.506 | 0.000 |
| 2 | `Kerbin Zn3010000113 / Grass00 #9` | 5210.79 | +2.327 | +2.705 | -0.379 | 0.000 |
| 3 | `Kerbin Zn3010000113 / Grass00 #9` | 5210.51 | -12.114 | +5.018 | -17.133 | 0.000 |
| 4 | `Kerbin Zn3010000113 / Grass00 #9` | 5210.58 | -18.244 | -4.579 | -13.665 | 0.000 |
| 5 | `Kerbin Zn3010000113 / Grass00 #9` | 5209.73 | +18.847 | -2.392 | +21.239 | 0.000 |
| 6 | `Kerbin Zn3010000113 / Grass00 #9` | 5210.07 | -12.349 | -1.468 | -10.881 | 0.000 |

**At every move, the grass jumps against the ground**, by −22.506 to +21.239 mm, the ground under it read within
5.018 mm (its slope, as the object moves): BurstPQS no longer moves the ground at a move of the world, and the holder
of the scatter, still hung through the sphere, does.

### This mod as installed

#### The object followed, across a move of the world

| load | the nearest object, pinned | from the rover (m) | root point (mm) | ground under it (mm) | root point above the ground (mm) | with no move, largest change (mm) |
|---|---|---|---|---|---|---|
| 1 | `Kerbin Zn3010001021 / Grass00 #3` | 4333.19 | -0.007 | -0.008 | +0.001 | 0.000 |
| 2 | `Kerbin Zn3010001021 / Grass00 #3` | 4333.23 | -0.021 | -0.026 | +0.005 | 0.000 |
| 3 | `Kerbin Zn3010001021 / Grass00 #3` | 4333.11 | -0.011 | -0.011 | 0.000 | 0.000 |
| 4 | `Kerbin Zn3010001021 / Grass00 #3` | 4333.17 | +0.005 | -0.041 | +0.046 | 0.000 |
| 5 | `Kerbin Zn3010001021 / Grass00 #3` | 4333.12 | -0.011 | -0.047 | +0.036 | 0.000 |
| 6 | `Kerbin Zn3010001021 / Grass00 #3` | 4333.17 | +0.006 | +0.006 | 0.000 | 0.000 |

**Nothing jumps**: the root point, the ground under it and the gap between them within 0.047 mm at every move.

## What the measurements say

**BurstPQS holds the ground, not the scatter; with this mod, the scatter holds too.** With BurstPQS alone, a tuft of
grass comes back up to 141 mm apart against its ground from one load to the next, and jumps against it by up to
22 mm as the world moves. With this mod, neither by more than 0.05 mm.

## Played by a script

The protocols are played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/scatter/automation/`](../../../../ksp-auto-tests/ground/scatter/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `scatter-kopernicus`, and the saves put into it | `_setup` | `python setup.py` |
| The install: BurstPQS alone, or with this mod | `burst-pqs-loading` | `python setup.py --install burstpqs-stock` (or `burstpqs-fix`) |
| Loading the same save, on the same install | `burst-pqs-loading` | `python run.py --install burstpqs-stock --log loads-burstpqs-stock.log.gz > loads-burstpqs-stock.txt` |
| Driving on while the world moves, on the same install | `burst-pqs-driving` | `python run.py --install burstpqs-stock --log moves-burstpqs-stock.log.gz > moves-burstpqs-stock.txt` |

BurstPQS and what it requires are installed at their latest version on CKAN; the versions of a run are read from its
`KSP.log`. Each `run.py` plays its protocol as the loading and driving pages do. From its raw log and the `KSP.log`
of the session, `extract.py` writes the tables of this page, and `validate.py --install burstpqs-stock` (or
`burstpqs-fix`) checks what this page says of them, one PASS or FAIL per claim: BurstPQS loaded and building Kerbin
and the Mun; with this mod, the bodies left to BurstPQS and the scatter drawn from its quads; the protocol played as
it should, the same object followed; with BurstPQS alone, the object coming back more than 1 mm apart against the
ground, and jumping by more than 1 mm at one move at least; with this mod, the root point, the ground and the gap
within 0.5 mm over the loads and 0.1 mm across a move. Each script tells how to run it. A run takes about four
minutes for the loads, nine for the moves.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/scatter/checking/burst-pqs/`](../../../../ksp-auto-tests/ground/scatter/checking/burst-pqs/):

- the saves: [`scatter-burst-pqs-loading-kerbin.sfs.zip`](../../../../ksp-auto-tests/ground/scatter/checking/burst-pqs/scatter-burst-pqs-loading-kerbin.sfs.zip),
  [`scatter-burst-pqs-loading-mun.sfs.zip`](../../../../ksp-auto-tests/ground/scatter/checking/burst-pqs/scatter-burst-pqs-loading-mun.sfs.zip),
  [`scatter-burst-pqs-driving-kerbin.sfs.zip`](../../../../ksp-auto-tests/ground/scatter/checking/burst-pqs/scatter-burst-pqs-driving-kerbin.sfs.zip);
- BurstPQS alone: [`loads-burstpqs-stock.txt`](../../../../ksp-auto-tests/ground/scatter/checking/burst-pqs/loads-burstpqs-stock.txt), [`loads-burstpqs-stock.log.gz`](../../../../ksp-auto-tests/ground/scatter/checking/burst-pqs/loads-burstpqs-stock.log.gz),
  [`moves-burstpqs-stock.txt`](../../../../ksp-auto-tests/ground/scatter/checking/burst-pqs/moves-burstpqs-stock.txt), [`moves-burstpqs-stock.log.gz`](../../../../ksp-auto-tests/ground/scatter/checking/burst-pqs/moves-burstpqs-stock.log.gz);
- this mod as installed: [`loads-burstpqs-fix.txt`](../../../../ksp-auto-tests/ground/scatter/checking/burst-pqs/loads-burstpqs-fix.txt), [`loads-burstpqs-fix.log.gz`](../../../../ksp-auto-tests/ground/scatter/checking/burst-pqs/loads-burstpqs-fix.log.gz),
  [`moves-burstpqs-fix.txt`](../../../../ksp-auto-tests/ground/scatter/checking/burst-pqs/moves-burstpqs-fix.txt), [`moves-burstpqs-fix.log.gz`](../../../../ksp-auto-tests/ground/scatter/checking/burst-pqs/moves-burstpqs-fix.log.gz).
