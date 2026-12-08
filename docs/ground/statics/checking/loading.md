# Checking the statics: loading the same save

Part of [No More Workarounds](../../../../README.md#ground), [Statics](../README.md#checked): the measurements that
check [its culprit](../the-culprit.md), on two identical craft handed back by a save, one on a runway and one on the
ground beside it, on stock and with this fix.

Two instruments take the readings, at the same moments.
[KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel) reads the craft: *On rails*, its
distance to the centre of the body as the save hands it back; *Settled*, the same once it has come to rest; *Moved*,
the second minus the first. [KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight) reads the
first surface a ray pointed straight down meets under the craft, *Ground under craft*: under the craft on the runway,
the deck of the runway; under the other, the terrain. Each instrument's page has its method. The protocol, step by
step: [The protocol: a runway and the ground beside it](loading-protocol.md).

A craft on a runway alone would only say that it comes back at a different height at every load. The step between
the two craft says more: if the runway kept its height against the ground beside it, that step would be the same at
every load.

- **On Kerbin**, the runway of the KSC and the grass beside it, 152 m apart.
- **On the Mun**, a runway placed by [Kerbal Konstructs](https://github.com/KSP-RO/Kerbal-Konstructs) — the model of
  the KSC's runway it offers — and the ground 42 m from it. The runway hangs from a group of Kerbal Konstructs, itself
  a `PQSCity` of its own: the second culprit, placed by a mod. The ground there is not flat, so the step between the
  two spots is not the height of the deck; it does not need to be, as long as it does not move. On the Mun,
  [KSP Diag - Colliders](https://github.com/lhervier/KSP-Diag-Colliders) also lists the colliders of the statics near
  the craft at each reading, and whether each is on.

This fix is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), so every run
on this page is played in an install that has it: KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1,
both instruments, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol —
and this fix, or not. On the Mun, the same plus Kerbal Konstructs and what it requires, at the latest version CKAN
offered on the day of the runs: Kerbal Konstructs 1.12.3.0, CustomPreLaunchChecks 1.8.1.0; and KSP Diag -
Colliders.

## The saves

Both saves were made by hand, without this fix: each holds two craft, a Mk1 command pod on an empty FL-T100 tank,
and opens on the craft on the ground ([The saves](loading-protocol.md#the-save)). Made without this fix, their craft
lie a few centimetres off this fix's ground: loaded with it, they would move at every load, and the page would
measure that. So a script loads each once with this fix, waits until both craft lie still, saves the game again, and
takes out of the new save what this fix wrote into it: the page loads **the save made again**, on stock as with this
fix.

On Kerbin, the craft on the grass came to rest 29.3 mm higher than where the save put it, after rising 69.4 mm. The
craft on the runway moved too: the save made again has it `LANDED`, where the save made by hand had it `PRELAUNCH`, as
a launch from the Spaceplane Hangar leaves it; KSP keeps `PRELAUNCH` only for a craft that stays landed and slower
than 2.5 m/s. It is still parked on the runway. On the Mun, the craft on the ground came to rest 4.2 mm lower than
where the save put it.

## On stock

### Kerbin, the runway of the KSC

*Settled*, in millimetres:

| load | *Settled*, on the grass | *Settled*, on the runway | **step** |
|---|---|---|---|
| 1 | 600,065,405.837 *(exploded)* | 600,069,426.427 | +4,020.590 *(left out)* |
| 2 | 600,065,069.483 | 600,069,398.185 | +4,328.701 |
| 3 | 600,065,161.616 | 600,069,442.895 | +4,281.279 |
| 4 | 600,065,117.258 | 600,069,434.051 | +4,316.794 |
| 5 | 600,065,013.836 | 600,069,333.678 | +4,319.842 |
| 6 | 600,065,130.423 | 600,069,368.280 | +4,237.857 |
| **lowest to highest** | **147.780 mm** | **109.217 mm** | **90.844 mm** |

*On rails*:

| craft | *On rails*, first load | float step there | spread of *On rails* |
|---|---|---|---|
| on the grass | 600,065,095.935 | 62.5 mm | 0.000 mm |
| on the runway | 600,069,393.308 | 62.5 mm | 0.000 mm |

*Moved*, in millimetres:

| load | on the grass | on the runway |
|---|---|---|
| 1 | none *(exploded)* | +33.119 |
| 2 | -26.452 | +4.877 |
| 3 | +65.681 | +49.587 |
| 4 | +21.323 | +40.744 |
| 5 | -82.099 | -59.630 |
| 6 | +34.488 | -25.028 |

The ground under each craft, in millimetres:

| load | *Ground under craft*, on the grass | *Ground under craft*, on the runway | **step** |
|---|---|---|---|
| 1 | 64,937.920 *(exploded)* | 69,113.828 | +4,175.908 *(left out)* |
| 2 | 64,756.697 | 69,085.477 | +4,328.780 |
| 3 | 64,848.998 | 69,130.214 | +4,281.216 |
| 4 | 64,804.644 | 69,121.280 | +4,316.636 |
| 5 | 64,701.218 | 69,020.903 | +4,319.685 |
| 6 | 64,817.877 | 69,055.729 | +4,237.853 |
| **lowest to highest** | **147.780 mm** | **109.311 mm** | **90.927 mm** |

| the height KSP computes | on the grass | on the runway |
|---|---|---|
| lowest to highest | 0.000 mm | 0.000 mm |

KSP hands both craft back at the same place at every load, to a thousandth of a millimetre, and the height it
computes under them does not move. The ground and the deck come back somewhere else every time, and not together:
the step between the deck and the grass beside it changes by 90.927 mm, one and a half steps of a float there
(62.5 mm). At the first load, the ground came back far enough inside the craft on the grass to throw it: its tank
exploded, and what the instruments read after is the pod alone, a craft of its own, left out of the spreads.

### The Mun, a runway placed by Kerbal Konstructs

*Settled*, in millimetres:

| load | *Settled*, on the ground | *Settled*, on the Kerbal Konstructs runway | **step** |
|---|---|---|---|
| 1 | 204,123,873.627 | 204,123,071.966 | -801.661 |
| 2 | 204,123,876.010 | 204,123,068.300 | -807.710 |
| 3 | 204,123,869.186 | 204,123,051.433 | -817.753 |
| 4 | 204,123,886.361 | 204,123,054.656 | -831.705 |
| 5 | 204,123,871.610 | 204,123,046.031 | -825.579 |
| 6 | 204,123,873.357 | 204,123,064.053 | -809.304 |
| **lowest to highest** | **17.175 mm** | **25.934 mm** | **30.044 mm** |
| **the same, from load 2** | **17.175 mm** | **22.269 mm** | **23.995 mm** |

*On rails*:

| craft | *On rails*, first load | float step there | spread of *On rails* |
|---|---|---|---|
| on the ground | 204,123,943.055 | 15.6 mm | 0.000 mm |
| on the Kerbal Konstructs runway | 204,123,075.687 | 15.6 mm | 0.000 mm |

*Moved*, in millimetres:

| load | on the ground | on the Kerbal Konstructs runway |
|---|---|---|
| 1 | -69.428 | -3.721 |
| 2 | -67.045 | -7.387 |
| 3 | -73.869 | -24.254 |
| 4 | -56.694 | -21.031 |
| 5 | -71.445 | -29.656 |
| 6 | -69.698 | -11.634 |

The ground under each craft, in millimetres:

| load | *Ground under craft*, on the ground | *Ground under craft*, on the Kerbal Konstructs runway | **step** |
|---|---|---|---|
| 1 | 4,123,560.669 | 4,122,759.479 | -801.191 |
| 2 | 4,123,562.974 | 4,122,755.828 | -807.146 |
| 3 | 4,123,556.172 | 4,122,738.939 | -817.233 |
| 4 | 4,123,573.390 | 4,122,742.156 | -831.234 |
| 5 | 4,123,558.624 | 4,122,733.554 | -825.071 |
| 6 | 4,123,560.372 | 4,122,751.564 | -808.809 |
| **lowest to highest** | **17.218 mm** | **25.925 mm** | **30.043 mm** |
| **the same, from load 2** | **17.218 mm** | **22.275 mm** | **24.088 mm** |

| the height KSP computes | on the ground | on the Kerbal Konstructs runway |
|---|---|---|
| lowest to highest | 0.025 mm | 0.057 mm |

The colliders of the statics near the craft flown, on at some readings only:

| load | craft flown | colliders on | not on at every reading |
|---|---|---|---|
| 1 | on the ground | 4 | Section2/Section2_Mesh, Section3/Section3_Mesh |
| 1 | on the Kerbal Konstructs runway | 5 | Section2/Section2_Mesh, Section3/Section3_Mesh |
| 2 | on the ground | 2 | Section2/Section2_Mesh (off), Section3/Section3_Mesh (off) |
| 2 | on the Kerbal Konstructs runway | 3 | Section2/Section2_Mesh (off), Section3/Section3_Mesh (off) |
| 3 | on the ground | 2 | Section2/Section2_Mesh (off), Section3/Section3_Mesh (off) |
| 3 | on the Kerbal Konstructs runway | 3 | Section2/Section2_Mesh (off), Section3/Section3_Mesh (off) |
| 4 | on the ground | 2 | Section2/Section2_Mesh (off), Section3/Section3_Mesh (off) |
| 4 | on the Kerbal Konstructs runway | 3 | Section2/Section2_Mesh (off), Section3/Section3_Mesh (off) |
| 5 | on the ground | 2 | Section2/Section2_Mesh (off), Section3/Section3_Mesh (off) |
| 5 | on the Kerbal Konstructs runway | 3 | Section2/Section2_Mesh (off), Section3/Section3_Mesh (off) |
| 6 | on the ground | 2 | Section2/Section2_Mesh (off), Section3/Section3_Mesh (off) |
| 6 | on the Kerbal Konstructs runway | 3 | Section2/Section2_Mesh (off), Section3/Section3_Mesh (off) |

The runway placed by Kerbal Konstructs does the same as the KSC's: the step between its deck and the ground beside it
changes by 30.043 mm, about two steps of a float there (15.6 mm). The craft on the ground is handed back 68 mm
higher than where the save puts it: it does not skip KSP's own pass that sets a landed craft onto the height KSP
computes as it is loaded, and that height lies above the collision surface of the terrain; it then falls by as much.

At the first load of the session, two sections of the deck, `Section2_Mesh` and `Section3_Mesh`, have their collider
on; from the second load on, they are off. On stock that first load does not stand apart: the deck comes back
3.7 mm above the highest of the five others, a fraction of the 22.3 mm they spread over.

## This fix as installed

### Kerbin, the runway of the KSC

*Settled*, in millimetres:

| load | *Settled*, on the grass | *Settled*, on the runway | **step** |
|---|---|---|---|
| 1 | 600,065,095.949 | 600,069,393.205 | +4,297.255 |
| 2 | 600,065,095.915 | 600,069,393.282 | +4,297.367 |
| 3 | 600,065,095.938 | 600,069,393.343 | +4,297.404 |
| 4 | 600,065,095.893 | 600,069,393.205 | +4,297.312 |
| 5 | 600,065,096.015 | 600,069,393.336 | +4,297.321 |
| 6 | 600,065,095.895 | 600,069,393.221 | +4,297.325 |
| **lowest to highest** | **0.122 mm** | **0.138 mm** | **0.149 mm** |

*On rails*:

| craft | *On rails*, first load | float step there | spread of *On rails* |
|---|---|---|---|
| on the grass | 600,065,095.935 | 62.5 mm | 0.000 mm |
| on the runway | 600,069,393.308 | 62.5 mm | 0.000 mm |

*Moved*, in millimetres:

| load | on the grass | on the runway |
|---|---|---|
| 1 | +0.014 | -0.103 |
| 2 | -0.020 | -0.026 |
| 3 | +0.003 | +0.035 |
| 4 | -0.042 | -0.103 |
| 5 | +0.080 | +0.028 |
| 6 | -0.040 | -0.087 |

The ground under each craft, in millimetres:

| load | *Ground under craft*, on the grass | *Ground under craft*, on the runway | **step** |
|---|---|---|---|
| 1 | 64,783.391 | 69,080.672 | +4,297.281 |
| 2 | 64,783.389 | 69,080.658 | +4,297.270 |
| 3 | 64,783.367 | 69,080.681 | +4,297.314 |
| 4 | 64,783.356 | 69,080.622 | +4,297.266 |
| 5 | 64,783.384 | 69,080.801 | +4,297.417 |
| 6 | 64,783.391 | 69,080.524 | +4,297.133 |
| **lowest to highest** | **0.036 mm** | **0.277 mm** | **0.285 mm** |

| the height KSP computes | on the grass | on the runway |
|---|---|---|
| lowest to highest | 0.000 mm | 0.000 mm |

The deck of the runway comes back within 0.277 mm, the grass within 0.036 mm, and the step between them
within 0.285 mm. Both craft come to rest within 0.138 mm of where they rested at the other loads.

### The Mun, a runway placed by Kerbal Konstructs

*Settled*, in millimetres:

| load | *Settled*, on the ground | *Settled*, on the Kerbal Konstructs runway | **step** |
|---|---|---|---|
| 1 | 204,123,874.783 | 204,123,075.692 | -799.091 |
| 2 | 204,123,874.878 | 204,123,054.365 | -820.513 |
| 3 | 204,123,874.811 | 204,123,054.340 | -820.471 |
| 4 | 204,123,874.874 | 204,123,054.362 | -820.512 |
| 5 | 204,123,874.852 | 204,123,054.357 | -820.495 |
| 6 | 204,123,874.919 | 204,123,054.349 | -820.570 |
| **lowest to highest** | **0.136 mm** | **21.353 mm** | **21.480 mm** |
| **the same, from load 2** | **0.108 mm** | **0.026 mm** | **0.099 mm** |

*On rails*:

| craft | *On rails*, first load | float step there | spread of *On rails* |
|---|---|---|---|
| on the ground | 204,123,874.788 | 15.6 mm | 0.000 mm |
| on the Kerbal Konstructs runway | 204,123,075.687 | 15.6 mm | 0.000 mm |

*Moved*, in millimetres:

| load | on the ground | on the Kerbal Konstructs runway |
|---|---|---|
| 1 | -0.006 | +0.005 |
| 2 | +0.090 | -21.322 |
| 3 | +0.023 | -21.347 |
| 4 | +0.086 | -21.325 |
| 5 | +0.063 | -21.330 |
| 6 | +0.131 | -21.338 |

The ground under each craft, in millimetres:

| load | *Ground under craft*, on the ground | *Ground under craft*, on the Kerbal Konstructs runway | **step** |
|---|---|---|---|
| 1 | 4,123,561.842 | 4,122,763.188 | -798.653 |
| 2 | 4,123,561.829 | 4,122,741.872 | -819.957 |
| 3 | 4,123,561.844 | 4,122,741.860 | -819.984 |
| 4 | 4,123,561.822 | 4,122,741.867 | -819.955 |
| 5 | 4,123,561.845 | 4,122,741.869 | -819.976 |
| 6 | 4,123,561.811 | 4,122,741.858 | -819.952 |
| **lowest to highest** | **0.034 mm** | **21.330 mm** | **21.331 mm** |
| **the same, from load 2** | **0.034 mm** | **0.014 mm** | **0.031 mm** |

| the height KSP computes | on the ground | on the Kerbal Konstructs runway |
|---|---|---|
| lowest to highest | 0.010 mm | 0.000 mm |

The colliders of the statics near the craft flown, on at some readings only:

| load | craft flown | colliders on | not on at every reading |
|---|---|---|---|
| 1 | on the ground | 4 | Section2/Section2_Mesh, Section3/Section3_Mesh |
| 1 | on the Kerbal Konstructs runway | 5 | Section2/Section2_Mesh, Section3/Section3_Mesh |
| 2 | on the ground | 2 | Section2/Section2_Mesh (off), Section3/Section3_Mesh (off) |
| 2 | on the Kerbal Konstructs runway | 3 | Section2/Section2_Mesh (off), Section3/Section3_Mesh (off) |
| 3 | on the ground | 2 | Section2/Section2_Mesh (off), Section3/Section3_Mesh (off) |
| 3 | on the Kerbal Konstructs runway | 3 | Section2/Section2_Mesh (off), Section3/Section3_Mesh (off) |
| 4 | on the ground | 2 | Section2/Section2_Mesh (off), Section3/Section3_Mesh (off) |
| 4 | on the Kerbal Konstructs runway | 3 | Section2/Section2_Mesh (off), Section3/Section3_Mesh (off) |
| 5 | on the ground | 2 | Section2/Section2_Mesh (off), Section3/Section3_Mesh (off) |
| 5 | on the Kerbal Konstructs runway | 3 | Section2/Section2_Mesh (off), Section3/Section3_Mesh (off) |
| 6 | on the ground | 2 | Section2/Section2_Mesh (off), Section3/Section3_Mesh (off) |
| 6 | on the Kerbal Konstructs runway | 3 | Section2/Section2_Mesh (off), Section3/Section3_Mesh (off) |

From the second load on, the deck comes back within 0.014 mm, the ground within 0.034 mm, and the
step within 0.031 mm. At the first load, the deck reads 21.3 mm higher, and the craft on the runway rests that
much higher: the two sections of the deck are still on, as on stock, and the ray meets them first. From the second
load on they are off, and the craft on the runway falls by 21.3 mm onto the deck's own collider.

## What the measurements say

**A runway moves on its own, and this fix stops it.** On stock, the step between the deck and the ground beside it
changes by up to 90.927 mm on Kerbin and 30.043 mm on the Mun from one load to the next: the runway does
not follow the ground, it draws a rounding of its own. That is the second culprit, a static placed through a float at
planet scale — by the game on Kerbin, by Kerbal Konstructs on the Mun. With this fix, the deck of the KSC comes back
within 0.277 mm, and the step within 0.285 mm.

**On the runway, both instruments agree.** The craft on the runway of the KSC comes to rest within
0.138 mm, the deck under it comes back within 0.277 mm: the craft rests on the deck, and the deck
no longer moves.

**The runway of the KSC keeps a larger remainder than the grass.** A few tenths of a millimetre on the runway, with
both instruments; on the grass, a few hundredths for the ground. Where the remainder of the runway comes from is not
established yet. It is still several hundred times smaller than what stock does.

**On the Mun, the first load of a session reads another surface.** Kerbal Konstructs leaves two sections of the deck
on at the first load and switches them off from the second on, on stock as with this fix: KSP Diag - Colliders lists
them on, then off, at every series. This is not a rounding, and this fix does not touch it; with this fix, the deck
comes back within 0.014 mm from the second load on. Why those sections are only on at the first load is not
established ([Kerbal Konstructs: a section of the runway at the first
loading](../work-in-progress/kerbal-konstructs/a-section-of-the-runway-at-the-first-loading.md)); on the runway of
the KSC, nothing of the kind shows.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods, those of other authors at the latest version it
offers on the day of the run. They change the KSP install the environment variable `KSPDIR` points at (its mods, its
`settings.cfg`, a game under `saves/`), and ask first: a clean stock install, kept for the tests, is best. They start
KSP and quit it themselves. In
[`ksp-auto-tests/ground/statics/automation/`](../../../../ksp-auto-tests/ground/statics/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `statics`, and the saves made by hand put into it | `_setup` | `python setup.py --step 1` |
| The save of Kerbin saved again with this fix | `_setup` | `python setup.py --step 2` |
| The save of the Mun saved again with Kerbal Konstructs and this fix | `_setup` | `python setup.py --step 3` |
| The install: on stock, with this fix, and the same with Kerbal Konstructs | `loading` | `python setup.py --install stock` (or `fix`, `kk-stock`, `kk-fix`) |
| The protocol, on the same install | `loading` | `python run.py --install stock --log loads-stock.log.gz > loads-stock.txt` |

`run.py` prints a raw log: two sections per load, one per craft, one line per reading of the game. From it and the
`KSP.log` of the session, `extract.py` writes the tables of this page, and `validate.py --install stock` (or another
install) checks what this page says of them, one PASS or FAIL per claim: on stock, that the step between the deck and
the ground spreads over more than a tenth of a float step; with this fix, that the deck, the ground, the step and both
craft stay within half a millimetre (on the Mun, from the second load on), that no part explodes and that KSP moves no
craft itself; on the Mun, that two sections of the deck are on at the first load only. Each script tells how to run
it. On the Mun, the setup of the install also merges the two files of the runway into `GameData`: the save alone does
not hold it ([The same on the Mun](loading-protocol.md#the-same-on-the-mun-with-a-runway-placed-by-a-mod)).

Steps 2 and 3 of `_setup` make the saves this page loads: each installs this fix (and Kerbal Konstructs on the Mun),
loads the save made by hand, waits until both craft lie still, records both instruments, saves the game and takes out
of the save what this fix wrote. It checks what it made, one PASS or FAIL per claim: this fix loaded, both craft at
rest and moved by less than 200 mm, the save holding both craft landed, and nothing of this fix left in it. The saves
it makes differ from those published by a fraction of a millimetre: where a craft comes to rest varies a little from
one load to the next.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/statics/checking/loading/`](../../../../ksp-auto-tests/ground/statics/checking/loading/):

- the saves made by hand: [`statics-loading-kerbin.sfs.zip`](../../../../ksp-auto-tests/ground/statics/checking/loading/statics-loading-kerbin.sfs.zip),
  [`statics-loading-mun.sfs.zip`](../../../../ksp-auto-tests/ground/statics/checking/loading/statics-loading-mun.sfs.zip),
  and the two files of the runway on the Mun, in
  [`statics-loading-mun/GameData/`](../../../../ksp-auto-tests/ground/statics/checking/loading/statics-loading-mun/GameData/KerbalKonstructs/NewInstances/);
- the saves made again with this fix, which every run loads:
  [`statics-loading-save-again-kerbin.sfs.zip`](../../../../ksp-auto-tests/ground/statics/checking/loading/statics-loading-save-again-kerbin.sfs.zip),
  [`statics-loading-save-again-mun.sfs.zip`](../../../../ksp-auto-tests/ground/statics/checking/loading/statics-loading-save-again-mun.sfs.zip);
- saving them again (steps 2 and 3 of `_setup`):
  [`kerbin-save-again.txt`](../../../../ksp-auto-tests/ground/statics/checking/loading/kerbin-save-again.txt),
  [`kerbin-save-again.log.gz`](../../../../ksp-auto-tests/ground/statics/checking/loading/kerbin-save-again.log.gz),
  [`mun-save-again.txt`](../../../../ksp-auto-tests/ground/statics/checking/loading/mun-save-again.txt),
  [`mun-save-again.log.gz`](../../../../ksp-auto-tests/ground/statics/checking/loading/mun-save-again.log.gz);
- on stock: [`loads-stock.txt`](../../../../ksp-auto-tests/ground/statics/checking/loading/loads-stock.txt),
  [`loads-stock.log.gz`](../../../../ksp-auto-tests/ground/statics/checking/loading/loads-stock.log.gz);
- this fix as installed: [`loads-fix.txt`](../../../../ksp-auto-tests/ground/statics/checking/loading/loads-fix.txt),
  [`loads-fix.log.gz`](../../../../ksp-auto-tests/ground/statics/checking/loading/loads-fix.log.gz);
- on the Mun, stock: [`loads-kk-stock.txt`](../../../../ksp-auto-tests/ground/statics/checking/loading/loads-kk-stock.txt),
  [`loads-kk-stock.log.gz`](../../../../ksp-auto-tests/ground/statics/checking/loading/loads-kk-stock.log.gz);
- on the Mun, this fix as installed: [`loads-kk-fix.txt`](../../../../ksp-auto-tests/ground/statics/checking/loading/loads-kk-fix.txt),
  [`loads-kk-fix.log.gz`](../../../../ksp-auto-tests/ground/statics/checking/loading/loads-kk-fix.log.gz).
