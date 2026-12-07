# Parallax: loading a craft on its ground

Part of [No More Workarounds](../../../../../README.md#ground), [Terrain](../../README.md#non-regression-tests): one
non-regression test, on Parallax.

**Status: checked on Kerbin and Minmus, no problem — with Parallax installed, a craft loaded again and again comes
back as it does without Parallax.** Over six loads on each body, the ground under the capsule comes back within
0.024 mm with this mod, and the capsule within 0.077 mm, never rising by more than 0.045 mm as the flight loads;
without it, the ground moves by up to 155 mm, and the capsule pops up by up to 1.87 m. Gilly is left out: rocks of
Parallax grow where the capsule of its save stands.

[Parallax Continued](https://github.com/Gameslinx/Parallax-Continued) draws the terrain with shaders of its own, and
hangs its rocks and trees from the terrain quads this mod places
([what it does with the ground](what-it-does-with-the-ground.md)). If this mod placed them less well under Parallax, a
craft landed there would come back somewhere else at every load, as it does without this mod.

## The test

The protocol of [Checking the ground: loading the same save](../../checking/loading.md#the-protocol), with its
instruments and its saves, under Parallax: KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1,
[KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel),
[KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight) and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol; Parallax Continued with
its stock textures and what it requires, and [Deferred](https://github.com/LGhassen/Deferred), which Parallax
recommends, all at the latest version CKAN offered on the day of the runs: Parallax Continued 1.1.2 (its assembly
says 1.0.0 in `KSP.log`, whatever the release), Kopernicus release 257, Modular Flight Integrator 1.2.10.0,
KSPTextureLoader 1.0.47, KSPBurst 1.7.4.15, Deferred 1.3.5.0 and Shabby 0.4.2, as `KSP.log` gives them — and this mod,
or not.

The saves are those of the loading page, a capsule on a small flat fuel tank landed on bare ground, on Kerbin and
Minmus, each loaded six times; they were made without Parallax. Besides
*On rails*, *Settled* and *Moved*, Diag Landed Vessel reads *Highest*: how far above *On rails* the craft went before
it came to rest, which catches a craft that pops up and falls back as the flight loads.

## Without this mod

*Moved*, in millimetres:

| load | Kerbin | Minmus |
|---|---|---|
| 1 | +135.092 | +2.796 |
| 2 | +7.800 | -3.541 |
| 3 | -20.472 | -3.436 |
| 4 | +71.400 | +4.934 |
| 5 | +84.583 | +4.588 |
| 6 | +96.112 | +3.789 |

*On rails* and *Settled*, over the six loads, against the step of a float at that distance from the centre of the
body:

| series | loads | distance to the centre | float step there | spread of *On rails* | spread of *Settled* | in steps |
|---|---|---|---|---|---|---|
| Kerbin | 6 | 600.1 km | 62.5 mm | 0.000 mm | 155.564 mm | 2.49 |
| Minmus | 6 | 60.0 km | 3.91 mm | 0.000 mm | 8.474 mm | 2.17 |

*Difference*, in millimetres:

| load | Kerbin | Minmus |
|---|---|---|
| 1 | +132.632 | -6.092 |
| 2 | +5.422 | -12.411 |
| 3 | -22.715 | -12.339 |
| 4 | +69.186 | -3.942 |
| 5 | +82.257 | -4.299 |
| 6 | +93.904 | -5.115 |
| **lowest to highest** | **155.347** | **8.469** |
| *the same, for the height KSP computes* | *0.000* | *0.000* |

*Highest*, in millimetres:

| load | Kerbin | Minmus |
|---|---|---|
| 1 | +1,874.657 | +23.067 |
| 2 | +21.042 | +0.000 |
| 3 | +0.000 | +0.000 |
| 4 | +679.901 | +56.112 |
| 5 | +892.663 | +49.912 |
| 6 | +1,106.686 | +34.577 |
| **most** | **1874.657** | **56.112** |

As without Parallax, the ground comes back at another height at every load, by more than two steps of a float, and the
capsule with it. Where it comes back inside the capsule, the capsule pops up as the flight loads: by close to 1.9 m on
Kerbin at the first load.

## With this mod

The same saves, the same protocol; this mod is the only difference. KSP moved the craft itself at no load, and its
`KSP.log` has `[NMW/Terrain] Terrain fix installed`, then each of the two bodies `terrain placed in double precision`;
the safeguard, which leaves the terrain of a body as stock builds it when a correction is too large to be a rounding
error, never fired.

*Moved*, in millimetres:

| load | Kerbin | Minmus |
|---|---|---|
| 1 | +0.020 | -0.077 |
| 2 | +0.021 | -0.059 |
| 3 | +0.019 | -0.073 |
| 4 | +0.019 | -0.001 |
| 5 | +0.036 | -0.078 |
| 6 | +0.016 | -0.045 |

*On rails* and *Settled*:

| series | loads | distance to the centre | float step there | spread of *On rails* | spread of *Settled* | in steps |
|---|---|---|---|---|---|---|
| Kerbin | 6 | 600.1 km | 62.5 mm | 0.000 mm | 0.020 mm | 0.00 |
| Minmus | 6 | 60.0 km | 3.91 mm | 0.000 mm | 0.077 mm | 0.02 |

*Difference*, in millimetres:

| load | Kerbin | Minmus |
|---|---|---|
| 1 | -2.184 | -8.958 |
| 2 | -2.186 | -8.933 |
| 3 | -2.186 | -8.950 |
| 4 | -2.186 | -8.945 |
| 5 | -2.184 | -8.947 |
| 6 | -2.184 | -8.935 |
| **lowest to highest** | **0.003** | **0.024** |
| *the same, for the height KSP computes* | *0.000* | *0.000* |

*Highest*, in millimetres:

| load | Kerbin | Minmus |
|---|---|---|
| 1 | +0.024 | +0.000 |
| 2 | +0.024 | +0.000 |
| 3 | +0.021 | +0.000 |
| 4 | +0.020 | +0.008 |
| 5 | +0.045 | +0.000 |
| 6 | +0.019 | +0.000 |
| **most** | **0.045** | **0.008** |

The ground comes back within 0.024 mm, the capsule comes to rest within 0.077 mm, and it never rises by more than
0.045 mm as the flight loads: the same as without Parallax
([Checking the ground: loading the same save](../../checking/loading.md#what-the-measurements-say)). What is left of
*Difference* is the same geometry as without Parallax: −2.2 mm on Kerbin, −8.9 on Minmus.

## Gilly: its rocks grow where the capsule stands

The save of Gilly of the loading page was made on bare ground, without Parallax. With Parallax, two groups of its
rocks grow right there, around the tank. In the first runs of this test, on Parallax 1.0.5 (2026-10-18), the capsule
went off rails inside them at every load and was thrown off; on Gilly, nothing holds it back: *Moved* from +105.9 to
+112.4 m without this mod, and from +108.1 to +112.2 m with it. The test reads nothing there, without this mod as with
it, and Gilly is no longer played.

![The capsule on Gilly, the game paused right after a load, with KSP Diag - Colliders outlining the colliders of two groups of rocks around the tank](../../imgs/non-regression/parallax/loading-a-craft-on-its-ground/gilly-rocks.jpg)

*The save of Gilly loaded under Parallax 1.0.5, without this mod, the game paused right after the load, with
[KSP Diag - Colliders](https://github.com/lhervier/KSP-Diag-Colliders) installed.*

The Mun has a page of its own, in progress: [loading a craft on the Mun](../../work-in-progress/parallax/loading-a-craft-on-the-mun.md).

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
| The install: under Parallax, without this mod or with it | `loading-a-craft-on-its-ground` | `python setup.py --install parallax-stock` (or `parallax-fix`) |
| The protocol, on the same install | `loading-a-craft-on-its-ground` | `python run.py --install parallax-stock --log loads-parallax-stock.log.gz > loads-parallax-stock.txt` |

`run.py` prints a raw log: one section per load, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables of this page, and `validate.py --install parallax-stock` (or `parallax-fix`)
checks what this page says of them, one PASS or FAIL per claim: that Parallax and Kopernicus ran; without this mod,
that the ground spreads over more than a tenth of a float step on every body; with it, that the ground stays within
0.1 mm, the craft within a tenth of a float step, that it never rises by more than 1 mm, and that this mod placed the
terrain of both bodies without its safeguard firing. Each script tells how to run it.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/terrain/non-regression/parallax/loading-a-craft-on-its-ground/`](../../../../../ksp-auto-tests/ground/terrain/non-regression/parallax/loading-a-craft-on-its-ground/):

- the saves: [`terrain-loading-a-craft-on-its-ground-kerbin.sfs.zip`](../../../../../ksp-auto-tests/ground/terrain/non-regression/parallax/loading-a-craft-on-its-ground/terrain-loading-a-craft-on-its-ground-kerbin.sfs.zip),
  [`-minmus`](../../../../../ksp-auto-tests/ground/terrain/non-regression/parallax/loading-a-craft-on-its-ground/terrain-loading-a-craft-on-its-ground-minmus.sfs.zip);
- without this mod: [`loads-parallax-stock.txt`](../../../../../ksp-auto-tests/ground/terrain/non-regression/parallax/loading-a-craft-on-its-ground/loads-parallax-stock.txt),
  [`loads-parallax-stock.log.gz`](../../../../../ksp-auto-tests/ground/terrain/non-regression/parallax/loading-a-craft-on-its-ground/loads-parallax-stock.log.gz);
- this mod as installed: [`loads-parallax-fix.txt`](../../../../../ksp-auto-tests/ground/terrain/non-regression/parallax/loading-a-craft-on-its-ground/loads-parallax-fix.txt),
  [`loads-parallax-fix.log.gz`](../../../../../ksp-auto-tests/ground/terrain/non-regression/parallax/loading-a-craft-on-its-ground/loads-parallax-fix.log.gz).
