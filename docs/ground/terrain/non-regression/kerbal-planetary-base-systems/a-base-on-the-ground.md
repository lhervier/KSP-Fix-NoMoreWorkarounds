# Kerbal Planetary Base Systems: a base on the ground

Part of [No More Workarounds](../../../../../README.md#ground), [Terrain](../../README.md#non-regression-tests): one
non-regression test, on Kerbal Planetary Base Systems.

**Status: checked on Kerbin, and read in the source — a base stands on the ground as a stock craft does,
and this mod keeps it in place.**
[Kerbal Planetary Base Systems](https://github.com/n116-software/KerbalPlanetaryBaseSystems), one of the
most popular part mods, adds parts to build bases on the ground, the very thing this mod places: checking
it is only logical. Its plugin never reads or moves the ground, a static or a scatter holder, and its parts
reach the ground through stock modules only: its legs, its landing gear and its drills work on the ground
this mod places as stock parts do. A base of its parts, loaded six times on a slope of Kerbin, comes back
with the ground under it within 0.008 mm with this mod, itself within 0.459 mm, never rising by more than
0.364 mm as the flight loads. Without this mod, the ground moves by 120 mm and the base pops up by up to 237 mm.

## What its plugin does

Read in the source of Kerbal Planetary Base Systems 1.6.16 (`Sources/PlanetarySurfaceStructures`).

Its plugin has no Harmony patch, casts no ray, and reads or writes no position. Its part modules:

- **switch parts of a model on and off**: `PlanetaryModule` (a module deployed or packed),
  `ModuleKPBSModelSwitch` (a variant), `ModuleKPBSMeshToggle` (a mesh shown or hidden),
  `ModuleKPBSCorridorNodes` (a corridor where another part is attached). The colliders of a switched
  model go with it, inside the part, which this mod does not touch;
- **run the game logic** of a base: converters, greenhouse, nuclear storage, lights, the editor filter,
  the upgrade of old saves.

It never looks up a terrain sphere, a `PQSCity`, a `PQSCity2` or a scatter holder: neither the statics fix
nor the scatter fix moves anything it looks for.

It also ships two small plugins whose source is not in its repository: Community Category Kit, which adds
its category to the editor's part list, and KSPModFileLocalizer, which translates its files. Neither names
anything of the terrain, of physics or of a craft.

## Its parts on the ground

What touches the ground is configured in its part files, with stock modules:

- **its legs**, the K&K "Bigfoot" and K&K "Little Bigfoot" landing legs, are stock wheels of type `LEG`
  (`ModuleWheelBase`, `ModuleWheelSuspension`), and **its K&K Attachable Landing Gear** a stock motorized
  wheel;
- **its drills**, the K&K Inline Drill and, with a life support mod, the K&K Inline Water Drill, are stock
  harvesters (`ModuleResourceHarvester`, `ModuleAsteroidDrill`). A stock harvester checks that it touches
  the ground with a ray from its impact transform, 5 m long on these drills (KSP 1.12.5):

```csharp
// ModuleResourceHarvester.CheckForImpact
Ray ray = new Ray(position, impactTransformCache.forward);
return Physics.Raycast(ray, out impactHitInfo, ImpactRange, layerMask);
```

That ray hits the collider of the terrain quad, the one this mod places, as it does for a stock drill. A
base of Kerbal Planetary Base Systems stands, rolls and drills on the ground as any stock craft does, and
what this mod changes for it is what it changes for any craft: see the checks of
[the ground](../../README.md), and a base measured below.

## The test

The protocol of [Checking the ground: loading the same save](../../checking/loading.md#the-protocol), with its
instruments, on a base rather than a capsule. KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1,
[KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel),
[KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight) and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol; Kerbal Planetary Base
Systems and what it requires, Community Category Kit and Community Resource Pack, at the latest version CKAN offered on
the day of the runs, as `KSP.log` gives it: Kerbal Planetary Base Systems 1.6.16 — and this mod, or not.

**The base**: 28 parts — a central hub, habitats, a greenhouse, a centrifuge, cupolas, airlocks and a drill — built
in the SPH and set down by hand on a slope of about 7° on Kerbin, west of the KSC, where the ground is not flat on
purpose. Its ten legs are retracted: it rests on its hulls. Besides *On rails*, *Settled* and *Moved*, Diag Landed
Vessel reads *Highest*: how far above *On rails* the base went before it came to rest, which catches a base that
pops up and falls back as the flight loads.

**Two saves.** The base was first saved on stock, without this mod:
[`terrain-a-base-on-the-ground-kerbin`](../../../../../ksp-auto-tests/ground/terrain/non-regression/kerbal-planetary-base-systems/a-base-on-the-ground/terrain-a-base-on-the-ground-kerbin.sfs.zip), *landed*,
throttle closed, SAS on, as [the saves of the loading page](../../checking/loading.md#the-saves). That save is the
starting point, but it is not the one loaded six times: it was made on the ground of stock, and this mod puts the
ground elsewhere by a fraction of a float step. Loaded with this mod, the base lies 35 mm inside it, and the physics
engine throws it 48 to 51 mm up at every load before it settles, as any save made without this mod does once
([Existing saves](../../../../common/existing-saves.md)). So it is first **saved again with this mod**: loaded once
with Kerbal Planetary Base Systems and this mod, left until it lies still, and saved as
[`terrain-a-base-on-the-ground-save-again-kerbin`](../../../../../ksp-auto-tests/ground/terrain/non-regression/kerbal-planetary-base-systems/a-base-on-the-ground/terrain-a-base-on-the-ground-save-again-kerbin.sfs.zip).
That load moved the base 34.8 mm up, after it rose to 47.9 mm; KSP did not move it itself. **The second save is the
one this page loads, without this mod and with it.** It also holds the empty nodes this mod adds to each part;
without this mod, KSP ignores them.

## Without this mod

*Moved*, in millimetres:

| load | Kerbin |
|---|---|
| 1 | -7.947 |
| 2 | +57.975 |
| 3 | +2.124 |
| 4 | +58.349 |
| 5 | -9.321 |
| 6 | -55.904 |

*On rails* and *Settled*, over the six loads, against the step of a float at that distance from the centre of
Kerbin:

| series | loads | distance to the centre | float step there | spread of *On rails* | spread of *Settled* | in steps |
|---|---|---|---|---|---|---|
| Kerbin | 6 | 600.5 km | 62.5 mm | 0.000 mm | 114.252 mm | 1.83 |

*Difference*, in millimetres:

| load | Kerbin |
|---|---|
| 1 | +894.442 |
| 2 | +966.463 |
| 3 | +904.653 |
| 4 | +965.720 |
| 5 | +892.852 |
| 6 | +846.331 |
| **lowest to highest** | **120.132** |
| *the same, for the height KSP computes* | *6.201* |

*Highest*, in millimetres:

| load | Kerbin |
|---|---|
| 1 | +0.000 |
| 2 | +236.617 |
| 3 | +4.914 |
| 4 | +234.311 |
| 5 | +0.000 |
| 6 | +0.000 |
| **most** | **236.617** |

As under a capsule, the ground comes back at another height at every load, by 1.9 steps of a float, and the base
with it; where it comes back inside the base, the base pops up as the flight loads, by close to a quarter of a metre.
Each jump also leaves it a little elsewhere on the slope, so that the height KSP computes for the ground under it
moves too, by 6.2 mm. *Difference* stays near +0.9 m, as with this mod: there, on that slope, the collision surface
lies that much above the height KSP computes, which this mod does not change.

## With this mod

The same save, the same protocol; this mod is the only difference. The `KSP.log` has
`[NMW/Terrain] Terrain fix installed`, then `Kerbin: terrain placed in double precision`; the safeguard, which leaves
the terrain of a body as stock builds it when a correction is too large to be a rounding error, never fired. KSP
moved the base itself at no load. *Moved*, in millimetres:

| load | Kerbin |
|---|---|
| 1 | -0.012 |
| 2 | +0.195 |
| 3 | +0.047 |
| 4 | -0.265 |
| 5 | -0.011 |
| 6 | -0.066 |

*On rails* and *Settled*:

| series | loads | distance to the centre | float step there | spread of *On rails* | spread of *Settled* | in steps |
|---|---|---|---|---|---|---|
| Kerbin | 6 | 600.5 km | 62.5 mm | 0.000 mm | 0.459 mm | 0.01 |

*Difference*, in millimetres:

| load | Kerbin |
|---|---|
| 1 | +902.062 |
| 2 | +902.065 |
| 3 | +902.068 |
| 4 | +902.064 |
| 5 | +902.060 |
| 6 | +902.063 |
| **lowest to highest** | **0.008** |
| *the same, for the height KSP computes* | *0.017* |

*Highest*, in millimetres:

| load | Kerbin |
|---|---|
| 1 | +0.000 |
| 2 | +0.364 |
| 3 | +0.155 |
| 4 | +0.000 |
| 5 | +0.020 |
| 6 | +0.000 |
| **most** | **0.364** |

The ground comes back within 0.008 mm, the base comes to rest within 0.459 mm, a hundredth of a float step, and it
never rises by more than 0.364 mm as the flight loads: a base of 28 parts on its hulls, on a slope, settles a little
more loosely than a capsule on a flat tank (0.039 mm on the loading page), but it does not jump.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods, those of other authors at the latest version it
offers on the day of the run, which `extract.py` reads in `KSP.log`. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock install,
kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/terrain/automation/`](../../../../../ksp-auto-tests/ground/terrain/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `terrain`, and the save made on stock put into it | `_setup` | `python setup.py --step 1` |
| The base saved again with this mod, Kerbal Planetary Base Systems installed | `_setup` | `python setup.py --step 2` |
| The install: Kerbal Planetary Base Systems, without this mod or with it | `a-base-on-the-ground` | `python setup.py --install kpbs-stock` (or `kpbs-fix`) |
| Loading the same save, on the same install | `a-base-on-the-ground` | `python run.py --install kpbs-stock --log loads-kpbs-stock.log.gz > loads-kpbs-stock.txt` |

Step 2 of `_setup` installs Kerbal Planetary Base Systems and this mod, loads the save made on stock, waits until the
base lies still, records both instruments and saves the game; it checks what it made, one PASS or FAIL per claim:
this mod and Kerbal Planetary Base Systems loaded, the base at rest, moved by less than 100 mm (following the ground,
not thrown), KSP not moving it itself, and the save holding it landed with its 28 parts. The save it makes differs
from the one published by a fraction of a millimetre: where the base comes to rest varies a little from one load to
the next.

`run.py` prints a raw log: one section per load, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables of this page, and `validate.py --install kpbs-stock` (or `kpbs-fix`) checks
what this page says of them, one PASS or FAIL per claim: that Kerbal Planetary Base Systems ran, that every load is
recorded, the base at rest and handed back where KSP held it; without this mod, that the ground spreads over more
than a tenth of a float step; with it, that the ground stays within 0.1 mm and the base within a tenth of a float
step, that it never rises by more than 1 mm as the flight loads, that KSP never moves it itself, and that this mod
placed the terrain of Kerbin without its safeguard firing. Each script tells how to run it. Step 2 takes about two
minutes, each run about three and a half; do not let the computer go to sleep meanwhile.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/terrain/non-regression/kerbal-planetary-base-systems/a-base-on-the-ground/`](../../../../../ksp-auto-tests/ground/terrain/non-regression/kerbal-planetary-base-systems/a-base-on-the-ground/):

- the saves: [`terrain-a-base-on-the-ground-kerbin.sfs.zip`](../../../../../ksp-auto-tests/ground/terrain/non-regression/kerbal-planetary-base-systems/a-base-on-the-ground/terrain-a-base-on-the-ground-kerbin.sfs.zip),
  made on stock, and [`terrain-a-base-on-the-ground-save-again-kerbin.sfs.zip`](../../../../../ksp-auto-tests/ground/terrain/non-regression/kerbal-planetary-base-systems/a-base-on-the-ground/terrain-a-base-on-the-ground-save-again-kerbin.sfs.zip),
  saved again with this mod, which the runs load;
- saving it again: [`base-save-again.txt`](../../../../../ksp-auto-tests/ground/terrain/non-regression/kerbal-planetary-base-systems/a-base-on-the-ground/base-save-again.txt),
  [`base-save-again.log.gz`](../../../../../ksp-auto-tests/ground/terrain/non-regression/kerbal-planetary-base-systems/a-base-on-the-ground/base-save-again.log.gz);
- without this mod: [`loads-kpbs-stock.txt`](../../../../../ksp-auto-tests/ground/terrain/non-regression/kerbal-planetary-base-systems/a-base-on-the-ground/loads-kpbs-stock.txt),
  [`loads-kpbs-stock.log.gz`](../../../../../ksp-auto-tests/ground/terrain/non-regression/kerbal-planetary-base-systems/a-base-on-the-ground/loads-kpbs-stock.log.gz);
- this mod as installed: [`loads-kpbs-fix.txt`](../../../../../ksp-auto-tests/ground/terrain/non-regression/kerbal-planetary-base-systems/a-base-on-the-ground/loads-kpbs-fix.txt),
  [`loads-kpbs-fix.log.gz`](../../../../../ksp-auto-tests/ground/terrain/non-regression/kerbal-planetary-base-systems/a-base-on-the-ground/loads-kpbs-fix.log.gz).
