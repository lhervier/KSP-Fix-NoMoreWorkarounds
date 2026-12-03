# The runs: Lone Part Mass

Part of [No More Workarounds](../../../README.md#stock-workarounds-squads-own-taken-out),
[Lone Part Mass](../../../docs/stock-workarounds/lone-parts/README.md): the saves, the scripts and the `KSP.log` of
every session ([filtered](../../common/ground/README.md)), on stock, with this mod and one of its settings turned off,
and with this mod as installed. The scripts are in [`automation/`](automation):

- [`_setup/setup.py`](automation/_setup/setup.py) makes the sandbox game `lone-parts` in the install of `KSPDIR`,
  puts into it the saves made by hand (`lone-parts-mun-1`, `lone-parts-runway`), then makes `lone-parts-mun-2` on
  stock and `lone-parts-mun-3` with this mod, each checked by its validation before the next;
- one folder per page, [`loading/`](automation/loading), [`runway/`](automation/runway) and
  [`wheel-drop/`](automation/wheel-drop), each with the same four scripts: `setup.py --install stock|fix` (the mods of
  [`mods-stock.txt`](automation/mods-stock.txt) or [`mods-fix.txt`](automation/mods-fix.txt), and the
  [`settings.cfg`](../../settings.cfg) of the tests), `run.py` (plays the protocol, prints its raw log), `extract.py`
  (the tables of the page, as Markdown) and `validate.py` (one PASS or FAIL per claim of the page);
- [`loneparts.py`](automation/loneparts.py), what they share.

KSP 1.12.5 on Windows, played in French, `GameData` holding Harmony, ModuleManager, KSP Community Fixes
1.41.1, KSP Diag - Landed Vessel, KSP-Util-MCPServer, and this mod or not. Each configuration is a single
session of KSP. Unzip a save into the folder of a sandbox game and load it from that game.

## Loading the same save

Three saves, each made from the one before: [`lone-parts-mun-1.sfs.zip`](checking/loading/lone-parts-mun-1.sfs.zip)
(the crane), [`lone-parts-mun-2.sfs.zip`](checking/loading/lone-parts-mun-2.sfs.zip) (the parts set down, on stock),
[`lone-parts-mun-3.sfs.zip`](checking/loading/lone-parts-mun-3.sfs.zip) (saved again with this mod). Read in
[Checking parts lying alone: loading the same save](../../../docs/stock-workarounds/lone-parts/checking/loading.md),
which tells which script plays each step, and how to extract and validate its results. In
[`checking/loading/`](checking/loading/), the raw log each script printed (`.txt`) and the `KSP.log` of its session
(`.log.gz`):

- the parts set down, on stock, by [`_setup/run-set-down.py`](automation/_setup/run-set-down.py): `set-down`;
- saved again with this mod, by [`_setup/run-save-again.py`](automation/_setup/run-save-again.py): `save-again`;
- ten loads by [`loading/run.py`](automation/loading/run.py), on stock: `loads-stock`; with this mod as installed:
  `loads-fix`.

The save of an earlier campaign, [`lone-parts-mun.sfs.zip`](checking/loading/lone-parts-mun.sfs.zip), and the
[`loading-fix.log.gz`](checking/loading/loading-fix.log.gz) of its session stay for the pages that still read them.

## A wheel dropped in EVA construction

The first save of loading the same save, [`lone-parts-mun-1.sfs.zip`](checking/loading/lone-parts-mun-1.sfs.zip):
a wheel taken off the crane and set down, five drops on stock and five with this mod, by
[`wheel-drop/run.py`](automation/wheel-drop/run.py). Read
in [Checking parts lying alone: a wheel dropped in EVA construction](../../../docs/stock-workarounds/lone-parts/checking/wheel-drop.md).
In [`checking/wheel-drop/`](checking/wheel-drop/): `drops-stock` and `drops-fix`, the raw log (`.txt`) and the
`KSP.log` (`.log.gz`) of each run.

The save of an earlier campaign, [`wheel-drop-mun.sfs.zip`](checking/wheel-drop/wheel-drop-mun.sfs.zip), stays for
the film of the README.

## On the runway

[`lone-parts-runway.sfs.zip`](checking/runway/lone-parts-runway.sfs.zip), made around the rover of
[`Diag2-Rover.craft`](checking/runway/Diag2-Rover.craft), loaded ten times on stock and ten times with this mod by
[`runway/run.py`](automation/runway/run.py). Read in
[Checking parts lying alone: on the runway](../../../docs/stock-workarounds/lone-parts/checking/runway.md). In
[`checking/runway/`](checking/runway/): `loads-stock` and `loads-fix`, the raw log (`.txt`) and the `KSP.log`
(`.log.gz`) of each run.

## A landing leg set down alone

[`landing-leg-kerbin.sfs.zip`](limits/landing-leg/landing-leg-kerbin.sfs.zip) and
[`landing-leg-minmus.sfs.zip`](limits/landing-leg/landing-leg-minmus.sfs.zip), a leg set down by hand in EVA construction,
without this fix, with it, and with it and Damper Bounce. Read in
[A landing leg set down alone](../../../docs/stock-workarounds/lone-parts/limits/stock/a-landing-leg-set-down-alone.md).
