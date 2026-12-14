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

## A rock of Parallax

[Checking the scatter: a rock of Parallax](../../../docs/ground/scatter/checking/parallax-rocks.md), played by the
scripts of [`automation/parallax-rocks/`](automation/parallax-rocks) on two installs of their own, `parallax-stock`
and `parallax-fix` (`automation/mods-parallax-stock.txt`, `mods-parallax-fix.txt`): those of `stock` and `fix`, plus
[Parallax Continued](https://github.com/Gameslinx/Parallax-Continued) with its stock textures and what it requires,
and Deferred, all at their latest version on CKAN, with KSP Diag - Landed Vessel and KSP Diag - Terrain Height as
instruments. They play the game `scatter-kopernicus`, twelve loads an hour of time warp apart, then the same after a
restart of KSP. In [`checking/parallax-rocks/`](checking/parallax-rocks):

- the save: `scatter-parallax-rocks.sfs.zip`, a Mk1 command pod on an empty FL-T100 fuel tank, landed on top of a
  rock of the Mun, made with Parallax 1.1.2;
- the runs, a raw log and a `KSP.log` of both sessions per install: `rocks-parallax-stock`, `rocks-parallax-fix`
  (`.txt`, `.log.gz`).

## The limit: the scatter

The records read by [The scatter](../../../docs/ground/scatter/limits/stock/the-scatter.md), a limit of the terrain fix
alone, in [`limits/stock/the-scatter/`](limits/stock/the-scatter), kept as they were published, with no script left to
play them again: the tests play this mod whole, as installed. Two configurations: `stock`, without this mod, and
`fix-no-scatter`, this mod with `enabled = false` in its `Scatter` node, its terrain fix alone. KSP 1.12.5 on Windows,
`GameData` holding Harmony, ModuleManager, KSP Community Fixes 1.41.1, KSP Diag - Scatter and KSP-Util-MCPServer, and
this mod at `logLevel = Debug` for `fix-no-scatter`. Each series was played by a script through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), with the protocols of the checking pages, and its
records copied out of `KSP.log` by a script since retired, one file per record; each series keeps beside them what its script printed (`-script.txt`) and the number and closing line of every
record it took (`-lines.json`).

*The log lines in these files come from runs of an earlier version of this mod, when its log prefix was
`[TerrainPrecisionFix]`; it is now `[NMW/Scatter]`.*

**Loading the same save**, in [`loading/`](limits/stock/the-scatter/loading): each save loaded twelve times per
configuration, in a single session of KSP, *Record the rocks* pressed every 3 s after each load until every holder was
built and the counts were the same twice in a row; one file per load, holding the last record taken after it. The saves
then were those of the checking page, [`scatter-loading-kerbin`](checking/loading/scatter-loading-kerbin.sfs.zip) and
[`scatter-loading-mun`](checking/loading/scatter-loading-mun.sfs.zip), under other names.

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

