# Kopernicus: a landed craft reloaded in flight

Part of [No More Workarounds](../../../../../README.md#ground), [Terrain](../../README.md#non-regression-tests): one
non-regression test, on Kopernicus.

**Status: checked, no problem — a landed craft reloaded in flight comes back where it was.** Under Kopernicus, over
six loads on each of four bodies, the ground under the capsule comes back within 0.034 mm with this mod, and the
capsule within 0.098 mm, never rising by more than 0.044 mm as the flight loads; without it, the ground still moves by
up to 49 mm, and the capsule pops up by up to 749 mm.

## What Kopernicus changes

Kopernicus patches `FlightDriver.Start`: when a save is resumed into flight, it places the floating origin
from the focused craft's orbit, in double, instead of the craft's position in float
(`PreciseFloatingOrigin.cs`), a landed craft included.

For a landed craft, the orbit it reads may not be written yet at that moment: `ProtoVessel.Load` creates
its `OrbitDriver` without setting its position, and the first one written comes from `OrbitDriver.Start`,
after the floating origin is placed. This mod's terrain fix places the quads in double, but from where the
game builds them. If it did not hold across that first placement, a landed craft would be seen moving or
popping up as the flight loads, or the ground under it would come back somewhere else.

## The test

The protocol of [Checking the ground: loading the same save](../../checking/loading.md#the-protocol), with its
instruments and its saves, under [Kopernicus](https://github.com/Kopernicus/Kopernicus): KSP 1.12.5 with Harmony,
ModuleManager, KSP Community Fixes 1.41.1,
[KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel),
[KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight) and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol; Kopernicus and what it
requires, at the latest version CKAN offered on the day of the runs, as `KSP.log` gives it: Kopernicus release 252 (252
is the first that places the origin from the orbit of a landed craft too), Modular Flight Integrator 1.2.10.0 and
KSPTextureLoader 1.0.36 — and this mod, or not.

The saves are those of the loading page, a capsule on a small flat fuel tank landed on bare ground, on Kerbin, the
Mun, Minmus and Gilly, each loaded six times. Besides *On rails*, *Settled* and *Moved*, Diag Landed Vessel reads
*Highest*: how far above *On rails* the craft went before it came to rest, which catches a craft that pops up and
falls back as the flight loads.

## Without this mod

*Moved*, in millimetres:

| load | Kerbin | Mun | Minmus | Gilly |
|---|---|---|---|---|
| 1 | +55.073 | +18.113 | +0.149 | +0.246 |
| 2 | +30.472 | -8.071 | -3.323 | -0.791 |
| 3 | +12.415 | +24.038 | +0.120 | +0.511 |
| 4 | +25.487 | +30.763 | +18.248 | -0.636 |
| 5 | +61.617 | +37.179 | +4.016 | +1.254 |
| 6 | +30.814 | +8.045 | -3.513 | -0.324 |

*On rails* and *Settled*, over the six loads, against the step of a float at that distance from the centre of the
body:

| series | loads | distance to the centre | float step there | spread of *On rails* | spread of *Settled* | in steps |
|---|---|---|---|---|---|---|
| Kerbin | 6 | 600.1 km | 62.5 mm | 0.000 mm | 49.202 mm | 0.79 |
| Mun | 6 | 202.1 km | 15.6 mm | 0.000 mm | 45.250 mm | 2.90 |
| Minmus | 6 | 60.0 km | 3.91 mm | 0.000 mm | 21.761 mm | 5.57 |
| Gilly | 6 | 17.6 km | 1.95 mm | 0.000 mm | 2.046 mm | 1.05 |

*Difference*, in millimetres:

| load | Kerbin | Mun | Minmus | Gilly |
|---|---|---|---|---|
| 1 | +52.759 | -22.504 | -8.730 | +7.448 |
| 2 | +28.243 | -49.090 | -12.196 | +6.429 |
| 3 | +10.190 | -16.801 | -8.758 | +7.711 |
| 4 | +23.176 | -11.050 | -6.477 | +6.561 |
| 5 | +59.224 | -4.032 | -4.900 | +8.446 |
| 6 | +28.356 | -33.016 | -12.387 | +6.861 |
| **lowest to highest** | **49.035** | **45.059** | **7.487** | **2.017** |
| *the same, for the height KSP computes* | *0.000* | *1.228* | *0.000* | *0.002* |

*Highest*, in millimetres:

| load | Kerbin | Mun | Minmus | Gilly |
|---|---|---|---|---|
| 1 | +446.119 | +225.132 | +0.226 | +2.210 |
| 2 | +179.720 | +0.000 | +0.000 | +0.000 |
| 3 | +45.114 | +356.978 | +0.187 | +5.465 |
| 4 | +137.057 | +516.070 | +18.248 | +0.000 |
| 5 | +530.185 | +749.051 | +40.127 | +14.052 |
| 6 | +182.704 | +60.649 | +0.000 | +0.000 |
| **most** | **530.185** | **749.051** | **40.127** | **14.052** |

As without Kopernicus, the ground comes back at another height at every load, by 0.8 to 2.9 steps of a float,
and the capsule with it. Where it comes back inside the capsule, the capsule pops up as the flight loads: by half a
metre on Kerbin, three quarters of a metre on the Mun. On Minmus it came down 18 mm higher at load 4, and a little to
one side: its *Settled* spreads wider than the ground.

## With this mod

The same saves, the same protocol; this mod is the only difference. KSP moved the craft itself at no load, and its
`KSP.log` has `[NMW/Terrain] Terrain fix installed`, then each of the four bodies `terrain placed in double
precision`; the safeguard, which leaves the terrain of a body as stock builds it when a correction is too large to be
a rounding error, never fired.

*Moved*, in millimetres:

| load | Kerbin | Mun | Minmus | Gilly |
|---|---|---|---|---|
| 1 | +0.018 | -0.007 | +0.025 | -0.051 |
| 2 | +0.018 | -0.010 | -0.024 | +0.013 |
| 3 | +0.022 | -0.030 | -0.014 | -0.025 |
| 4 | +0.024 | -0.038 | -0.073 | -0.006 |
| 5 | +0.020 | -0.023 | -0.045 | -0.017 |
| 6 | +0.016 | -0.044 | +0.003 | +0.008 |

*On rails* and *Settled*:

| series | loads | distance to the centre | float step there | spread of *On rails* | spread of *Settled* | in steps |
|---|---|---|---|---|---|---|
| Kerbin | 6 | 600.1 km | 62.5 mm | 0.000 mm | 0.008 mm | 0.00 |
| Mun | 6 | 202.1 km | 15.6 mm | 0.000 mm | 0.037 mm | 0.00 |
| Minmus | 6 | 60.0 km | 3.91 mm | 0.000 mm | 0.098 mm | 0.03 |
| Gilly | 6 | 17.6 km | 1.95 mm | 0.000 mm | 0.064 mm | 0.03 |

*Difference*, in millimetres:

| load | Kerbin | Mun | Minmus | Gilly |
|---|---|---|---|---|
| 1 | -2.185 | -40.964 | -8.910 | +7.182 |
| 2 | -2.184 | -40.969 | -8.929 | +7.187 |
| 3 | -2.184 | -40.960 | -8.938 | +7.179 |
| 4 | -2.184 | -40.973 | -8.944 | +7.180 |
| 5 | -2.184 | -40.970 | -8.926 | +7.183 |
| 6 | -2.183 | -40.968 | -8.928 | +7.180 |
| **lowest to highest** | **0.002** | **0.012** | **0.034** | **0.008** |
| *the same, for the height KSP computes* | *0.000* | *0.001* | *0.000* | *0.001* |

*Highest*, in millimetres:

| load | Kerbin | Mun | Minmus | Gilly |
|---|---|---|---|---|
| 1 | +0.019 | +0.000 | +0.030 | +0.044 |
| 2 | +0.022 | +0.000 | +0.000 | +0.034 |
| 3 | +0.022 | +0.000 | +0.000 | +0.001 |
| 4 | +0.027 | +0.000 | +0.000 | +0.000 |
| 5 | +0.023 | +0.000 | +0.000 | +0.000 |
| 6 | +0.019 | +0.000 | +0.009 | +0.021 |
| **most** | **0.027** | **0.000** | **0.030** | **0.044** |

The ground comes back within 0.034 mm, the capsule comes to rest within 0.098 mm, and it never rises by more than
0.044 mm as the flight loads: the same as without Kopernicus
([Checking the ground: loading the same save](../../checking/loading.md#what-the-measurements-say)). What is left of
*Difference* is the same geometry, the same on every world: −2.2 mm on Kerbin, −41.0 on the Mun, −8.9 on Minmus,
+7.2 on Gilly. Kopernicus placing the origin from the orbit of the craft changes nothing in the ground this mod places.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods, those of other authors at the latest version it
offers on the day of the run, which `extract.py` reads in `KSP.log`. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock install,
kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/terrain/automation/`](../../../../../ksp-auto-tests/ground/terrain/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `terrain-kopernicus`, and the saves put into it | `_setup` | `python setup.py` |
| The install: under Kopernicus, without this mod or with it | `a-landed-craft-reloaded-in-flight` | `python setup.py --install kopernicus-stock` (or `kopernicus-fix`) |
| The protocol, on the same install | `a-landed-craft-reloaded-in-flight` | `python run.py --install kopernicus-stock --log reloads-kopernicus-stock.log.gz > reloads-kopernicus-stock.txt` |

`run.py` prints a raw log: one section per load, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables of this page, and `validate.py --install kopernicus-stock` (or `kopernicus-fix`)
checks what this page says of them, one PASS or FAIL per claim: that Kopernicus 252 or later ran; without this mod, that
the ground spreads over more than a tenth of a float step on every world; with it, that the ground stays within 0.1 mm,
the craft within a tenth of a float step, that it never rises by more than 1 mm, and that this mod placed the terrain of
the four bodies without its safeguard firing. Each script tells how to run it.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/terrain/non-regression/kopernicus/a-landed-craft-reloaded-in-flight/`](../../../../../ksp-auto-tests/ground/terrain/non-regression/kopernicus/a-landed-craft-reloaded-in-flight/):

- the saves: [`terrain-a-landed-craft-reloaded-in-flight-kerbin.sfs.zip`](../../../../../ksp-auto-tests/ground/terrain/non-regression/kopernicus/a-landed-craft-reloaded-in-flight/terrain-a-landed-craft-reloaded-in-flight-kerbin.sfs.zip),
  [`-mun`](../../../../../ksp-auto-tests/ground/terrain/non-regression/kopernicus/a-landed-craft-reloaded-in-flight/terrain-a-landed-craft-reloaded-in-flight-mun.sfs.zip),
  [`-minmus`](../../../../../ksp-auto-tests/ground/terrain/non-regression/kopernicus/a-landed-craft-reloaded-in-flight/terrain-a-landed-craft-reloaded-in-flight-minmus.sfs.zip),
  [`-gilly`](../../../../../ksp-auto-tests/ground/terrain/non-regression/kopernicus/a-landed-craft-reloaded-in-flight/terrain-a-landed-craft-reloaded-in-flight-gilly.sfs.zip);
- without this mod: [`reloads-kopernicus-stock.txt`](../../../../../ksp-auto-tests/ground/terrain/non-regression/kopernicus/a-landed-craft-reloaded-in-flight/reloads-kopernicus-stock.txt),
  [`reloads-kopernicus-stock.log.gz`](../../../../../ksp-auto-tests/ground/terrain/non-regression/kopernicus/a-landed-craft-reloaded-in-flight/reloads-kopernicus-stock.log.gz);
- this mod as installed: [`reloads-kopernicus-fix.txt`](../../../../../ksp-auto-tests/ground/terrain/non-regression/kopernicus/a-landed-craft-reloaded-in-flight/reloads-kopernicus-fix.txt),
  [`reloads-kopernicus-fix.log.gz`](../../../../../ksp-auto-tests/ground/terrain/non-regression/kopernicus/a-landed-craft-reloaded-in-flight/reloads-kopernicus-fix.log.gz).
