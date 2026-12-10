# The runs: Scatter

Part of [No More Workarounds](../../../README.md#ground), [Ground](../../../docs/ground/README.md),
[Scatter](../../../docs/ground/scatter/README.md): the saves, the scripts and the `KSP.log` of every session
([filtered](../../common/ground/README.md)), without this fix and with it. The scripts are in
[`automation/`](automation).

## Loading the same save

[Checking the scatter: loading the same save](../../../docs/ground/scatter/checking/loading.md), played by the scripts
of [`automation/`](automation), on the model of every page "played by a script": `automation/_setup/setup.py` makes
the game `scatter` and puts the saves into it, `automation/loading/` holds `setup.py`, `run.py`, `extract.py` and
`validate.py`, and `scatter.py` what the pages share. Two installs: `stock` and `fix` (`automation/mods-stock.txt`,
`mods-fix.txt`), with KSP Diag - Scatter. The page tells how to run them.

[KSP Diag - Scatter](https://github.com/lhervier/KSP-Diag-Scatter) lists the objects of scatter nearest to the
craft, each read at its root point, where the origin of its model is drawn; `run.py` pins the nearest and records
its line, which goes into the raw log as the tool returns it. `KSP.log` is only read for what this mod writes and for
the versions. What the root point is, is in
[the instrument's page](https://github.com/lhervier/KSP-Diag-Scatter/blob/main/docs/what-it-measures.md#the-root-point-of-an-object).

In [`checking/loading/`](checking/loading):

- the saves made by hand: [`scatter-loading-kerbin.sfs.zip`](checking/loading/scatter-loading-kerbin.sfs.zip), a
  single Mk1 command pod landed on Kerbin, about 8 km north-west of the KSC, where the scatter is grass and trees;
  [`scatter-loading-mun.sfs.zip`](checking/loading/scatter-loading-mun.sfs.zip), the same on the Mun, where it is
  rocks;
- the runs, a raw log and a `KSP.log` per install: `loads-stock`, `loads-fix` (`.txt`, `.log.gz`).

## Driving on while the world moves

[Checking the scatter: driving on while the world moves](../../../docs/ground/scatter/checking/driving.md), played by
the scripts of [`automation/driving/`](automation/driving), on `stock` and `fix`. In
[`checking/driving/`](checking/driving):

- the save made by hand: [`scatter-driving-kerbin.sfs.zip`](checking/driving/scatter-driving-kerbin.sfs.zip), the
  rover of [the driving page of the ground](../../../docs/ground/terrain/checking/driving.md#the-saves), on the grass
  south of the runway of the KSC;
- the runs, a raw log and a `KSP.log` per install: `moves-stock`, `moves-fix` (`.txt`, `.log.gz`).

## In flight

[Checking the scatter: in flight](../../../docs/ground/scatter/checking/flight.md), played by the scripts of
[`automation/flight/`](automation/flight), on `stock` and `fix`. In [`checking/flight/`](checking/flight):

- the save: [`scatter-flight.sfs.zip`](checking/flight/scatter-flight.sfs.zip), a single Mk1 command pod in a circular
  equatorial orbit 5 km over the Mun, the same save as
  [PQSBench's](https://github.com/lhervier/KSP-Util-PQSBench/blob/main/perfs/README.md);
- the runs, a raw log and a `KSP.log` per install: `flight-stock`, `flight-fix` (`.txt`, `.log.gz`).

## The limit: the scatter

The records read by [The scatter](../../../docs/ground/scatter/limits/stock/the-scatter.md), a limit of the terrain fix
alone, in [`limits/stock/the-scatter/`](limits/stock/the-scatter), kept as they were published, with no script left to
play them again: the tests play this mod whole, as installed. Two configurations: `stock`, without this mod, and
`fix-no-scatter`, this mod with `enabled = false` in its `Scatter` node, its terrain fix alone. KSP 1.12.5 on Windows,
`GameData` holding Harmony, ModuleManager, KSP Community Fixes 1.41.1, KSP Diag - Scatter and KSP-Util-MCPServer, and
this mod at `logLevel = Debug` for `fix-no-scatter`. Each series was played by a script through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), with the protocols of the checking pages, and its
records copied out of `KSP.log` by [`extract-scatter-records.py`](automation/extract-scatter-records.py), one file per
record; each series keeps beside them what its script printed (`-script.txt`) and the number and closing line of every
record it took (`-lines.json`).

*The log lines in these files come from runs of an earlier version of this mod, when its log prefix was
`[TerrainPrecisionFix]`; it is now `[NMW/Scatter]`.*

**Loading the same save**, in [`loading/`](limits/stock/the-scatter/loading): each save loaded twelve times per
configuration, in a single session of KSP, *Record the rocks* pressed every 3 s after each load until every holder was
built and the counts were the same twice in a row; one file per load, holding the last record taken after it. The saves
then were [`reference-kerbin`](non-regression/stock/the-scatter-holders/reference-kerbin.sfs.zip) and
[`reference-mune`](non-regression/stock/the-scatter-holders/reference-mune.sfs.zip), the same as those of the checking
page.

| load | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kerbin, `stock` | [`1`](limits/stock/the-scatter/loading/kerbin-stock-load1.log.gz) | [`2`](limits/stock/the-scatter/loading/kerbin-stock-load2.log.gz) | [`3`](limits/stock/the-scatter/loading/kerbin-stock-load3.log.gz) | [`4`](limits/stock/the-scatter/loading/kerbin-stock-load4.log.gz) | [`5`](limits/stock/the-scatter/loading/kerbin-stock-load5.log.gz) | [`6`](limits/stock/the-scatter/loading/kerbin-stock-load6.log.gz) | [`7`](limits/stock/the-scatter/loading/kerbin-stock-load7.log.gz) | [`8`](limits/stock/the-scatter/loading/kerbin-stock-load8.log.gz) | [`9`](limits/stock/the-scatter/loading/kerbin-stock-load9.log.gz) | [`10`](limits/stock/the-scatter/loading/kerbin-stock-load10.log.gz) | [`11`](limits/stock/the-scatter/loading/kerbin-stock-load11.log.gz) | [`12`](limits/stock/the-scatter/loading/kerbin-stock-load12.log.gz) |
| Kerbin, `fix-no-scatter` | [`1`](limits/stock/the-scatter/loading/kerbin-fix-no-scatter-load1.log.gz) | [`2`](limits/stock/the-scatter/loading/kerbin-fix-no-scatter-load2.log.gz) | [`3`](limits/stock/the-scatter/loading/kerbin-fix-no-scatter-load3.log.gz) | [`4`](limits/stock/the-scatter/loading/kerbin-fix-no-scatter-load4.log.gz) | [`5`](limits/stock/the-scatter/loading/kerbin-fix-no-scatter-load5.log.gz) | [`6`](limits/stock/the-scatter/loading/kerbin-fix-no-scatter-load6.log.gz) | [`7`](limits/stock/the-scatter/loading/kerbin-fix-no-scatter-load7.log.gz) | [`8`](limits/stock/the-scatter/loading/kerbin-fix-no-scatter-load8.log.gz) | [`9`](limits/stock/the-scatter/loading/kerbin-fix-no-scatter-load9.log.gz) | [`10`](limits/stock/the-scatter/loading/kerbin-fix-no-scatter-load10.log.gz) | [`11`](limits/stock/the-scatter/loading/kerbin-fix-no-scatter-load11.log.gz) | [`12`](limits/stock/the-scatter/loading/kerbin-fix-no-scatter-load12.log.gz) |
| the Mun, `stock` | [`1`](limits/stock/the-scatter/loading/mun-stock-load1.log.gz) | [`2`](limits/stock/the-scatter/loading/mun-stock-load2.log.gz) | [`3`](limits/stock/the-scatter/loading/mun-stock-load3.log.gz) | [`4`](limits/stock/the-scatter/loading/mun-stock-load4.log.gz) | [`5`](limits/stock/the-scatter/loading/mun-stock-load5.log.gz) | [`6`](limits/stock/the-scatter/loading/mun-stock-load6.log.gz) | [`7`](limits/stock/the-scatter/loading/mun-stock-load7.log.gz) | [`8`](limits/stock/the-scatter/loading/mun-stock-load8.log.gz) | [`9`](limits/stock/the-scatter/loading/mun-stock-load9.log.gz) | [`10`](limits/stock/the-scatter/loading/mun-stock-load10.log.gz) | [`11`](limits/stock/the-scatter/loading/mun-stock-load11.log.gz) | [`12`](limits/stock/the-scatter/loading/mun-stock-load12.log.gz) |
| the Mun, `fix-no-scatter` | [`1`](limits/stock/the-scatter/loading/mun-fix-no-scatter-load1.log.gz) | [`2`](limits/stock/the-scatter/loading/mun-fix-no-scatter-load2.log.gz) | [`3`](limits/stock/the-scatter/loading/mun-fix-no-scatter-load3.log.gz) | [`4`](limits/stock/the-scatter/loading/mun-fix-no-scatter-load4.log.gz) | [`5`](limits/stock/the-scatter/loading/mun-fix-no-scatter-load5.log.gz) | [`6`](limits/stock/the-scatter/loading/mun-fix-no-scatter-load6.log.gz) | [`7`](limits/stock/the-scatter/loading/mun-fix-no-scatter-load7.log.gz) | [`8`](limits/stock/the-scatter/loading/mun-fix-no-scatter-load8.log.gz) | [`9`](limits/stock/the-scatter/loading/mun-fix-no-scatter-load9.log.gz) | [`10`](limits/stock/the-scatter/loading/mun-fix-no-scatter-load10.log.gz) | [`11`](limits/stock/the-scatter/loading/mun-fix-no-scatter-load11.log.gz) | [`12`](limits/stock/the-scatter/loading/mun-fix-no-scatter-load12.log.gz) |

| series | what the script printed | what it recorded |
|---|---|---|
| Kerbin, `stock` | [`kerbin-stock-script.txt`](limits/stock/the-scatter/loading/kerbin-stock-script.txt) | [`kerbin-stock-lines.json`](limits/stock/the-scatter/loading/kerbin-stock-lines.json) |
| Kerbin, `fix-no-scatter` | [`kerbin-fix-no-scatter-script.txt`](limits/stock/the-scatter/loading/kerbin-fix-no-scatter-script.txt) | [`kerbin-fix-no-scatter-lines.json`](limits/stock/the-scatter/loading/kerbin-fix-no-scatter-lines.json) |
| the Mun, `stock` | [`mun-stock-script.txt`](limits/stock/the-scatter/loading/mun-stock-script.txt) | [`mun-stock-lines.json`](limits/stock/the-scatter/loading/mun-stock-lines.json) |
| the Mun, `fix-no-scatter` | [`mun-fix-no-scatter-script.txt`](limits/stock/the-scatter/loading/mun-fix-no-scatter-script.txt) | [`mun-fix-no-scatter-lines.json`](limits/stock/the-scatter/loading/mun-fix-no-scatter-lines.json) |

**Driving on while the world moves**, in [`driving/`](limits/stock/the-scatter/driving): six loads per configuration,
in a single session of KSP, one move of the origin per load, the rover stopped 498.6 m from the origin, then just after
the move, then 2.6 m farther on with no move. Each record ends on the same counts: 8 quads with rocks, 13 holders, all
built, the nearest quad `Kerbin Zn3010001020` with 50 rocks and 400 vertices.

| load | before the move | after it | a few metres farther on |
|---|---|---|---|
| `stock`, 1 | [`before`](limits/stock/the-scatter/driving/kerbin-stock-load1-before.log.gz) | [`after`](limits/stock/the-scatter/driving/kerbin-stock-load1-after.log.gz) | [`again`](limits/stock/the-scatter/driving/kerbin-stock-load1-again.log.gz) |
| `stock`, 2 | [`before`](limits/stock/the-scatter/driving/kerbin-stock-load2-before.log.gz) | [`after`](limits/stock/the-scatter/driving/kerbin-stock-load2-after.log.gz) | [`again`](limits/stock/the-scatter/driving/kerbin-stock-load2-again.log.gz) |
| `stock`, 3 | [`before`](limits/stock/the-scatter/driving/kerbin-stock-load3-before.log.gz) | [`after`](limits/stock/the-scatter/driving/kerbin-stock-load3-after.log.gz) | [`again`](limits/stock/the-scatter/driving/kerbin-stock-load3-again.log.gz) |
| `stock`, 4 | [`before`](limits/stock/the-scatter/driving/kerbin-stock-load4-before.log.gz) | [`after`](limits/stock/the-scatter/driving/kerbin-stock-load4-after.log.gz) | [`again`](limits/stock/the-scatter/driving/kerbin-stock-load4-again.log.gz) |
| `stock`, 5 | [`before`](limits/stock/the-scatter/driving/kerbin-stock-load5-before.log.gz) | [`after`](limits/stock/the-scatter/driving/kerbin-stock-load5-after.log.gz) | [`again`](limits/stock/the-scatter/driving/kerbin-stock-load5-again.log.gz) |
| `stock`, 6 | [`before`](limits/stock/the-scatter/driving/kerbin-stock-load6-before.log.gz) | [`after`](limits/stock/the-scatter/driving/kerbin-stock-load6-after.log.gz) | [`again`](limits/stock/the-scatter/driving/kerbin-stock-load6-again.log.gz) |
| `fix-no-scatter`, 1 | [`before`](limits/stock/the-scatter/driving/kerbin-fix-no-scatter-load1-before.log.gz) | [`after`](limits/stock/the-scatter/driving/kerbin-fix-no-scatter-load1-after.log.gz) | [`again`](limits/stock/the-scatter/driving/kerbin-fix-no-scatter-load1-again.log.gz) |
| `fix-no-scatter`, 2 | [`before`](limits/stock/the-scatter/driving/kerbin-fix-no-scatter-load2-before.log.gz) | [`after`](limits/stock/the-scatter/driving/kerbin-fix-no-scatter-load2-after.log.gz) | [`again`](limits/stock/the-scatter/driving/kerbin-fix-no-scatter-load2-again.log.gz) |
| `fix-no-scatter`, 3 | [`before`](limits/stock/the-scatter/driving/kerbin-fix-no-scatter-load3-before.log.gz) | [`after`](limits/stock/the-scatter/driving/kerbin-fix-no-scatter-load3-after.log.gz) | [`again`](limits/stock/the-scatter/driving/kerbin-fix-no-scatter-load3-again.log.gz) |
| `fix-no-scatter`, 4 | [`before`](limits/stock/the-scatter/driving/kerbin-fix-no-scatter-load4-before.log.gz) | [`after`](limits/stock/the-scatter/driving/kerbin-fix-no-scatter-load4-after.log.gz) | [`again`](limits/stock/the-scatter/driving/kerbin-fix-no-scatter-load4-again.log.gz) |
| `fix-no-scatter`, 5 | [`before`](limits/stock/the-scatter/driving/kerbin-fix-no-scatter-load5-before.log.gz) | [`after`](limits/stock/the-scatter/driving/kerbin-fix-no-scatter-load5-after.log.gz) | [`again`](limits/stock/the-scatter/driving/kerbin-fix-no-scatter-load5-again.log.gz) |
| `fix-no-scatter`, 6 | [`before`](limits/stock/the-scatter/driving/kerbin-fix-no-scatter-load6-before.log.gz) | [`after`](limits/stock/the-scatter/driving/kerbin-fix-no-scatter-load6-after.log.gz) | [`again`](limits/stock/the-scatter/driving/kerbin-fix-no-scatter-load6-again.log.gz) |

| series | what the script printed | what it recorded |
|---|---|---|
| `stock` | [`kerbin-stock-script.txt`](limits/stock/the-scatter/driving/kerbin-stock-script.txt) | [`kerbin-stock-lines.json`](limits/stock/the-scatter/driving/kerbin-stock-lines.json) |
| `fix-no-scatter` | [`kerbin-fix-no-scatter-script.txt`](limits/stock/the-scatter/driving/kerbin-fix-no-scatter-script.txt) | [`kerbin-fix-no-scatter-lines.json`](limits/stock/the-scatter/driving/kerbin-fix-no-scatter-lines.json) |

**The film**, in [`film/`](limits/stock/the-scatter/film), with `fix-no-scatter` and KSP Diag - Floating Origin as
well, by a script that is not part of the tests: its save, [`cactus-kerbin.sfs.zip`](limits/stock/the-scatter/film/cactus-kerbin.sfs.zip),
the rover of the driving page in a desert of Kerbin, 497 m north of a cactus, facing it; and the records just before
and just after the move that was kept,
[`cactus-fix-no-scatter-before.log.gz`](limits/stock/the-scatter/film/cactus-fix-no-scatter-before.log.gz) and
[`cactus-fix-no-scatter-after.log.gz`](limits/stock/the-scatter/film/cactus-fix-no-scatter-after.log.gz): 148 holders,
all of them `cactus`, and on the nearest quad, `Kerbin Zn2101001033`, 5 cactus and 50 vertices.

## The scatter holders and the colliders

The readings of the non-regression tests [The scatter
holders](../../../docs/ground/scatter/non-regression/stock/the-scatter-holders.md) and [Kopernicus: scatter with
colliders](../../../docs/ground/scatter/non-regression/kopernicus/scatter-with-colliders.md), not played by the
scripts of the checking pages yet. Their protocols are in the chapters *The protocol* of [The scatter
holders](../../../docs/ground/scatter/non-regression/stock/the-scatter-holders.md#the-protocol) and [Kopernicus:
scatter with colliders](../../../docs/ground/scatter/non-regression/kopernicus/scatter-with-colliders.md#the-protocol).
Their saves: [`reference-kerbin.sfs.zip`](non-regression/stock/the-scatter-holders/reference-kerbin.sfs.zip),
[`reference-mune.sfs.zip`](non-regression/stock/the-scatter-holders/reference-mune.sfs.zip) and
[`ref-mune-5km.sfs.zip`](non-regression/stock/the-scatter-holders/ref-mune-5km.sfs.zip), copies of those of the
checking pages; [`ref-kerbin-scatter-collider-eva.sfs.zip`](non-regression/kopernicus/scatter-with-colliders/ref-kerbin-scatter-collider-eva.sfs.zip),
a Mk1 command pod landed in a desert of Kerbin, with Jebediah out on EVA, standing on a boulder next to it.

**The holder pools and the colliders** were read earlier, in three configurations: on stock, with this mod without
its scatter fix (`tpf` in the names of the files), and with the scatter fix as well (`both`), whose lines
in these logs are tagged `[RockPrecisionFix]`, its log prefix then.

### The holder pools, over a flight

The install of [the limit's records](#the-limit-the-scatter), `stock` and `fix`, by
[`run-scatter-holders.py`](automation/run-scatter-holders.py) with `flight`: `ref-mune-5km.sfs` loaded once,
then *Record the holder pools* pressed 30 s into the flight, again every two minutes, and once more after the
pod crashed.

| flight | records | what the script printed | what it recorded |
|---|---|---|---|
| `stock` | [`mun-5km-stock-holders.log.gz`](non-regression/stock/the-scatter-holders/mun-5km-stock-holders.log.gz) | [`mun-5km-stock-script.txt`](non-regression/stock/the-scatter-holders/mun-5km-stock-script.txt) | [`mun-5km-stock-lines.json`](non-regression/stock/the-scatter-holders/mun-5km-stock-lines.json) |
| `fix` | [`mun-5km-fix-holders.log.gz`](non-regression/stock/the-scatter-holders/mun-5km-fix-holders.log.gz) | [`mun-5km-fix-script.txt`](non-regression/stock/the-scatter-holders/mun-5km-fix-script.txt) | [`mun-5km-fix-lines.json`](non-regression/stock/the-scatter-holders/mun-5km-fix-lines.json) |

With this fix, it wrote to `KSP.log` that it had acted on the Mun before the first record:

```
[TerrainPrecisionFix] Mun: terrain placed in double precision (first quad corrected by 3.32 mm)
[TerrainPrecisionFix] Mun: scatter drawn from its terrain quads (first holder was +1.65 mm off)
```

Each file holds the six records. Every record of both flights ends on `0 broken rules`:

| record | in use, `stock` | free, `stock` | in use, `fix` | free, `fix` |
|---|---|---|---|---|
| 1 | 352 | 32 | 352 | 32 |
| 2 | 176 | 208 | 168 | 216 |
| 3 | 160 | 224 | 152 | 232 |
| 4 | 224 | 160 | 216 | 168 |
| 5 | 152 | 232 | 152 | 232 |
| 6, after the crash | 568 | 40 | 568 | 40 |

### The holder pools, across scene switches

The same install, `stock` and `fix`, by [`run-scatter-holders.py`](automation/run-scatter-holders.py) with
`scenes`. One session each: `reference-mune.sfs` loaded from the Space Center, back to the Space Center, then
`reference-kerbin.sfs`, with *Record the holder pools* pressed in each of the three scenes.

| session | records | what the script printed | what it recorded |
|---|---|---|---|
| `stock` | [`scenes-stock-holders.log.gz`](non-regression/stock/the-scatter-holders/scenes-stock-holders.log.gz) | [`scenes-stock-script.txt`](non-regression/stock/the-scatter-holders/scenes-stock-script.txt) | [`scenes-stock-lines.json`](non-regression/stock/the-scatter-holders/scenes-stock-lines.json) |
| `fix` | [`scenes-fix-holders.log.gz`](non-regression/stock/the-scatter-holders/scenes-fix-holders.log.gz) | [`scenes-fix-script.txt`](non-regression/stock/the-scatter-holders/scenes-fix-script.txt) | [`scenes-fix-lines.json`](non-regression/stock/the-scatter-holders/scenes-fix-lines.json) |

With this fix, it wrote to `KSP.log` that it had acted on each body before its first record:

```
[TerrainPrecisionFix] Kerbin: terrain placed in double precision (first quad corrected by 11.32 mm)
[TerrainPrecisionFix] Kerbin: scatter drawn from its terrain quads (first holder was +19.08 mm off)
[TerrainPrecisionFix] Mun: terrain placed in double precision (first quad corrected by 8.57 mm)
[TerrainPrecisionFix] Mun: scatter drawn from its terrain quads (first holder was +7.86 mm off)
```

Every record of both sessions ends on `0 in no pool` and `0 broken rules`, with the same counts:

| record | scene | pools | holders in use | free |
|---|---|---|---|---|
| 1 | the Mun | the Mun's `Rock00` | 128 | 32 |
| 2 | the Space Center | Kerbin's `Tree00`, `Grass00`, `boulder`, `Pine00`, `cactus` | 3 | 317 |
| 3 | Kerbin | the same five | 118 | 202 |

### The colliders

A different install, because stock scatter has no collider: the one of
[the limit's records](#the-limit-the-scatter), plus
[Kopernicus](https://github.com/Kopernicus/Kopernicus) 1.12.1-247, ModularFlightIntegrator 1.2.10 and
KSPTextureLoader 1.0.36, which it needs, and the
[Stock Scatter Collider Enabler Patch](https://github.com/Poodmund/Stock-Scatter-Collider-Enabler-Patch)
1.0.1, which gives every stock object of scatter a collision mesh of its own shape. Three series, `stock`,
`fix-no-scatter` and `fix`, by [`run-scatter-loading.py`](automation/run-scatter-loading.py):
`ref-kerbin-scatter-collider-eva.sfs` loaded six times in one session each, each load with a record and a
picture of the kerbal's feet, the camera set to the same viewpoint before each (`--camera 0.75 75.63 -6.42
60`).

| load | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| `stock` | [`1`](non-regression/kopernicus/scatter-with-colliders/collider-stock-load1.log.gz) | [`2`](non-regression/kopernicus/scatter-with-colliders/collider-stock-load2.log.gz) | [`3`](non-regression/kopernicus/scatter-with-colliders/collider-stock-load3.log.gz) | [`4`](non-regression/kopernicus/scatter-with-colliders/collider-stock-load4.log.gz) | [`5`](non-regression/kopernicus/scatter-with-colliders/collider-stock-load5.log.gz) | [`6`](non-regression/kopernicus/scatter-with-colliders/collider-stock-load6.log.gz) |
| its pictures | [`1`](../../../docs/ground/scatter/imgs/non-regression/kopernicus/scatter-with-colliders/collider-stock-load1.jpg) | [`2`](../../../docs/ground/scatter/imgs/non-regression/kopernicus/scatter-with-colliders/collider-stock-load2.jpg) | [`3`](../../../docs/ground/scatter/imgs/non-regression/kopernicus/scatter-with-colliders/collider-stock-load3.jpg) | [`4`](../../../docs/ground/scatter/imgs/non-regression/kopernicus/scatter-with-colliders/collider-stock-load4.jpg) | [`5`](../../../docs/ground/scatter/imgs/non-regression/kopernicus/scatter-with-colliders/collider-stock-load5.jpg) | [`6`](../../../docs/ground/scatter/imgs/non-regression/kopernicus/scatter-with-colliders/collider-stock-load6.jpg) |
| `fix-no-scatter` | [`1`](non-regression/kopernicus/scatter-with-colliders/collider-fix-no-scatter-load1.log.gz) | [`2`](non-regression/kopernicus/scatter-with-colliders/collider-fix-no-scatter-load2.log.gz) | [`3`](non-regression/kopernicus/scatter-with-colliders/collider-fix-no-scatter-load3.log.gz) | [`4`](non-regression/kopernicus/scatter-with-colliders/collider-fix-no-scatter-load4.log.gz) | [`5`](non-regression/kopernicus/scatter-with-colliders/collider-fix-no-scatter-load5.log.gz) | [`6`](non-regression/kopernicus/scatter-with-colliders/collider-fix-no-scatter-load6.log.gz) |
| its pictures | [`1`](../../../docs/ground/scatter/imgs/non-regression/kopernicus/scatter-with-colliders/collider-fix-no-scatter-load1.jpg) | [`2`](../../../docs/ground/scatter/imgs/non-regression/kopernicus/scatter-with-colliders/collider-fix-no-scatter-load2.jpg) | [`3`](../../../docs/ground/scatter/imgs/non-regression/kopernicus/scatter-with-colliders/collider-fix-no-scatter-load3.jpg) | [`4`](../../../docs/ground/scatter/imgs/non-regression/kopernicus/scatter-with-colliders/collider-fix-no-scatter-load4.jpg) | [`5`](../../../docs/ground/scatter/imgs/non-regression/kopernicus/scatter-with-colliders/collider-fix-no-scatter-load5.jpg) | [`6`](../../../docs/ground/scatter/imgs/non-regression/kopernicus/scatter-with-colliders/collider-fix-no-scatter-load6.jpg) |
| `fix` | [`1`](non-regression/kopernicus/scatter-with-colliders/collider-fix-load1.log.gz) | [`2`](non-regression/kopernicus/scatter-with-colliders/collider-fix-load2.log.gz) | [`3`](non-regression/kopernicus/scatter-with-colliders/collider-fix-load3.log.gz) | [`4`](non-regression/kopernicus/scatter-with-colliders/collider-fix-load4.log.gz) | [`5`](non-regression/kopernicus/scatter-with-colliders/collider-fix-load5.log.gz) | [`6`](non-regression/kopernicus/scatter-with-colliders/collider-fix-load6.log.gz) |
| its pictures | [`1`](../../../docs/ground/scatter/imgs/non-regression/kopernicus/scatter-with-colliders/collider-fix-load1.jpg) | [`2`](../../../docs/ground/scatter/imgs/non-regression/kopernicus/scatter-with-colliders/collider-fix-load2.jpg) | [`3`](../../../docs/ground/scatter/imgs/non-regression/kopernicus/scatter-with-colliders/collider-fix-load3.jpg) | [`4`](../../../docs/ground/scatter/imgs/non-regression/kopernicus/scatter-with-colliders/collider-fix-load4.jpg) | [`5`](../../../docs/ground/scatter/imgs/non-regression/kopernicus/scatter-with-colliders/collider-fix-load5.jpg) | [`6`](../../../docs/ground/scatter/imgs/non-regression/kopernicus/scatter-with-colliders/collider-fix-load6.jpg) |

| series | what the script printed | what it recorded |
|---|---|---|
| `stock` | [`collider-stock-script.txt`](non-regression/kopernicus/scatter-with-colliders/collider-stock-script.txt) | [`collider-stock-lines.json`](non-regression/kopernicus/scatter-with-colliders/collider-stock-lines.json) |
| `fix-no-scatter` | [`collider-fix-no-scatter-script.txt`](non-regression/kopernicus/scatter-with-colliders/collider-fix-no-scatter-script.txt) | [`collider-fix-no-scatter-lines.json`](non-regression/kopernicus/scatter-with-colliders/collider-fix-no-scatter-lines.json) |
| `fix` | [`collider-fix-script.txt`](non-regression/kopernicus/scatter-with-colliders/collider-fix-script.txt) | [`collider-fix-lines.json`](non-regression/kopernicus/scatter-with-colliders/collider-fix-lines.json) |

Every record of the three series ends on the same line, but for its number:

```
End of record 2: 173 quads with rocks, 306 holders (0 not built yet); nearest quad 'Kerbin Xn0131000203': 6 rocks, 60 vertices measured, 0 without ground under them, 6 colliders measured
```

The same nearest quad throughout, carrying the same six objects with a collider — one `boulder` and five
`cactus` — so they compare one by one from one load to the next, and from one series to another.

## With Parallax

KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1,
[Parallax Continued](https://github.com/Gameslinx/Parallax-Continued) with its stock textures and what it
requires, Deferred, and this fix at `logLevel = Debug`, or not: each session is here twice,
`-without-this-mod` and `-fix`. Read in
[the non-regression tests on Parallax](../../../docs/ground/scatter/README.md#parallax).

On Parallax Continued 1.0.5, with both instruments and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer):

- [`capsule-on-a-rock-mun.sfs.zip`](non-regression/parallax/a-craft-on-one-of-its-rocks/capsule-on-a-rock-mun.sfs.zip) — a Mk1
  capsule on an empty FL-T100 fuel tank, landed on top of a rock of the Mun. Loaded twelve times by
  `run-loading.py` with an hour of time warp before each load, then the same in a KSP started again:
  `rock-session1-*` and `rock-session2-*` in
  [`a-craft-on-one-of-its-rocks/`](non-regression/parallax/a-craft-on-one-of-its-rocks/), each with its `KSP.log`
  (`.log.gz`), what the script printed (`-script.txt`) and every line it recorded (`-lines.json`); the
  screenshots of the tables in
  [`docs/ground/scatter/imgs/non-regression/parallax/a-craft-on-one-of-its-rocks/`](../../../docs/ground/scatter/imgs/non-regression/parallax/a-craft-on-one-of-its-rocks).

On Parallax Continued 1.0.4 rebuilt to orient its objects as 1.0.5 does, with
[KSP Diag - Colliders](https://github.com/lhervier/KSP-Diag-Colliders) and
[KSP Diag - Floating Origin](https://github.com/lhervier/KSP-Diag-FloatingOrigin):

- [`rocks-eve-jeb.sfs.zip`](non-regression/parallax/its-scatter-grows-the-same-at-every-load/rocks-eve-jeb.sfs.zip) —
  Jebediah Kerman on EVA on the ground of Eve, among rocks and plants.
- [`the-same-objects/`](non-regression/parallax/its-scatter-grows-the-same-at-every-load/the-same-objects/) — that
  save loaded again at once, twelve times, without this fix (`without-this-mod/`) and with it
  (`with-this-mod/`): the line of KSP Diag - Floating Origin at each load (`readings.json`), the output
  of the script and the `KSP.log` of the session.