**Scatter with colliders**, in [`colliders/`](limits/stock/the-scatter/colliders), under Kopernicus: listed with
[the non-regression test they come from](#scatter-with-colliders).

## The scatter holders

[The scatter holders](../../../docs/ground/scatter/non-regression/stock/the-scatter-holders.md), a non-regression test
on stock, played by the scripts of [`automation/the-scatter-holders/`](automation/the-scatter-holders) on `stock` and
`fix`. The pod is put down four times, home, on a mountain 40 km away, home, the mountain, and at each visit the list
of the ten objects of scatter nearest to it, read by KSP Diag - Scatter, goes into the raw log as the tool returns it.
In [`non-regression/stock/the-scatter-holders/`](non-regression/stock/the-scatter-holders):

- the save: `scatter-the-scatter-holders.sfs.zip`, a copy of `scatter-loading-kerbin`;
- the runs, a raw log and a `KSP.log` per install: `holders-stock`, `holders-fix` (`.txt`, `.log.gz`).

## Scatter with colliders

[Kopernicus: scatter with colliders](../../../docs/ground/scatter/non-regression/kopernicus/scatter-with-colliders.md),
a non-regression test under Kopernicus, played by the scripts of
[`automation/scatter-with-colliders/`](automation/scatter-with-colliders) on two installs of their own,
`kopernicus-stock` and `kopernicus-fix` (`automation/mods-kopernicus-stock.txt`, `mods-kopernicus-fix.txt`): those of
`stock` and `fix`, plus [Kopernicus](https://github.com/Kopernicus/Kopernicus), what it requires, and the
[Stock Scatter Collider Enabler Patch](https://github.com/Poodmund/Stock-Scatter-Collider-Enabler-Patch), which gives
every stock object of scatter a collision mesh of its own shape, all at their latest version on CKAN. They play the
game `scatter-kopernicus`, with the scatter at full density (`PLANET_SCATTER_FACTOR = 1`, set by the page's
`setup.py`), at which the save was made. After each load, every object with a collider among the ten nearest is
pinned and recorded: its line in the window of KSP Diag - Scatter gives the gap between its collider and the object
drawn. In [`non-regression/kopernicus/scatter-with-colliders/`](non-regression/kopernicus/scatter-with-colliders):

- the save: `scatter-scatter-with-colliders.sfs.zip`, a Mk1 command pod landed in a desert of Kerbin, with Jebediah
  out on EVA, standing on a boulder next to it;
- the runs, a raw log and a `KSP.log` per install: `colliders-kopernicus-stock`, `colliders-kopernicus-fix` (`.txt`,
  `.log.gz`).

The records of the same save read on stock and with the terrain fix alone, for
[the limit](#the-limit-the-scatter), are in [`limits/stock/the-scatter/colliders/`](limits/stock/the-scatter/colliders/), kept as they were published: Kopernicus 1.12.1-247,
ModularFlightIntegrator 1.2.10, KSPTextureLoader 1.0.36 and the patch 1.0.1 on top of the limit's install; the save
then named `ref-kerbin-scatter-collider-eva`, loaded six times in one session per configuration, *Record the rocks*
pressed after each load until its counts held.

| load | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| `stock` | [`1`](limits/stock/the-scatter/colliders/collider-stock-load1.log.gz) | [`2`](limits/stock/the-scatter/colliders/collider-stock-load2.log.gz) | [`3`](limits/stock/the-scatter/colliders/collider-stock-load3.log.gz) | [`4`](limits/stock/the-scatter/colliders/collider-stock-load4.log.gz) | [`5`](limits/stock/the-scatter/colliders/collider-stock-load5.log.gz) | [`6`](limits/stock/the-scatter/colliders/collider-stock-load6.log.gz) |
| `fix-no-scatter` | [`1`](limits/stock/the-scatter/colliders/collider-fix-no-scatter-load1.log.gz) | [`2`](limits/stock/the-scatter/colliders/collider-fix-no-scatter-load2.log.gz) | [`3`](limits/stock/the-scatter/colliders/collider-fix-no-scatter-load3.log.gz) | [`4`](limits/stock/the-scatter/colliders/collider-fix-no-scatter-load4.log.gz) | [`5`](limits/stock/the-scatter/colliders/collider-fix-no-scatter-load5.log.gz) | [`6`](limits/stock/the-scatter/colliders/collider-fix-no-scatter-load6.log.gz) |

| series | what the script printed | what it recorded |
|---|---|---|
| `stock` | [`collider-stock-script.txt`](limits/stock/the-scatter/colliders/collider-stock-script.txt) | [`collider-stock-lines.json`](limits/stock/the-scatter/colliders/collider-stock-lines.json) |
| `fix-no-scatter` | [`collider-fix-no-scatter-script.txt`](limits/stock/the-scatter/colliders/collider-fix-no-scatter-script.txt) | [`collider-fix-no-scatter-lines.json`](limits/stock/the-scatter/colliders/collider-fix-no-scatter-lines.json) |

Every record ends on the same line, but for its number: 173 quads with rocks, 306 holders, all built; the nearest quad
`Kerbin Xn0131000203`, with 6 rocks and 6 colliders measured, one `boulder` and five `cactus`.

## The limit: a rock of Parallax that comes and goes

[Parallax: a rock that comes and goes](../../../docs/ground/scatter/limits/parallax/a-rock-that-comes-and-goes.md):
three saves, played by hand (load, then load again at once, a dozen times), the first and the third also by a script.
KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1,
[Parallax Continued](https://github.com/Gameslinx/Parallax-Continued) 1.1.2 with its stock textures and what it
requires, Deferred and Shabby (this mod as well for the third save). In
[`limits/parallax/a-rock-that-comes-and-goes/`](limits/parallax/a-rock-that-comes-and-goes):

- `rock-flips-mun-bob.sfs.zip` — Bob Kerman on EVA standing on a rock of the Mun that comes and goes with Parallax
  1.1.2 without this mod, and stays with pull request #175 or this mod;
- `rock-flips-stock-ground.sfs.zip` — Bob Kerman on EVA standing on another rock of the Mun, which grows only with
  [pull request #175](https://github.com/Gameslinx/Parallax-Continued/pull/175) of Parallax, and then still comes and
  goes on stock ground;
- `rock-flips-nmw.sfs.zip` — Bob Kerman on EVA standing on a rock of the Mun that still comes and goes with this mod
  and Parallax 1.1.2, and stays with this mod and pull request #175.

The script, [`automation/a-rock-that-comes-and-goes/`](automation/a-rock-that-comes-and-goes), plays two installs,
`parallax-colliders-stock` (the mods of `parallax-stock` and
[KSP Diag - Colliders](https://github.com/lhervier/KSP-Diag-Colliders)) and `parallax-colliders-fix` (the same, with
this mod); each loads `rock-flips-mun-bob` 48 times, then `rock-flips-nmw` 48 times, in the same session, nothing
played in between, and after each load the colliders of Parallax near Bob counted once the count holds for 10 s. `rock-flips-stock-ground` is
not played: its rock grows only with pull request #175. It follows the model of the pages above, its saves put into
the game `scatter-kopernicus` by `automation/_setup/setup.py`. It claims, without this mod, the rock of both saves there at some loads and missing at others; with this mod, the rock
of `rock-flips-mun-bob` there at every load (fix), and the rock of `rock-flips-nmw` still missing at some loads: the
limit. Once pull request #175 is in a release of Parallax, that last claim turns round (the rock there at every load)
and the page moves to Checked. The files of the run, next to the saves:

| install | raw log | `KSP.log` |
|---|---|---|
| `parallax-colliders-stock` | [`flips-parallax-colliders-stock.txt`](limits/parallax/a-rock-that-comes-and-goes/flips-parallax-colliders-stock.txt) | [`flips-parallax-colliders-stock.log.gz`](limits/parallax/a-rock-that-comes-and-goes/flips-parallax-colliders-stock.log.gz) |
| `parallax-colliders-fix` | [`flips-parallax-colliders-fix.txt`](limits/parallax/a-rock-that-comes-and-goes/flips-parallax-colliders-fix.txt) | [`flips-parallax-colliders-fix.log.gz`](limits/parallax/a-rock-that-comes-and-goes/flips-parallax-colliders-fix.log.gz) |
