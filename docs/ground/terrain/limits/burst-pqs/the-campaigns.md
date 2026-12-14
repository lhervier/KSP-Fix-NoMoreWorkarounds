# BurstPQS: the campaigns

Part of [No More Workarounds](../../../../../README.md#ground), [Terrain](../../README.md#limits-and-solutions): one
limit, on BurstPQS.

**Status: checked, nothing worse with this fix.** The five protocols of
[Checking the ground](../../README.md#checked), played with BurstPQS installed, without this mod and with it as
installed: on the bodies BurstPQS builds, the ground holds at a load, an approach, a vessel switch, a move of the
world and in a fast flight, with BurstPQS alone as with this mod too, and it is the ground this mod's terrain fix
builds without BurstPQS, within 0.039 mm. This mod's terrain fix steps back by itself on every body BurstPQS builds:
nothing placed twice.

## What BurstPQS does

BurstPQS replaces `PQS.BuildQuad`: on a body it builds, the vertex placement this fix patches is never called. It
works out the vertices in double precision, and while the world turns with the body, places the quads in double from
the body's own position and rotation, again at every update of their positions; it keeps `PQ.PrecisePosition` up to
date with that position, and places a quad taken back from its cache before it is made visible. On a body it cannot
build, because one of its terrain mods has no Burst version, it gives the whole body back to stock (see
[the bodies it leaves to stock](the-bodies-it-leaves-to-stock.md)). It has no code for `PQSCity` or `PQSCity2`, and
lets stock spawn the scatter.

## The test

The protocols of [loading the same save](../../checking/loading.md#the-protocol),
[coming back to a craft left parked](../../checking/approach.md#the-protocol),
[switching to a craft far away](../../checking/switching.md#the-protocol),
[driving on while the world moves](../../checking/driving.md#the-protocol) and
[in flight](../../checking/flight.md#the-protocol), with their instruments, on copies of their saves and of their
craft, on the four stock worlds (Kerbin alone but for the loading protocol). KSP 1.12.5 with Harmony, ModuleManager,
KSP Community Fixes 1.41.1, the KSP Diags each protocol reads and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays it; and
[BurstPQS](https://github.com/Phantomical/BurstPQS) with what it requires, at the latest version CKAN offered on the
day of the runs: BurstPQS 1.0.36, KSPBurst 1.7.4.15 (with its compiler), Kopernicus release 257, Modular Flight
Integrator 1.2.10.0 and KSPTextureLoader 1.0.47, as `KSP.log` gives them. Two installs: **BurstPQS**, without this
mod, and **BurstPQS + this mod**, as it installs. The saves were made on stock ground: BurstPQS's ground lies elsewhere,
and the craft settles onto it as the save loads, by the same amount at each load.

In both installs, `KSP.log` says `[BurstPQS] BatchPQS enabled for surface` for each of the four worlds, and never
`Falling back to regular PQS`. With this mod, it adds `<body>: terrain placed by BurstPQS` once for each body
played, never `terrain placed in double precision`: this mod places none of their quads.

## Loading the same save

Six loads of each save. *On rails* and *Settled*, over the six loads, against the step of a float at that distance
from the centre of the body, with BurstPQS:

| series | loads | distance to the centre | float step there | spread of *On rails* | spread of *Settled* | in steps |
|---|---|---|---|---|---|---|
| Kerbin | 6 | 600.1 km | 62.5 mm | 0.000 mm | 0.026 mm | 0.00 |
| Mun | 6 | 202.1 km | 15.6 mm | 0.000 mm | 0.032 mm | 0.00 |
| Minmus | 6 | 60.0 km | 3.91 mm | 0.000 mm | 0.058 mm | 0.01 |
| Gilly | 6 | 17.6 km | 1.95 mm | 0.000 mm | 0.029 mm | 0.01 |

*Difference*, in millimetres, with BurstPQS:

| load | Kerbin | Mun | Minmus | Gilly |
|---|---|---|---|---|
| 1 | -2.186 | -41.004 | -8.943 | +7.184 |
| 2 | -2.188 | -41.015 | -8.948 | +7.178 |
| 3 | -2.186 | -41.004 | -8.949 | +7.177 |
| 4 | -2.184 | -41.012 | -8.950 | +7.176 |
| 5 | -2.186 | -41.004 | -8.967 | +7.173 |
| 6 | -2.183 | -40.998 | -8.950 | +7.179 |
| **lowest to highest** | **0.005** | **0.017** | **0.024** | **0.011** |
| *the same, for the height KSP computes* | *0.000* | *0.001* | *0.000* | *0.001* |

With BurstPQS + this mod:

| series | loads | distance to the centre | float step there | spread of *On rails* | spread of *Settled* | in steps |
|---|---|---|---|---|---|---|
| Kerbin | 6 | 600.1 km | 62.5 mm | 0.000 mm | 0.020 mm | 0.00 |
| Mun | 6 | 202.1 km | 15.6 mm | 0.000 mm | 0.061 mm | 0.00 |
| Minmus | 6 | 60.0 km | 3.91 mm | 0.000 mm | 0.042 mm | 0.01 |
| Gilly | 6 | 17.6 km | 1.95 mm | 0.000 mm | 0.015 mm | 0.01 |

| load | Kerbin | Mun | Minmus | Gilly |
|---|---|---|---|---|
| 1 | -2.179 | -41.006 | -8.954 | +7.181 |
| 2 | -2.184 | -41.007 | -8.959 | +7.175 |
| 3 | -2.183 | -41.005 | -8.950 | +7.182 |
| 4 | -2.181 | -41.012 | -8.966 | +7.182 |
| 5 | -2.186 | -41.007 | -8.948 | +7.181 |
| 6 | -2.183 | -41.012 | -8.951 | +7.178 |
| **lowest to highest** | **0.007** | **0.007** | **0.018** | **0.007** |
| *the same, for the height KSP computes* | *0.000* | *0.001* | *0.000* | *0.001* |

The ground comes back within 0.024 mm, the craft within 0.061 mm, and KSP moved the craft itself at no load: as this
mod does without BurstPQS ([loading the same save](../../checking/loading.md#what-the-measurements-say)).

**Two codes, written apart, place the same ground.** The ground under the craft, the median over the six loads,
against that of the run with this mod and without BurstPQS on the same saves
([Kopernicus: a landed craft reloaded in flight](../../non-regression/kopernicus/a-landed-craft-reloaded-in-flight.md),
Kopernicus release 252), in millimetres from sea level; with BurstPQS:

| series | this run | this mod, without BurstPQS | apart |
|---|---|---|---|
| Kerbin | 64,782.893 | 64,782.895 | **0.002** |
| Mun | 2,143,847.711 | 2,143,847.747 | **0.036** |
| Minmus | -8.949 | -8.928 | **0.022** |
| Gilly | 4,573,588.968 | 4,573,588.972 | **0.004** |

With BurstPQS + this mod:

| series | this run | this mod, without BurstPQS | apart |
|---|---|---|---|
| Kerbin | 64,782.896 | 64,782.895 | **0.001** |
| Mun | 2,143,847.708 | 2,143,847.747 | **0.039** |
| Minmus | -8.951 | -8.928 | **0.023** |
| Gilly | 4,573,588.971 | 4,573,588.972 | **0.001** |

## Coming back to a craft left parked

Six round trips of the rover, on Kerbin. Over the series, with BurstPQS:

| what | spread |
|---|---|
| distance to the centre | 600.1 km |
| float step there | 62.5 mm |
| *On rails*, from line 2 to line 4, at most | 0.000 mm |
| *Settled*, at the start and after each round trip | 0.100 mm |
| *Difference*, the same | 0.019 mm |
| *Difference*, from line 4 to line 5, at most | 0.014 mm |
| the height KSP computes, every line read | 0.000 mm |

With BurstPQS + this mod:

| what | spread |
|---|---|
| distance to the centre | 600.1 km |
| float step there | 62.5 mm |
| *On rails*, from line 2 to line 4, at most | 0.000 mm |
| *Settled*, at the start and after each round trip | 0.011 mm |
| *Difference*, the same | 0.008 mm |
| *Difference*, from line 4 to line 5, at most | 0.010 mm |
| the height KSP computes, every line read | 0.000 mm |

The ground comes back within 0.019 mm, the craft within 0.100 mm.

## Switching to a craft far away

Six rounds, on Kerbin. Over the series, with BurstPQS:

| what | spread |
|---|---|
| distance to the centre | 600.1 km |
| float step there | 62.5 mm |
| *On rails*, every line read | 0.000 mm |
| *Settled*, after the switch | 0.033 mm |
| *Difference*, the save opened | 0.003 mm |
| *Difference*, after the switch | 0.004 mm |
| *Difference*, across the switch, at most | 0.002 mm |
| *Moved* minus *Difference*, after the switch | 0.034 mm |
| the height KSP computes, every line read | 0.000 mm |

With BurstPQS + this mod:

| what | spread |
|---|---|
| distance to the centre | 600.1 km |
| float step there | 62.5 mm |
| *On rails*, every line read | 0.000 mm |
| *Settled*, after the switch | 0.040 mm |
| *Difference*, the save opened | 0.002 mm |
| *Difference*, after the switch | 0.002 mm |
| *Difference*, across the switch, at most | 0.001 mm |
| *Moved* minus *Difference*, after the switch | 0.041 mm |
| the height KSP computes, every line read | 0.000 mm |

The ground is at the same place at each loading within 0.004 mm, the capsule within 0.040 mm.

## Driving on while the world moves

Three shifts of the floating origin, on the grass south of the runway. Across each shift, on the same spot, in
millimetres; with BurstPQS:

| shift | the ground | the height KSP computes | *Difference* |
|---|---|---|---|
| 1 | **+0.017** | +0.000 | +0.017 |
| 2 | **-0.014** | +0.000 | -0.014 |
| 3 | **-0.025** | +0.000 | -0.025 |

With BurstPQS + this mod:

| shift | the ground | the height KSP computes | *Difference* |
|---|---|---|---|
| 1 | **-0.018** | +0.000 | -0.018 |
| 2 | **+0.003** | +0.000 | +0.003 |
| 3 | **-0.025** | +0.000 | -0.025 |

No shift moves the ground by more than 0.025 mm.

## In flight

One flight of the rocket from the launchpad into the sea. The quads of the highest level, in millimetres; with
BurstPQS:

| measure | pairs | median | 90th percentile | largest |
|---|---|---|---|---|
| the same quad, from one *Log* to the next, under 100 m/s | 3,472 | 0.000 | 0.000 | 0.000 |
| the same quad, from one *Log* to the next, over 100 m/s | 24,884 | 0.068 | 0.322 | 1.188 |
| the step between siblings | 28,620 | 0.096 | 0.328 | 1.252 |
| the step between cousins both there from the first *Log*, built as the scene opened | 17,703 | 0.097 | 0.369 | 1.237 |
| the step between cousins, one at least built during the flight | 7,518 | 0.076 | 0.236 | 0.837 |

With BurstPQS + this mod:

| measure | pairs | median | 90th percentile | largest |
|---|---|---|---|---|
| the same quad, from one *Log* to the next, under 100 m/s | 3,472 | 0.000 | 0.000 | 0.000 |
| the same quad, from one *Log* to the next, over 100 m/s | 24,264 | 0.075 | 0.323 | 1.267 |
| the step between siblings | 28,000 | 0.106 | 0.350 | 1.272 |
| the step between cousins both there from the first *Log*, built as the scene opened | 17,572 | 0.111 | 0.387 | 1.364 |
| the step between cousins, one at least built during the flight | 7,102 | 0.085 | 0.234 | 0.899 |

Two quads built at different moments of the flight meet no worse than two built together: as this mod does without
BurstPQS ([in flight](../../checking/flight.md#what-the-measurements-say)).

## The statics, the scatter and the anchor

BurstPQS does not touch the statics, and lets stock spawn the scatter: this mod's fixes of the statics and of the
scatter still correct them, see [BurstPQS: the campaigns, the statics](../../../statics/non-regression/burst-pqs/the-campaigns.md)
and [Checking the scatter: under BurstPQS](../../../scatter/checking/burst-pqs.md). Nothing to play for the anchor: the
three stock behaviours this mod's anchor fix corrects lie in the anchor's part and in the loading of a vessel, and
BurstPQS has no code for either.

## Played by a script

The protocols are played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods, those of other authors at the latest version it
offers on the day of the run, which `extract.py` reads in `KSP.log`. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock install,
kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/terrain/automation/`](../../../../../ksp-auto-tests/ground/terrain/automation/), one folder per
protocol, `the-campaigns-loading`, `-approach`, `-switching`, `-driving` and `-flight`:

| Step | Folder | Script |
|---|---|---|
| The sandbox game `terrain-kopernicus`, the saves and the craft put into it | `_setup` | `python setup.py` |
| The install: BurstPQS, without this mod or with it | `the-campaigns-loading` | `python setup.py --install burstpqs-stock` (or `burstpqs-fix`) |
| The protocol, on the same install | `the-campaigns-loading` | `python run.py --install burstpqs-stock --log loads-burstpqs-stock.log.gz > loads-burstpqs-stock.txt` |

`run.py` prints a raw log, one line per reading of the game. From it and the `KSP.log` of the session, `extract.py`
writes the tables of this page, and `validate.py --install burstpqs-stock` (or `burstpqs-fix`) checks what this page
says of them, one PASS or FAIL per claim: that BurstPQS was loaded and built every body played; on both installs,
what the checking page claims of this mod (the ground within 0.1 mm, the craft within a tenth of a float step, no
shift moving the ground by more than 0.1 mm, quads built in flight meeting no worse than those built together), and,
on the loading protocol, the ground within 0.05 mm of that of this mod without BurstPQS; with this mod, that it left
every body to BurstPQS and placed none of their quads. A run of the five protocols takes about 75 minutes per
install, the approach protocol alone about 50. Each script tells how to run it.

The saves, the craft, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/terrain/limits/burst-pqs/the-campaigns/`](../../../../../ksp-auto-tests/ground/terrain/limits/burst-pqs/the-campaigns/):
the saves `terrain-the-campaigns-kerbin`, `-mun`, `-minmus`, `-gilly`, `-approach`, `-switching` and
`-driving-kerbin` (`.sfs.zip`), copies of those of the checking pages, and `Quad-Rocket.craft`; for each protocol,
`<run>-burstpqs-stock` and `<run>-burstpqs-fix` (`.txt` and `.log.gz`), `<run>` being `loads`, `trips`, `switches`,
`shifts` or `flight`.
