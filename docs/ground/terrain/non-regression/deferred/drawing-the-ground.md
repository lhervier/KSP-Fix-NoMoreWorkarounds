# Deferred: drawing the ground

Part of [No More Workarounds](../../../../../README.md#ground), [Terrain](../../README.md#non-regression-tests): one
non-regression test, on Deferred.

**Status: checked, no problem — with Deferred, the craft and the ground come back as they do without it.** Over six
loads on each of four bodies, the ground under the capsule comes back within 0.017 mm with this mod, and the capsule
within 0.039 mm, never rising by more than 0.035 mm as the flight loads; after six trips out of range and back, the
parked craft comes back within 0.008 mm. Without this mod, under Deferred as without it, the ground moves by up to
90 mm and the capsule pops up by up to 483 mm.

[Deferred](https://github.com/LGhassen/Deferred) replaces the way KSP draws everything, the terrain included, and it
is the mod that broke KSP Community Fixes' own `PQSOnlyStartOnce`: terrain stopped loading for some players, and that
patch has been disabled by default since. So anything touching the terrain spheres gets checked against it.

## What Deferred and Shabby touch

Read in the source of Deferred 1.3.5 and of [Shabby](https://github.com/KSPModdingLibs/Shabby) 0.4.2,
which Deferred requires.

**Deferred has no Harmony patch.** It turns the cameras to deferred shading, gives the stock materials
shaders that have a deferred pass, and adds its own passes to the cameras. What of it comes near the
terrain:

- **its terrain shaders** take the place of the stock `PQS` shaders. They compute the texturing from the
  world position of each vertex and the floating origin offset, as the stock ones do, and the normals from
  the renderer's matrices. They draw a quad wherever it is: one placed by stock and one placed by this mod
  are the same to them;
- **the fade of the terrain** into the distant view of the planet, `DeferredPQSFade`, reads the opacity
  KSP sets on the surface material of the terrain sphere, and composes the image. No position is read;
- **`KSCModelNormalsFixer`** recomputes the normals of the ground meshes of the KSC facilities and of the
  Island Airfield. It runs once, at the main menu, on the shared meshes. This fix only moves statics in
  flight, and never touches a mesh;
- **its reflection probe for the KSC** only exists in the space centre scene, where the statics fix of
  this mod does nothing.

**Shabby** patches how part icons and part models get their materials (`PartLoader.SetPartIconMaterials`,
`PartLoader.CompileModel`, and KSP Community Fixes' own icon shader lookup), and turns the calls to
`Shader.Find` in the mods' assemblies into a lookup of its own. Nothing of the terrain, nor of the statics.

Neither of them patches any of the methods this mod patches.

**Why `PQSOnlyStartOnce` is not the same case.** That patch removes the second call to
`PSystemSetup.SetPQSActive()` in `FlightDriver.setStartupNewVessel`: it changes when the terrain spheres
are activated on a launch. This fix changes nothing of that order. It changes where a quad and a static
are placed, and Deferred only sees that through the positions it draws.

## The test

Two protocols, with their instruments and their saves:
[Checking the ground: loading the same save](../../checking/loading.md#the-protocol) and
[Checking the culprit: coming back to a craft left parked](../../checking/approach.md#the-protocol). KSP 1.12.5 with
Harmony, ModuleManager, KSP Community Fixes 1.41.1,
[KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel),
[KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight) and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocols; Deferred and what it
requires, at the latest version CKAN offered on the day of the runs, as `KSP.log` gives it: Deferred 1.3.5.0 and Shabby
0.4.2 — and this mod, or not.

**Loading the same save**: the saves of the loading page, a capsule on a small flat fuel tank landed on bare ground,
on Kerbin, the Mun, Minmus and Gilly, each loaded six times. Besides *On rails*, *Settled* and *Moved*, Diag Landed
Vessel reads *Highest*: how far above *On rails* the craft went before it came to rest, which catches a craft that
pops up and falls back as the flight loads.

**Coming back to a craft left parked**: the save of the approach page, a capsule parked on the grass west of the KSC
and a rover 26 m from it, loaded once; six round trips of the rover to 2.6 km south of the capsule and back, in a
single flight.

## Without this mod

### Loading the same save

*Moved*, in millimetres:

| load | Kerbin | Mun | Minmus | Gilly |
|---|---|---|---|---|
| 1 | +27.802 | +8.808 | +0.301 | -0.120 |
| 2 | +17.967 | +14.219 | +1.365 | +0.095 |
| 3 | +20.951 | +27.531 | +0.654 | -0.723 |
| 4 | +57.287 | +26.750 | +1.152 | +1.563 |
| 5 | -11.163 | +3.971 | -0.365 | +1.172 |
| 6 | -32.274 | -2.062 | +0.648 | -0.623 |

*On rails* and *Settled*, over the six loads, against the step of a float at that distance from the centre of the
body:

| series | loads | distance to the centre | float step there | spread of *On rails* | spread of *Settled* | in steps |
|---|---|---|---|---|---|---|
| Kerbin | 6 | 600.1 km | 62.5 mm | 0.000 mm | 89.561 mm | 1.43 |
| Mun | 6 | 202.1 km | 15.6 mm | 0.000 mm | 29.593 mm | 1.89 |
| Minmus | 6 | 60.0 km | 3.91 mm | 0.000 mm | 1.730 mm | 0.44 |
| Gilly | 6 | 17.6 km | 1.95 mm | 0.001 mm | 2.286 mm | 1.17 |

*Difference*, in millimetres:

| load | Kerbin | Mun | Minmus | Gilly |
|---|---|---|---|---|
| 1 | +25.599 | -32.403 | -8.593 | +7.090 |
| 2 | +15.749 | -26.577 | -7.530 | +7.295 |
| 3 | +18.761 | -14.091 | -8.226 | +6.506 |
| 4 | +55.071 | -14.903 | -7.738 | +8.752 |
| 5 | -13.395 | -37.003 | -9.252 | +8.345 |
| 6 | -34.554 | -43.046 | -8.235 | +6.594 |
| **lowest to highest** | **89.625** | **28.955** | **1.723** | **2.246** |
| *the same, for the height KSP computes* | *0.000* | *0.884* | *0.000* | *0.013* |

*Highest*, in millimetres:

| load | Kerbin | Mun | Minmus | Gilly |
|---|---|---|---|---|
| 1 | +156.581 | +68.653 | +0.618 | +0.000 |
| 2 | +80.183 | +151.515 | +7.425 | +0.718 |
| 3 | +102.073 | +429.382 | +2.416 | +0.000 |
| 4 | +482.805 | +407.417 | +5.747 | +18.594 |
| 5 | +0.000 | +20.102 | +0.000 | +13.261 |
| 6 | +0.000 | +0.000 | +2.396 | +0.000 |
| **most** | **482.805** | **429.382** | **7.425** | **18.594** |

As without Deferred, the ground comes back at another height at every load, by 0.4 to 1.9 steps of a float, and the
capsule with it; where it comes back inside the capsule, the capsule pops up as the flight loads, by close to half a
metre on Kerbin and on the Mun.

### Coming back to a craft left parked

The craft, *Moved* once physics has taken it over again, in millimetres:

| round trip | *Moved*, back in physics |
|---|---|
| start: the save loaded | +42.534 |
| 1 | -36.680 |
| 2 | +57.018 |
| 3 | -43.887 |
| 4 | +26.791 |
| 5 | +0.559 |
| 6 | -31.410 |

The ground under it, *Difference*, in millimetres:

| round trip | line 2, before | line 4, back in range | line 5, settled | across the round trip |
|---|---|---|---|---|
| 1 | -1.658 | -38.311 | -38.311 | **-36.653** |
| 2 | -38.311 | +18.698 | +18.663 | **+56.975** |
| 3 | +18.663 | -25.175 | -25.175 | **-43.838** |
| 4 | -25.175 | +1.596 | +1.593 | **+26.768** |
| 5 | +1.593 | +2.192 | +2.185 | **+0.592** |
| 6 | +2.185 | -29.233 | -29.244 | **-31.429** |

Over the series:

| what | spread |
|---|---|
| distance to the centre | 600.1 km |
| float step there | 62.5 mm |
| *On rails*, from line 2 to line 4, at most | 0.001 mm |
| *Settled*, at the start and after each round trip | 57.018 mm |
| *Difference*, the same | 56.975 mm |
| *Difference*, from line 4 to line 5, at most | 0.034 mm |
| the height KSP computes, every line read | 0.000 mm |

The first line is not a round trip: it is the scene opening, the craft handed back by the save. As without Deferred,
the game holds the craft where it was while it is away, to a thousandth of a millimetre, and the ground under it comes
back somewhere else after every round trip, and the craft with it: from 0.6 to 57.0 mm, upwards as often as
downwards. It has moved before the craft comes back: from line 4, the craft still packed, to line 5, the ground moves
by 0.034 mm at most.

## With this mod

The same saves, the same protocols; this mod is the only difference. In both sessions, the `KSP.log` has
`[NMW/Terrain] Terrain fix installed`, then each body loaded `terrain placed in double precision`: the four bodies of
the loading protocol, Kerbin for the round trips. The safeguard, which leaves the terrain of a body as stock builds it
when a correction is too large to be a rounding error, never fired.

### Loading the same save

KSP moved the craft itself at no load. *Moved*, in millimetres:

| load | Kerbin | Mun | Minmus | Gilly |
|---|---|---|---|---|
| 1 | +0.031 | -0.000 | -0.038 | -0.008 |
| 2 | +0.025 | -0.032 | -0.035 | -0.029 |
| 3 | +0.024 | -0.034 | -0.050 | -0.018 |
| 4 | +0.028 | -0.028 | -0.068 | -0.015 |
| 5 | +0.019 | -0.022 | -0.034 | -0.021 |
| 6 | +0.022 | -0.040 | -0.039 | -0.026 |

*On rails* and *Settled*:

| series | loads | distance to the centre | float step there | spread of *On rails* | spread of *Settled* | in steps |
|---|---|---|---|---|---|---|
| Kerbin | 6 | 600.1 km | 62.5 mm | 0.000 mm | 0.012 mm | 0.00 |
| Mun | 6 | 202.1 km | 15.6 mm | 0.000 mm | 0.039 mm | 0.00 |
| Minmus | 6 | 60.0 km | 3.91 mm | 0.000 mm | 0.034 mm | 0.01 |
| Gilly | 6 | 17.6 km | 1.95 mm | 0.003 mm | 0.024 mm | 0.01 |

*Difference*, in millimetres:

| load | Kerbin | Mun | Minmus | Gilly |
|---|---|---|---|---|
| 1 | -2.184 | -40.963 | -8.943 | +7.179 |
| 2 | -2.186 | -40.973 | -8.956 | +7.183 |
| 3 | -2.185 | -40.976 | -8.946 | +7.184 |
| 4 | -2.183 | -40.970 | -8.947 | +7.181 |
| 5 | -2.185 | -40.967 | -8.939 | +7.181 |
| 6 | -2.185 | -40.967 | -8.949 | +7.182 |
| **lowest to highest** | **0.003** | **0.013** | **0.017** | **0.005** |
| *the same, for the height KSP computes* | *0.000* | *0.001* | *0.000* | *0.000* |

*Highest*, in millimetres:

| load | Kerbin | Mun | Minmus | Gilly |
|---|---|---|---|---|
| 1 | +0.035 | +0.000 | +0.000 | +0.001 |
| 2 | +0.031 | +0.000 | +0.000 | +0.003 |
| 3 | +0.024 | +0.000 | +0.000 | +0.000 |
| 4 | +0.030 | +0.000 | +0.000 | +0.005 |
| 5 | +0.025 | +0.000 | +0.000 | +0.009 |
| 6 | +0.023 | +0.000 | +0.000 | +0.000 |
| **most** | **0.035** | **0.000** | **0.000** | **0.009** |

The ground comes back within 0.017 mm, the capsule comes to rest within 0.039 mm, and it never rises by more than
0.035 mm as the flight loads: the same as without Deferred
([Checking the ground: loading the same save](../../checking/loading.md#what-the-measurements-say)), with the same
*Difference* left on every world: −2.2 mm on Kerbin, −41.0 on the Mun, −8.9 on Minmus, +7.2 on Gilly.

### Coming back to a craft left parked

| round trip | *Moved*, back in physics |
|---|---|
| start: the save loaded | +42.541 |
| 1 | +0.000 |
| 2 | +0.000 |
| 3 | +0.000 |
| 4 | +0.002 |
| 5 | +0.005 |
| 6 | +0.004 |

| round trip | line 2, before | line 4, back in range | line 5, settled | across the round trip |
|---|---|---|---|---|
| 1 | -1.610 | -1.610 | -1.610 | **-0.000** |
| 2 | -1.610 | -1.615 | -1.615 | **-0.004** |
| 3 | -1.615 | -1.609 | -1.609 | **+0.006** |
| 4 | -1.609 | -1.613 | -1.608 | **+0.001** |
| 5 | -1.613 | -1.614 | -1.613 | **-0.000** |
| 6 | -1.613 | -1.608 | -1.607 | **+0.006** |

| what | spread |
|---|---|
| distance to the centre | 600.1 km |
| float step there | 62.5 mm |
| *On rails*, from line 2 to line 4, at most | 0.001 mm |
| *Settled*, at the start and after each round trip | 0.008 mm |
| *Difference*, the same | 0.007 mm |
| *Difference*, from line 4 to line 5, at most | 0.004 mm |
| the height KSP computes, every line read | 0.000 mm |

The save was made without this mod: at its first load, the craft settles once onto the ground as this mod builds it,
42.5 mm away ([existing saves](../../../../common/existing-saves.md)), as on the approach page. From then on, it comes
back after every round trip within 0.008 mm, and the ground under it within 0.007 mm: the same as without Deferred
([Checking the culprit: coming back to a craft left parked](../../checking/approach.md#this-mod-as-installed)).

## Played by a script

The protocols are played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods, those of other authors at the latest version it
offers on the day of the run, which `extract.py` reads in `KSP.log`. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock install,
kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/terrain/automation/`](../../../../../ksp-auto-tests/ground/terrain/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `terrain`, and the saves put into it | `_setup` | `python setup.py` |
| The install: Deferred, without this mod or with it | `drawing-the-ground-loading` | `python setup.py --install deferred-stock` (or `deferred-fix`) |
| Loading the same save, on the same install | `drawing-the-ground-loading` | `python run.py --install deferred-stock --log loads-deferred-stock.log.gz > loads-deferred-stock.txt` |
| The install, the same | `drawing-the-ground-approach` | `python setup.py --install deferred-stock` (or `deferred-fix`) |
| Coming back to a craft left parked, on the same install | `drawing-the-ground-approach` | `python run.py --install deferred-stock --log trips-deferred-stock.log.gz > trips-deferred-stock.txt` |

The approach `run.py` turns on the cheat *Infinite Electricity* first, for the rover; it changes nothing on the parked
craft. Each `run.py` prints a raw log: one section per load or per line of the protocol, one line per reading of the
game. From it and the `KSP.log` of the session, `extract.py` writes the tables of this page, and `validate.py --install
deferred-stock` (or `deferred-fix`) checks what this page says of them, one PASS or FAIL per claim: that Deferred ran,
that every load or line is recorded where the protocol puts it and the craft handed back where KSP held it; without this
mod, that the ground spreads over more than a tenth of a float step; with it, that the ground stays within 0.1 mm and
the craft within a tenth of a float step, that it never rises by more than 1 mm as the flight loads, and that this mod
placed the terrain of each body without its safeguard firing. Each script tells how to run it. Loading takes about ten
minutes, the round trips about fifty-five; do not let the computer go to sleep meanwhile.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/terrain/non-regression/deferred/drawing-the-ground/`](../../../../../ksp-auto-tests/ground/terrain/non-regression/deferred/drawing-the-ground/):

- the saves: [`terrain-drawing-the-ground-kerbin.sfs.zip`](../../../../../ksp-auto-tests/ground/terrain/non-regression/deferred/drawing-the-ground/terrain-drawing-the-ground-kerbin.sfs.zip),
  [`-mun`](../../../../../ksp-auto-tests/ground/terrain/non-regression/deferred/drawing-the-ground/terrain-drawing-the-ground-mun.sfs.zip),
  [`-minmus`](../../../../../ksp-auto-tests/ground/terrain/non-regression/deferred/drawing-the-ground/terrain-drawing-the-ground-minmus.sfs.zip),
  [`-gilly`](../../../../../ksp-auto-tests/ground/terrain/non-regression/deferred/drawing-the-ground/terrain-drawing-the-ground-gilly.sfs.zip),
  [`-approach`](../../../../../ksp-auto-tests/ground/terrain/non-regression/deferred/drawing-the-ground/terrain-drawing-the-ground-approach.sfs.zip);
- without this mod: [`loads-deferred-stock.txt`](../../../../../ksp-auto-tests/ground/terrain/non-regression/deferred/drawing-the-ground/loads-deferred-stock.txt),
  [`loads-deferred-stock.log.gz`](../../../../../ksp-auto-tests/ground/terrain/non-regression/deferred/drawing-the-ground/loads-deferred-stock.log.gz),
  [`trips-deferred-stock.txt`](../../../../../ksp-auto-tests/ground/terrain/non-regression/deferred/drawing-the-ground/trips-deferred-stock.txt),
  [`trips-deferred-stock.log.gz`](../../../../../ksp-auto-tests/ground/terrain/non-regression/deferred/drawing-the-ground/trips-deferred-stock.log.gz);
- this mod as installed: [`loads-deferred-fix.txt`](../../../../../ksp-auto-tests/ground/terrain/non-regression/deferred/drawing-the-ground/loads-deferred-fix.txt),
  [`loads-deferred-fix.log.gz`](../../../../../ksp-auto-tests/ground/terrain/non-regression/deferred/drawing-the-ground/loads-deferred-fix.log.gz),
  [`trips-deferred-fix.txt`](../../../../../ksp-auto-tests/ground/terrain/non-regression/deferred/drawing-the-ground/trips-deferred-fix.txt),
  [`trips-deferred-fix.log.gz`](../../../../../ksp-auto-tests/ground/terrain/non-regression/deferred/drawing-the-ground/trips-deferred-fix.log.gz).
