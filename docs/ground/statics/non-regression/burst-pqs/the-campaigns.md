# BurstPQS: the campaigns, the statics

Part of [No More Workarounds](../../../../../README.md#ground), [Statics](../../README.md#non-regression-tests): one
non-regression test, on BurstPQS.

**Status: checked, nothing worse with this fix.** Five protocols of the statics, played again with BurstPQS installed,
without this mod and with it as installed: BurstPQS places the ground in double on the bodies it builds, but has no
code for `PQSCity` or `PQSCity2`. Without this fix the statics keep the stock rounding, and since the ground no longer
moves, they now move **against** it; with it, they hold, as without BurstPQS. This mod's terrain fix leaves Kerbin and
the Mun to BurstPQS. The ground campaigns, and what BurstPQS does, are in
[BurstPQS: the campaigns](../../../terrain/limits/burst-pqs/the-campaigns.md).

## The test

The protocols of [loading the same save](../../checking/loading.md#the-saves) (Kerbin and the runway of the KSC; the
Mun and a runway of Kerbal Konstructs), [driving on while the world moves](../../checking/driving.md),
[time warp, in flight](../stock/time-warp.md#in-flight-low-over-a-static) (a capsule on a launch pad of Kerbal
Konstructs on the Mun), [facility levels](../stock/facility-levels.md) and [scene changes](../stock/scene-changes.md)
(on Kerbin), with their instruments, on copies of their saves and of their craft, and with their claims. KSP 1.12.5
with Harmony, ModuleManager, KSP Community Fixes 1.41.1, the KSP Diags each protocol reads and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays it; and
[BurstPQS](https://github.com/Phantomical/BurstPQS) with what it requires, at the latest version CKAN offered on the
day of the runs: BurstPQS 1.0.36, KSPBurst 1.7.4.15 (with its compiler), Kopernicus release 257, Modular Flight
Integrator 1.3.0.0 and KSPTextureLoader 1.0.47, as `KSP.log` gives them; on the Mun, Kerbal Konstructs 1.12.3.0. Two
installs: **BurstPQS**, without this mod, and **BurstPQS + this mod**, as it installs.

In both installs, `KSP.log` says `[BurstPQS] BatchPQS enabled for surface` for Kerbin, and for the Mun where it is
played, never `Falling back to regular PQS`. With this mod, it adds `<body>: terrain placed by BurstPQS` once for
each, never `terrain placed in double precision`: this mod's terrain fix places none of their quads, its statics fix
still places the statics.

## Loading the same save

Six loads of each save, both craft read at each. *Ground under craft* on Kerbin, in millimetres from sea level, with
BurstPQS:

| load | *Ground under craft*, on the grass | *Ground under craft*, on the runway | **step** |
|---|---|---|---|
| 1 | 64,783.393 | 69,083.638 | +4,300.245 |
| 2 | 64,783.384 | 69,055.267 | +4,271.883 |
| 3 | 64,783.322 | 69,130.925 | +4,347.602 |
| 4 | 64,783.378 | 69,063.650 | +4,280.272 |
| 5 | 64,783.375 | 69,110.388 | +4,327.013 |
| 6 | 64,783.386 | 69,054.079 | +4,270.693 |
| **lowest to highest** | **0.071 mm** | **76.846 mm** | **76.910 mm** |

With BurstPQS + this mod:

| load | *Ground under craft*, on the grass | *Ground under craft*, on the runway | **step** |
|---|---|---|---|
| 1 | 64,783.383 | 69,080.704 | +4,297.321 |
| 2 | 64,783.359 | 69,080.705 | +4,297.346 |
| 3 | 64,783.340 | 69,080.740 | +4,297.400 |
| 4 | 64,783.394 | 69,080.518 | +4,297.124 |
| 5 | 64,783.379 | 69,080.832 | +4,297.453 |
| 6 | 64,783.380 | 69,080.547 | +4,297.166 |
| **lowest to highest** | **0.054 mm** | **0.315 mm** | **0.329 mm** |

On the Mun, with BurstPQS:

| load | *Ground under craft*, on the ground | *Ground under craft*, on the Kerbal Konstructs runway | **step** |
|---|---|---|---|
| 1 | 4,123,561.888 | 4,122,763.513 | -798.375 |
| 2 | 4,123,561.880 | 4,122,737.545 | -824.334 |
| 3 | 4,123,561.896 | 4,122,738.898 | -822.998 |
| 4 | 4,123,561.887 | 4,122,741.087 | -820.799 |
| 5 | 4,123,561.900 | 4,122,745.494 | -816.406 |
| 6 | 4,123,561.882 | 4,122,737.990 | -823.892 |
| **lowest to highest** | **0.020 mm** | **25.968 mm** | **25.959 mm** |
| **the same, from load 2** | **0.020 mm** | **7.948 mm** | **7.928 mm** |

With BurstPQS + this mod:

| load | *Ground under craft*, on the ground | *Ground under craft*, on the Kerbal Konstructs runway | **step** |
|---|---|---|---|
| 1 | 4,123,561.862 | 4,122,763.184 | -798.678 |
| 2 | 4,123,561.898 | 4,122,741.860 | -820.038 |
| 3 | 4,123,561.863 | 4,122,741.850 | -820.013 |
| 4 | 4,123,561.879 | 4,122,741.871 | -820.009 |
| 5 | 4,123,561.864 | 4,122,741.859 | -820.004 |
| 6 | 4,123,561.892 | 4,122,741.866 | -820.026 |
| **lowest to highest** | **0.037 mm** | **21.334 mm** | **21.360 mm** |
| **the same, from load 2** | **0.036 mm** | **0.021 mm** | **0.034 mm** |

The ground holds within 0.071 mm in all four runs. The runway moves against it without this fix; with it, it holds,
but at the first load on the Mun, where Kerbal Konstructs reads another surface of its runway, as without BurstPQS
(the case of [a section of the runway at the first loading](../../work-in-progress/kerbal-konstructs/a-section-of-the-runway-at-the-first-loading.md)).

## Driving on while the world moves

Three shifts of the floating origin, the deck under the rover on the runway of the KSC across each, in millimetres,
with BurstPQS:

| shift | the deck | the height KSP computes | *Difference* |
|---|---|---|---|
| 1 | **+1.770** | +0.000 | +1.770 |
| 2 | **-1.342** | +0.000 | -1.342 |
| 3 | **-4.456** | +0.000 | -4.456 |

With BurstPQS + this mod:

| shift | the deck | the height KSP computes | *Difference* |
|---|---|---|---|
| 1 | **-0.021** | +0.000 | -0.021 |
| 2 | **+0.021** | +0.000 | +0.021 |
| 3 | **-0.013** | -0.000 | -0.013 |

Without this fix, each shift moves the deck, by anything up to a float step (62.5 mm there): in the run published here,
by 4.456 mm at most; in two more runs, by 25.548 and 13.626 mm at most. The claim is that one shift at least moves it
by more than a millimetre. With this fix, it stays within 0.021 mm.

## Time warp, in flight

The capsule on the launch pad Kerbal Konstructs places on the Mun, read before and after a rover passes 3 km from it
at 10× on rails, then *Switch To* the capsule, in millimetres, with BurstPQS:

| reading | universal time | *Difference* |
|---|---|---|
| the save loaded | 74,571 s | +27,588.528 |
| after the pass, *Switch To* the capsule | 74,777 s | +27,590.779 |

| what | value |
|---|---|
| *Difference*, after minus before | +2.250 |
| distance to the centre | 205.9 km |
| float step there | 15.6 mm |

With BurstPQS + this mod:

| reading | universal time | *Difference* |
|---|---|---|
| the save loaded | 74,571 s | +27,575.040 |
| after the pass, *Switch To* the capsule | 74,778 s | +27,575.043 |

| what | value |
|---|---|
| *Difference*, after minus before | +0.003 |
| distance to the centre | 205.9 km |
| float step there | 15.6 mm |

Without this fix, where the launch pad comes back after the *Switch To* is a draw of the loading, as without BurstPQS:
not judged. With it, the launch pad is taken out of its sphere as the rover comes within reach, put back as it
leaves, and comes back where it was.

## Facility levels

At each level of the launchpad and the runway, four arrivals on each (a launch, two reverts, a quickload), in
millimetres, with BurstPQS:

| on | level | arrivals | *Difference*, lowest | *Difference*, highest | spread |
|---|---|---|---|---|---|
| launchpad | 1 | 4 | +2,712.679 | +2,759.777 | 47.098 mm |
| launchpad | 2 | 4 | +4,936.393 | +5,030.082 | 93.689 mm |
| launchpad | 3 | 4 | +7,611.068 | +7,761.314 | 150.246 mm |
| runway | 1 | 4 | +4,031.211 | +4,125.295 | 94.084 mm |
| runway | 2 | 4 | +4,095.213 | +4,153.402 | 58.189 mm |
| runway | 3 | 4 | +4,229.998 | +4,341.778 | 111.779 mm |

With BurstPQS + this mod:

| on | level | arrivals | *Difference*, lowest | *Difference*, highest | spread |
|---|---|---|---|---|---|
| launchpad | 1 | 4 | +2,747.092 | +2,747.156 | 0.064 mm |
| launchpad | 2 | 4 | +4,954.380 | +4,954.425 | 0.045 mm |
| launchpad | 3 | 4 | +7,628.982 | +7,629.080 | 0.098 mm |
| runway | 1 | 4 | +4,064.037 | +4,064.135 | 0.098 mm |
| runway | 2 | 4 | +4,116.543 | +4,116.767 | 0.223 mm |
| runway | 3 | 4 | +4,301.155 | +4,301.275 | 0.120 mm |

## Scene changes

A rocket on the launchpad through every way of leaving the flight and coming back to it, eleven arrivals, and a rover
on the runway, in millimetres, with BurstPQS:

| on | arrivals | *Difference*, lowest | *Difference*, highest | spread |
|---|---|---|---|---|
| launchpad | 11 | +2,686.279 | +2,794.948 | 108.669 mm |
| runway | 1 | +4,045.409 | +4,045.409 | 0.000 mm |

With BurstPQS + this mod:

| on | arrivals | *Difference*, lowest | *Difference*, highest | spread |
|---|---|---|---|---|
| launchpad | 11 | +2,747.092 | +2,747.273 | 0.181 mm |
| runway | 1 | +4,064.214 | +4,064.214 | 0.000 mm |

## On Real Solar System

Not played here: BurstPQS gives the Earth of Real Solar System 20.2 back to stock
([BurstPQS: the bodies it leaves to stock](../../../terrain/limits/burst-pqs/the-bodies-it-leaves-to-stock.md)), so the
statics of Cape Canaveral stand on the ground stock builds, which the pages of Real Solar System check without
BurstPQS: [the runway fix](../real-solar-system/the-runway-fix.md) and the runs on Earth of
[scene changes](../stock/scene-changes.md).

## Played by a script

The protocols are played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods, those of other authors at the latest version it
offers on the day of the run, which `extract.py` reads in `KSP.log`. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock install,
kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/statics/automation/`](../../../../../ksp-auto-tests/ground/statics/automation/), one folder per
protocol, `the-campaigns-loading`, `-driving`, `-time-warp-in-flight`, `-facility-levels` and `-scene-changes`:

| Step | Folder | Script |
|---|---|---|
| The games `statics` and `statics-career`, the saves and the craft put into them | `_setup` | `python setup.py --step 1` |
| The install: BurstPQS, without this mod or with it | `the-campaigns-loading` | `python setup.py --install burstpqs-stock` (or `burstpqs-fix`, `burstpqs-kk-stock`, `burstpqs-kk-fix`) |
| The protocol, on the same install | `the-campaigns-loading` | `python run.py --install burstpqs-stock --log loads-burstpqs-stock.log.gz > loads-burstpqs-stock.txt` |

Six installs: `burstpqs-stock` and `burstpqs-fix` (loading on Kerbin, driving) in the game `statics`;
`burstpqs-kk-stock` and `burstpqs-kk-fix`, the same with Kerbal Konstructs and the files of its runway and launch pad
on the Mun (loading on the Mun, time warp), in the same game; `burstpqs-career-stock` and `burstpqs-career-fix`
(facility levels, scene changes) in the career game `statics-career`. With this mod, the `setup.py` of time warp,
facility levels and scene changes sets its Statics fix at `logLevel = Debug`, as on their pages. `run.py` prints a raw
log, one line per reading of the game. From it and the `KSP.log` of the session, `extract.py` writes the tables of
this page, and `validate.py --install burstpqs-stock` (or the others) checks, one PASS or FAIL per claim, what the
page of each protocol claims on its install of the same name without `burstpqs-`, with the same thresholds, but for
driving without this mod (a shift moving the deck by more than 1 mm, rather than a tenth of a float step); then that
BurstPQS was loaded and built Kerbin, and the Mun where it is played, and, with this mod, that its terrain fix left
them to BurstPQS and placed none of their quads. A run takes about 5 to 12 minutes per protocol and install, about 75
minutes for the six installs. Each script tells how to run it.

The saves, the craft, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/statics/non-regression/burst-pqs/the-campaigns/`](../../../../../ksp-auto-tests/ground/statics/non-regression/burst-pqs/the-campaigns/):
the saves `statics-the-campaigns-loading-kerbin` and `-loading-mun`, copies of those the loading page loads (made again
with this mod by its `_setup`), and `statics-the-campaigns-time-warp-mun`, a copy of the save of time warp
(`.sfs.zip`); `Diag2-Rover.craft`, `Diag3-Rocket.craft` and `Diag3-Rover.craft`; for each protocol, `<run>-<install>`
(`.txt` and `.log.gz`), `<run>` being `loads`, `shifts`, `in-flight`, `levels` or `scenes`.
