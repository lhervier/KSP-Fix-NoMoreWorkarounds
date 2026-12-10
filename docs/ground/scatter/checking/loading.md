# Checking the scatter: loading the same save

Part of [No More Workarounds](../../../../README.md#ground), [Scatter](../README.md#checked): the measurements that
check [its culprit](../the-culprit.md), around a craft handed back by a save, on stock and with this mod.

[KSP Diag - Scatter](https://github.com/lhervier/KSP-Diag-Scatter) lists the objects of scatter nearest to a craft,
and reads each at its *root point*, where the origin of its model is drawn: its distance to the centre of the body,
the distance to the ground right under it, and the difference, how far the root point stands above the ground
([its page](https://github.com/lhervier/KSP-Diag-Scatter/blob/main/docs/what-it-measures.md#the-root-point-of-an-object)).
Stock sinks scatter into the ground on purpose, so that last distance says little by itself: what matters is whether
it comes back the same at every load. The protocol, step by step:
[The protocol: the scatter, load after load](loading-protocol.md).

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so every run on this page is played in an install that has it: KSP 1.12.5 with Harmony, ModuleManager,
KSP Community Fixes 1.41.1, the instrument, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer),
which plays the protocol — and this mod as installed, or not.

## The saves

Two saves of a sandbox game, made by hand, each a single Mk1 command pod:

- `scatter-loading-kerbin`, landed on Kerbin, about 8 km north-west of the KSC (latitude 0.2696°, longitude
  −75.2783°), where the scatter is grass and trees;
- `scatter-loading-mun`, landed on the Mun (latitude −12.4124°, longitude 91.7314°), where it is rocks.

They are loaded as they are, on stock and with this mod: the page reads the scatter, which the game builds from the
terrain whatever the craft does. Each save is loaded twelve times, in a single session of KSP; after each load, the
object of scatter nearest to the pod is pinned and its line recorded. The same save puts the same object first at
every load: its name — its quad, its kind of scatter, its rank on that quad — is the same in every line. Terrain
scatter is on, at the density of the settings of the tests, 50%.

## On stock

### The object followed

| series | the nearest object, pinned at every load | from the craft (m) |
|---|---|---|
| Kerbin | `Kerbin Zn3010000130 / Grass00 #73` | 84.04 |
| the Mun | `Mun Zp211333000 / Rock00 #12` | 71.35 |

### Kerbin

| load | root point, from the centre of the body (mm) | ground under it, from the centre of the body (mm) | root point above the ground (mm) |
|---|---|---|---|
| 1 | 600,188,543.306 | 600,188,564.053 | -20.747 |
| 2 | 600,188,616.541 | 600,188,639.705 | -23.164 |
| 3 | 600,188,552.647 | 600,188,589.329 | -36.682 |
| 4 | 600,188,561.101 | 600,188,595.606 | -34.505 |
| 5 | 600,188,581.427 | 600,188,646.175 | -64.747 |
| 6 | 600,188,515.319 | 600,188,524.691 | -9.373 |
| 7 | 600,188,511.699 | 600,188,567.688 | -55.989 |
| 8 | 600,188,496.511 | 600,188,527.788 | -31.277 |
| 9 | 600,188,515.659 | 600,188,580.575 | -64.916 |
| 10 | 600,188,478.559 | 600,188,541.959 | -63.400 |
| 11 | 600,188,684.998 | 600,188,685.137 | -0.138 |
| 12 | 600,188,516.642 | 600,188,536.513 | -19.871 |
| **range** | **206.440** | **160.445** | **64.778** |

### The Mun

| load | root point, from the centre of the body (mm) | ground under it, from the centre of the body (mm) | root point above the ground (mm) |
|---|---|---|---|
| 1 | 202,143,078.698 | 202,142,285.762 | +792.936 |
| 2 | 202,143,092.748 | 202,142,294.063 | +798.684 |
| 3 | 202,143,068.747 | 202,142,275.749 | +792.997 |
| 4 | 202,143,087.970 | 202,142,289.248 | +798.722 |
| 5 | 202,143,084.185 | 202,142,279.614 | +804.571 |
| 6 | 202,143,083.676 | 202,142,290.726 | +792.949 |
| 7 | 202,143,079.944 | 202,142,281.088 | +798.857 |
| 8 | 202,143,089.515 | 202,142,290.680 | +798.835 |
| 9 | 202,143,067.375 | 202,142,274.398 | +792.977 |
| 10 | 202,143,060.885 | 202,142,282.965 | +777.920 |
| 11 | 202,143,080.613 | 202,142,287.588 | +793.024 |
| 12 | 202,143,082.957 | 202,142,289.931 | +793.026 |
| **range** | **31.862** | **19.665** | **26.652** |

**The ground comes back elsewhere, and the object does not come back with it.** From one load to the next, the root
point of the tuft of grass on Kerbin moves by 206.440 mm, and the ground under it by 160.445 mm: not the same amount,
so the tuft comes back 0.138 mm to 64.916 mm below the ground, 64.778 mm apart. On the Mun, the rock comes back
26.652 mm apart against its ground. The ground moving is the first culprit, which the terrain fix of this mod corrects
([Terrain](../../terrain/README.md)); the object moving against it is the holder of its scatter, drawn a little off
its quad by a draw of its own at every load ([The culprit](../the-culprit.md)).

## This mod as installed

### The object followed

| series | the nearest object, pinned at every load | from the craft (m) |
|---|---|---|
| Kerbin | `Kerbin Zn3010000130 / Grass00 #73` | 84.03 |
| the Mun | `Mun Zp211333000 / Rock00 #12` | 71.35 |

### Kerbin

| load | root point, from the centre of the body (mm) | ground under it, from the centre of the body (mm) | root point above the ground (mm) |
|---|---|---|---|
| 1 | 600,188,516.820 | 600,188,557.981 | -41.161 |
| 2 | 600,188,516.820 | 600,188,557.981 | -41.161 |
| 3 | 600,188,516.823 | 600,188,557.992 | -41.169 |
| 4 | 600,188,516.820 | 600,188,557.986 | -41.166 |
| 5 | 600,188,516.824 | 600,188,557.986 | -41.163 |
| 6 | 600,188,516.821 | 600,188,557.984 | -41.163 |
| 7 | 600,188,516.824 | 600,188,557.991 | -41.166 |
| 8 | 600,188,516.821 | 600,188,557.984 | -41.163 |
| 9 | 600,188,516.821 | 600,188,557.987 | -41.166 |
| 10 | 600,188,516.818 | 600,188,557.983 | -41.165 |
| 11 | 600,188,516.822 | 600,188,557.994 | -41.172 |
| 12 | 600,188,516.822 | 600,188,557.984 | -41.162 |
| **range** | **0.006** | **0.013** | **0.011** |

### The Mun

| load | root point, from the centre of the body (mm) | ground under it, from the centre of the body (mm) | root point above the ground (mm) |
|---|---|---|---|
| 1 | 202,143,077.826 | 202,142,282.777 | +795.049 |
| 2 | 202,143,077.827 | 202,142,282.777 | +795.051 |
| 3 | 202,143,077.831 | 202,142,282.780 | +795.051 |
| 4 | 202,143,077.829 | 202,142,282.775 | +795.054 |
| 5 | 202,143,077.830 | 202,142,282.778 | +795.052 |
| 6 | 202,143,077.828 | 202,142,282.777 | +795.051 |
| 7 | 202,143,077.829 | 202,142,282.782 | +795.047 |
| 8 | 202,143,077.831 | 202,142,282.779 | +795.052 |
| 9 | 202,143,077.830 | 202,142,282.778 | +795.052 |
| 10 | 202,143,077.827 | 202,142,282.775 | +795.052 |
| 11 | 202,143,077.829 | 202,142,282.775 | +795.055 |
| 12 | 202,143,077.829 | 202,142,282.779 | +795.050 |
| **range** | **0.004** | **0.008** | **0.008** |

**Everything comes back.** The root point, the ground under it and the gap between them come back within 0.013 mm on
Kerbin and 0.008 mm on the Mun, at every one of the twelve loads: the same object, on the same ground, at the same
place against it.

## What the measurements say

**Stock draws the scatter off its ground, differently at every load; this mod draws it at the same place, on the same
ground.** On stock, a tuft of grass comes back up to 65 mm higher or lower against the ground under it, and the ground
itself up to 160 mm elsewhere. With this mod, neither moves by more than a hundredth of a millimetre: reload the same
save as many times as you like, and the scatter comes back at the same place, on ground that is in the same place.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/scatter/automation/`](../../../../ksp-auto-tests/ground/scatter/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `scatter`, and the saves made by hand put into it | `_setup` | `python setup.py` |
| The install: on stock, or with this mod | `loading` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `loading` | `python run.py --install stock --log loads-stock.log.gz > loads-stock.txt` |

`run.py` loads each save twelve times; after each load, it waits until the first line of the list of the nearest
objects names the same object, at the same root point, twice a second apart, then pins it and records its line. It
prints a raw log, one section per load. From it and the `KSP.log` of the session, `extract.py` writes the tables of
this page, and `validate.py --install stock` (or `fix`) checks what this page says of them, one PASS or FAIL per
claim: a line after each load, the same object at every load; on stock, that the ground and the object against it
both come back more than 1 mm apart; with this mod, that the root point, the ground and the gap come back within
0.5 mm. Each script tells how to run it. A run takes about four minutes.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/scatter/checking/loading/`](../../../../ksp-auto-tests/ground/scatter/checking/loading/):

- the saves: [`scatter-loading-kerbin.sfs.zip`](../../../../ksp-auto-tests/ground/scatter/checking/loading/scatter-loading-kerbin.sfs.zip),
  [`scatter-loading-mun.sfs.zip`](../../../../ksp-auto-tests/ground/scatter/checking/loading/scatter-loading-mun.sfs.zip);
- on stock: [`loads-stock.txt`](../../../../ksp-auto-tests/ground/scatter/checking/loading/loads-stock.txt), [`loads-stock.log.gz`](../../../../ksp-auto-tests/ground/scatter/checking/loading/loads-stock.log.gz);
- this mod as installed: [`loads-fix.txt`](../../../../ksp-auto-tests/ground/scatter/checking/loading/loads-fix.txt), [`loads-fix.log.gz`](../../../../ksp-auto-tests/ground/scatter/checking/loading/loads-fix.log.gz).
