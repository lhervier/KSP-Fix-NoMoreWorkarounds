# BurstPQS: the bodies it leaves to stock

Part of [No More Workarounds](../../../../../README.md#ground), [Terrain](../../README.md#limits-and-solutions): one
limit, on BurstPQS.

**Status: checked, a limit this fix handles by itself. With Real Solar System 20.2.0.0, its latest release, it
only affects the Earth.** BurstPQS builds a body only if every terrain mod of that body has a Burst version.
Otherwise it gives the whole body back to stock, and says so in `KSP.log`:
`[BurstPQS] BatchPQS not supported for surface <body>. Falling back to regular PQS`. On a body left to stock, the
ground moves as on stock, and nothing corrects it if this mod's terrain fix is off. **This mod's terrain fix takes
over there by itself**, and steps back on the bodies BurstPQS builds: the ground of the Earth comes back within
0.354 mm over six loads, against 530 mm with BurstPQS alone.

## Why the Earth

Real Solar System 20.2.0.0 uses Kopernicus's own `VertexHeightMap` in place of `PQSMod_VertexHeightMapRSS`. It also
ships a Burst version of its other terrain mod, `PQSMod_VertexDefineCoastSmooth`, in `RealSolarSystem.BurstPQS.dll`.
**KSP does not load it**: `RealSolarSystem.BurstPQS.dll` asks for Real Solar System 21.0.0, while the release's
`RealSolarSystem.dll` is 20.2.0. KSP writes:

```
AssemblyLoader: Assembly 'RealSolarSystem.BurstPQS' has not met dependency 'RealSolarSystem' V21.0.0
[BurstPQS] PQSMod PQSMod_VertexDefineCoastSmooth is not supported by BatchPQS
[BurstPQS] BatchPQS not supported for surface Kerbin. Falling back to regular PQS
```

The Earth keeps its stock name in the log, `Kerbin`. The version numbers come from the release workflow of Real
Solar System: it writes the release number into the main assembly only, and the Burst assembly keeps the numbers
written in its source (21.0.0). Until a release ships a Burst assembly that KSP loads, the Earth stays with stock.

## The test

The protocol of [loading the same save](../../checking/loading.md#the-protocol), with its instruments, on the Moon
and Earth of Real Solar System, six loads of each: KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes
1.41.1, [KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel),
[KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight) and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol; Real Solar System
with its textures at 2048 and what it requires, and [BurstPQS](https://github.com/Phantomical/BurstPQS) with what it
requires, at the latest version CKAN offered on the day of the runs: Real Solar System 20.2.0.0, BurstPQS 1.0.36,
KSPBurst 1.7.4.15 (with its compiler), Kopernicus release 257, Modular Flight Integrator 1.2.10.0 and KSPTextureLoader
1.0.47, as `KSP.log` gives them. Two installs: **BurstPQS**, without this mod, and **BurstPQS + this mod**, as it
installs.

The saves are those of the loading page, made by hand under Real Solar System 20.1.3, the starting point; as on the
loading page, step 3 of `_setup` loads each with this mod under the release CKAN offers, lets the capsule come to
rest, and saves it again, and both installs load the saves made again
([On Real Solar System](../../checking/loading.md#the-moon-and-earth)).

In both installs, `KSP.log` says `BatchPQS enabled for surface Moon`, and `Falling back to regular PQS` for the
Earth and for no other body. With this mod, it adds `Moon: terrain placed by BurstPQS`, and
`Earth: terrain given back to stock by BurstPQS`, then `Earth: terrain placed in double precision`.

## BurstPQS

*On rails* and *Settled*, over the six loads, against the step of a float at that distance from the centre of the
body:

| series | loads | distance to the centre | float step there | spread of *On rails* | spread of *Settled* | in steps |
|---|---|---|---|---|---|---|
| the Moon | 6 | 1,744.4 km | 125 mm | 0.000 mm | 0.121 mm | 0.00 |
| Earth | 6 | 6,371.1 km | 500 mm | 0.000 mm | 527.781 mm | 1.06 |

*Difference*, in millimetres:

| load | the Moon | Earth |
|---|---|---|
| 1 | -113.297 | +715.627 *(moved up)* |
| 2 | -113.239 | +185.355 |
| 3 | -113.348 | +388.547 *(moved up)* |
| 4 | -113.287 | +293.666 *(moved up)* |
| 5 | -113.297 | +558.757 *(moved up)* |
| 6 | -113.196 | +360.745 *(moved up)* |
| **lowest to highest** | **0.152** | **530.271** |
| *the same, for the height KSP computes* | *0.001* | *2.009* |

- **The Moon:** BurstPQS holds the ground on its own, within 0.152 mm.
- **The Earth:** the ground comes back at another height at every load, by more than a step of a float, as on stock
  ([the loading page](../../checking/loading.md#the-moon-and-earth)); five loads out of six, it comes back inside the
  capsule, and KSP moves the capsule up itself (*moved up*).

## BurstPQS + this mod

| series | loads | distance to the centre | float step there | spread of *On rails* | spread of *Settled* | in steps |
|---|---|---|---|---|---|---|
| the Moon | 6 | 1,744.4 km | 125 mm | 0.000 mm | 0.320 mm | 0.00 |
| Earth | 6 | 6,371.1 km | 500 mm | 0.000 mm | 0.229 mm | 0.00 |

| load | the Moon | Earth |
|---|---|---|
| 1 | -113.277 | +120.943 |
| 2 | -113.289 | +121.149 |
| 3 | -113.204 | +121.251 |
| 4 | -113.381 | +121.153 |
| 5 | -113.310 | +121.227 |
| 6 | -113.235 | +121.298 |
| **lowest to highest** | **0.177** | **0.354** |
| *the same, for the height KSP computes* | *0.001* | *0.029* |

This mod leaves the Moon to BurstPQS, which holds it as alone, and takes the Earth over: its ground comes back within
0.354 mm, and KSP moved the capsule itself at no load, as with this mod without BurstPQS
([the loading page](../../checking/loading.md#what-the-measurements-say)).

## What it means for this fix

Turning the terrain fix off everywhere, because BurstPQS is installed, would leave uncorrected the bodies BurstPQS
gives back to stock: the Earth with Real Solar System 20.2.0.0. It has to be turned off only on the bodies BurstPQS
builds, and kept on the others. **It does so by itself**, as `KSP.log` shows above.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods, those of other authors at the latest version it
offers on the day of the run, which `extract.py` reads in `KSP.log`. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock install,
kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/terrain/automation/`](../../../../../ksp-auto-tests/ground/terrain/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `terrain-rss`, the saves put into it, then saved again with this mod (step 3) | `_setup` | `python setup.py` |
| The install: Real Solar System and BurstPQS, without this mod or with it | `the-bodies-it-leaves-to-stock` | `python setup.py --install burstpqs-rss-stock` (or `burstpqs-rss-fix`) |
| The protocol, on the same install | `the-bodies-it-leaves-to-stock` | `python run.py --install burstpqs-rss-stock --log loads-burstpqs-rss-stock.log.gz > loads-burstpqs-rss-stock.txt` |

`run.py` prints a raw log: one section per load, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables of this page, and `validate.py --install burstpqs-rss-stock` (or
`burstpqs-rss-fix`) checks what this page says of them, one PASS or FAIL per claim: that BurstPQS builds the Moon,
which holds within 0.5 mm, and gives the Earth back to stock, and no other body; without this mod, that the ground of
the Earth spreads over more than a tenth of a float step; with it, that this mod leaves the Moon to BurstPQS, takes
the Earth over, holds its ground within 0.5 mm and the capsule within a tenth of a float step. **The day a release of
Real Solar System ships a Burst assembly that KSP loads**, BurstPQS builds the Earth, the claims that it gives it back
to stock fail, and this page is to be looked at again. A run takes about ten minutes per install, and step 3 of
`_setup` about ten. Each script tells how to run it.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/terrain/limits/burst-pqs/the-bodies-it-leaves-to-stock/`](../../../../../ksp-auto-tests/ground/terrain/limits/burst-pqs/the-bodies-it-leaves-to-stock/):

- the saves: `terrain-the-bodies-it-leaves-to-stock-moon` and `-earth` (`.sfs.zip`), copies of those of the loading
  page, made by hand, and `terrain-the-bodies-it-leaves-to-stock-save-again-moon` and `-save-again-earth`, saved
  again with this mod, which the runs load;
- saving them again (step 3 of `_setup`, which made the nine saves of Real Solar System at once):
  `rss-save-again.txt`, `rss-save-again.log.gz`;
- BurstPQS: `loads-burstpqs-rss-stock.txt`, `loads-burstpqs-rss-stock.log.gz`;
- BurstPQS + this mod: `loads-burstpqs-rss-fix.txt`, `loads-burstpqs-rss-fix.log.gz`.
