# Real Solar System: the ground workaround

Part of [No More Workarounds](../../../../../README.md#ground), [Terrain](../../README.md#non-regression-tests): one
non-regression test, on Real Solar System.

**Status: checked, no problem — with this mod, Real Solar System's ground workaround never fires.** Over six loads on
the Moon and six on Earth, the workaround runs at every load and never moves the craft: the ground under it comes back
within 0.388 mm, the craft within 0.353 mm. Without this mod, it moves the craft at 8 loads of 12, by up to 0.852 m.

## What it does

Real Solar System ships a component of its own, `VesselGroundPositionEnhancer`
([its source](https://github.com/KSP-RO/RealSolarSystem/blob/master/Source/VesselGroundPositionEnhancer.cs)), added to
*"mostly prevent vessels clipping into the ground and as a result flung into the air"*
([pull request #257](https://github.com/KSP-RO/RealSolarSystem/pull/257)). Whenever a landed craft goes off rails, it
runs the stock `Vessel.CheckGroundCollision`, which moves the craft straight up or down onto the ground, in one block,
before its physics starts, whenever it is more than 10 cm off; it then logs `ground contact! - error. Moving Vessel up
X.XXXm` (or `down`). The component leaves `[RSS-VGPE] CheckGroundCollision()` in `KSP.log` each time it runs.

It works around the symptom of [the culprit](../../the-culprit.md): without this mod, the ground under a landed craft
comes back somewhere else at each load, by one or two steps of a float, and on the Moon and Earth a step is 125 and
500 mm. With this mod, the ground comes back at the same place, and the workaround should have nothing left to do.

## The test

The protocol of [Checking the ground: loading the same save](../../checking/loading.md#the-protocol), with its
instruments and its saves, on [Real Solar System](https://github.com/KSP-RO/RealSolarSystem): KSP 1.12.5 with Harmony,
ModuleManager, KSP Community Fixes 1.41.1,
[KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel),
[KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight) and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol; Real Solar System as
released and what it requires, at the latest version CKAN offered on the day of the runs, as `KSP.log` gives it: Real
Solar System 20.2.0.0, Kopernicus 257, Modular Flight Integrator 1.2.10.0, KSPTextureLoader 1.0.47, and the RSS textures
at 2048 — and this mod, or not.

The saves are those of the loading page, a capsule on a small flat fuel tank landed on bare ground, on the Moon and on
Earth, each loaded six times. The one on Earth is set *landed* instead of *prelaunch*, one line changed in the file: in
*prelaunch*, the workaround does not run, stock runs the same pass itself.

**Two saves.** Both were made by hand, without this mod, under Real Solar System 20.1.3:
[`terrain-the-ground-workaround-moon`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/the-ground-workaround/terrain-the-ground-workaround-moon.sfs.zip) and
[`terrain-the-ground-workaround-earth`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/the-ground-workaround/terrain-the-ground-workaround-earth.sfs.zip).
They are the starting point, but not the saves loaded six times: the ground of the Moon of 20.2.0.0, the release CKAN
offers, lies 135 mm below that of 20.1.3, and the workaround would move the craft down at every load for that alone.
So each is first **saved again with this mod**: loaded once with Real Solar System 20.2.0.0 and this mod, left until
it lies still, and saved as
[`terrain-the-ground-workaround-save-again-moon`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/the-ground-workaround/terrain-the-ground-workaround-save-again-moon.sfs.zip) and
[`terrain-the-ground-workaround-save-again-earth`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/the-ground-workaround/terrain-the-ground-workaround-save-again-earth.sfs.zip).
That load moved the craft 135.0 mm down on the Moon, the workaround setting it onto the ground, and 0.6 mm on Earth.
What this mod writes into a save is then taken out of it, so that without this mod KSP loads it as a save of its own.
**The second save is the one this page loads, without this mod and with it.**

## Without this mod

*Moved*, in millimetres, the loads where the workaround moved the craft marked:

| load | the Moon | Earth |
|---|---|---|
| 1 | -84.462 | +728.362 *(moved up)* |
| 2 | -84.030 | +805.691 *(moved up)* |
| 3 | +19.041 | +851.973 *(moved up)* |
| 4 | +129.925 *(moved up)* | +679.339 *(moved up)* |
| 5 | +21.368 | +516.428 *(moved up)* |
| 6 | +103.324 *(moved up)* | -129.601 *(moved down)* |

*On rails* and *Settled*, over the six loads, against the step of a float at that distance from the centre of the
body:

| series | loads | distance to the centre | float step there | spread of *On rails* | spread of *Settled* | in steps |
|---|---|---|---|---|---|---|
| the Moon | 6 | 1,744.4 km | 125 mm | 0.000 mm | 214.387 mm | 1.72 |
| Earth | 6 | 6,371.1 km | 500 mm | 0.000 mm | 981.574 mm | 1.96 |

*Difference*, in millimetres:

| load | the Moon | Earth |
|---|---|---|
| 1 | -198.158 | +850.148 *(moved up)* |
| 2 | -197.716 | +927.523 *(moved up)* |
| 3 | -94.577 | +973.921 *(moved up)* |
| 4 | +16.238 *(moved up)* | +801.055 *(moved up)* |
| 5 | -91.047 | +638.502 *(moved up)* |
| 6 | -10.348 *(moved up)* | -7.586 *(moved down)* |
| **lowest to highest** | **214.396** | **981.507** |
| *the same, for the height KSP computes* | *1.361* | *0.087* |

The workaround ran at all 12 loads and moved the craft at 8 of them: on the Moon up by 0.130 and 0.104 m; on Earth up
by 0.729, 0.806, 0.852, 0.680 and 0.517 m, and down by 0.127 m. At the four others, the craft came back less than 10 cm
off and was left where it was. *Moved* and *Difference* carry the move: the ground under the craft came back somewhere
else at each load, over 214 mm on the Moon and 982 mm on Earth.

## With this mod

The same saves, the same protocol; this mod is the only difference. Its `KSP.log` has `[NMW/Terrain] Terrain fix
installed`, then the Moon and Earth `terrain placed in double precision`; the safeguard, which leaves the terrain of a
body as stock builds it when a correction is too large to be a rounding error, never fired.

*Moved*, in millimetres:

| load | the Moon | Earth |
|---|---|---|
| 1 | +0.323 | -0.021 |
| 2 | +0.169 | +0.226 |
| 3 | +0.034 | +0.313 |
| 4 | +0.146 | +0.234 |
| 5 | +0.243 | +0.301 |
| 6 | +0.387 | +0.245 |

*On rails* and *Settled*:

| series | loads | distance to the centre | float step there | spread of *On rails* | spread of *Settled* | in steps |
|---|---|---|---|---|---|---|
| the Moon | 6 | 1,744.4 km | 125 mm | 0.000 mm | 0.353 mm | 0.00 |
| Earth | 6 | 6,371.1 km | 500 mm | 0.000 mm | 0.334 mm | 0.00 |

*Difference*, in millimetres:

| load | the Moon | Earth |
|---|---|---|
| 1 | -113.451 | +121.957 |
| 2 | -113.510 | +122.187 |
| 3 | -113.473 | +122.093 |
| 4 | -113.451 | +122.130 |
| 5 | -113.519 | +122.295 |
| 6 | -113.538 | +122.345 |
| **lowest to highest** | **0.087** | **0.388** |
| *the same, for the height KSP computes* | *0.001* | *0.040* |

The workaround ran at all 12 loads, as without this mod, and moved the craft at none: no `Moving Vessel` line in
`KSP.log`. The ground comes back within 0.388 mm and the craft within 0.353 mm, a few thousandths of the 10 cm the
workaround acts on. What is left of *Difference*, −114 mm on the Moon and +122 mm on Earth, is the same at every load:
the collision mesh of flat triangles against the height KSP computes, not a move
([Checking the ground: loading the same save](../../checking/loading.md#what-the-measurements-say)).

The workaround may well have other uses, outside the scope of this mod: it is left in place, and does not get in the
way.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods, those of other authors at the latest version it
offers on the day of the run, which `extract.py` reads in `KSP.log`. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock install,
kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/terrain/automation/`](../../../../../ksp-auto-tests/ground/terrain/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `terrain-rss`, and the saves made by hand put into it | `_setup` | `python setup.py --step 1` |
| The saves saved again with this mod | `_setup` | `python setup.py --step 3` |
| The install: Real Solar System, without this mod or with it | `the-ground-workaround` | `python setup.py --install rss-stock` (or `rss-fix`) |
| The protocol, on the same install | `the-ground-workaround` | `python run.py --install rss-stock --log reloads-rss-stock.log.gz > reloads-rss-stock.txt` |

`run.py` prints a raw log: one section per load, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables of this page, and `validate.py --install rss-stock` (or `rss-fix`) checks what
this page says of them, one PASS or FAIL per claim: that the craft is landed and the workaround runs at every load;
without this mod, that the ground spreads over more than a tenth of a float step on both worlds; with it, that the
workaround moves the craft at no load, that the ground stays within 0.5 mm and the craft within a tenth of a float
step, and that this mod placed the terrain of both bodies without its safeguard firing. Each script tells how to run
it. A run takes six to nine minutes. Step 3 of `_setup`, which makes the saves again, is told on
[the loading page](../../checking/loading.md#played-by-a-script).

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/terrain/non-regression/real-solar-system/the-ground-workaround/`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/the-ground-workaround/):

- the saves: [`terrain-the-ground-workaround-moon.sfs.zip`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/the-ground-workaround/terrain-the-ground-workaround-moon.sfs.zip),
  [`terrain-the-ground-workaround-earth.sfs.zip`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/the-ground-workaround/terrain-the-ground-workaround-earth.sfs.zip),
  made by hand, and [`terrain-the-ground-workaround-save-again-moon.sfs.zip`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/the-ground-workaround/terrain-the-ground-workaround-save-again-moon.sfs.zip),
  [`terrain-the-ground-workaround-save-again-earth.sfs.zip`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/the-ground-workaround/terrain-the-ground-workaround-save-again-earth.sfs.zip),
  saved again with this mod, which the runs load;
- saving them again: the journal of step 3 of `_setup`,
  [`rss-save-again.txt`](../../../../../ksp-auto-tests/ground/terrain/checking/loading/rss-save-again.txt),
  [`rss-save-again.log.gz`](../../../../../ksp-auto-tests/ground/terrain/checking/loading/rss-save-again.log.gz);
- without this mod: [`reloads-rss-stock.txt`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/the-ground-workaround/reloads-rss-stock.txt),
  [`reloads-rss-stock.log.gz`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/the-ground-workaround/reloads-rss-stock.log.gz);
- this mod as installed: [`reloads-rss-fix.txt`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/the-ground-workaround/reloads-rss-fix.txt),
  [`reloads-rss-fix.log.gz`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/the-ground-workaround/reloads-rss-fix.log.gz).
