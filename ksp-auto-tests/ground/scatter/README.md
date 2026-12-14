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

## Under BurstPQS

[Checking the scatter: under BurstPQS](../../../docs/ground/scatter/checking/burst-pqs.md): the protocols of
[loading](#loading-the-same-save) and [driving](#driving-on-while-the-world-moves) again, each played by the scripts
of its folder, [`automation/burst-pqs-loading/`](automation/burst-pqs-loading) and
[`burst-pqs-driving/`](automation/burst-pqs-driving), on two
installs of their own, `burstpqs-stock` and `burstpqs-fix` (`automation/mods-burstpqs-stock.txt`,
`mods-burstpqs-fix.txt`): those of `stock` and `fix`, plus [BurstPQS](https://github.com/Phantomical/BurstPQS) and
what it requires, Kopernicus and KSPBurst among them, all at their latest version on CKAN. They play the game
`scatter-kopernicus`. The extraction also reads in `KSP.log` what BurstPQS and this mod wrote of the terrain of each
body played. In [`checking/burst-pqs/`](checking/burst-pqs):

- the saves, copies of those of the two pages under other names: `scatter-burst-pqs-loading-kerbin.sfs.zip`,
  `scatter-burst-pqs-loading-mun.sfs.zip`, `scatter-burst-pqs-driving-kerbin.sfs.zip`;
- the runs, a raw log and a `KSP.log` per protocol and install: `loads-burstpqs-stock`, `loads-burstpqs-fix`,
  `moves-burstpqs-stock`, `moves-burstpqs-fix` (`.txt`, `.log.gz`).

The flight protocol is not played: above 500 m/s over the ground, BurstPQS builds the terrain one level short of its
finest, and the Mun grows its rocks only there (the page says more).

## The scatter holders

[The scatter holders](../../../docs/ground/scatter/non-regression/stock/the-scatter-holders.md), a non-regression test
on stock, played by the scripts of [`automation/the-scatter-holders/`](automation/the-scatter-holders) on `stock` and
`fix`. The pod is put down four times, home, on a mountain 40 km away, home, the mountain, and at each visit the list
of the ten objects of scatter nearest to it, read by KSP Diag - Scatter, goes into the raw log as the tool returns it.
In [`non-regression/stock/the-scatter-holders/`](non-regression/stock/the-scatter-holders):

- the save: `scatter-the-scatter-holders.sfs.zip`, a copy of `scatter-loading-kerbin`;
- the runs, a raw log and a `KSP.log` per install: `holders-stock`, `holders-fix` (`.txt`, `.log.gz`).

## A cactus across a move of the world

[A cactus across a move of the world](../../../docs/ground/scatter/non-regression/stock/a-cactus-across-a-move.md), a
non-regression test on stock, played by the scripts of
[`automation/a-cactus-across-a-move/`](automation/a-cactus-across-a-move) on `stock` and `fix`, with the protocol of
[the driving page](#driving-on-while-the-world-moves): the rover drives past a cactus and stops some 30 m from it,
just before a move of the origin of the world, and the cactus is recorded before the move, just after it, and as far
on again with no move. They play the game `scatter` with the scatter at full density (`PLANET_SCATTER_FACTOR = 1`,
set by the page's `setup.py`), at which the save was made: at half of it, the cactus does not grow. In
[`non-regression/stock/a-cactus-across-a-move/`](non-regression/stock/a-cactus-across-a-move):

- the save: `scatter-a-cactus-across-a-move.sfs.zip`, a rover in a desert of Kerbin, facing south, a cactus about
  500 m ahead;
- the runs, a raw log and a `KSP.log` per install: `cactus-stock`, `cactus-fix` (`.txt`, `.log.gz`).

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
