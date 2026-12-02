# The runs: Lone Part Mass

Part of [No More Workarounds](../../../README.md#stock-workarounds-squads-own-taken-out),
[Lone Part Mass](../../../docs/stock-workarounds/lone-parts/README.md): the saves, the scripts and the `KSP.log` of
every session ([filtered](../../common/ground/README.md)), on stock, with this mod and one of its settings turned off,
and with this mod as installed. The scripts are in [`automation/`](automation).

KSP 1.12.5 on Windows, played in French, `GameData` holding Harmony, ModuleManager, KSP Community Fixes
1.41.1, KSP Diag - Landed Vessel, KSP-Util-MCPServer, and this mod or not. Each configuration is a single
session of KSP. Unzip a save into the folder of a sandbox game and load it from that game.

## Loading the same save

[`lone-parts-mun.sfs.zip`](checking/loading/lone-parts-mun.sfs.zip), loaded ten times per configuration by
[`run-lone-parts.py`](automation/run-lone-parts.py). Read in
[Checking parts lying alone: loading the same save](../../../docs/stock-workarounds/lone-parts/checking/loading.md).

- on stock: [`loading-stock.log.gz`](checking/loading/loading-stock.log.gz),
  [`loading-stock-script.txt`](checking/loading/loading-stock-script.txt),
  [`loading-stock-lines.json`](checking/loading/loading-stock-lines.json);
- with `enabled = false` in the `Terrain` node: [`loading-no-terrain.log.gz`](checking/loading/loading-no-terrain.log.gz),
  [`loading-no-terrain-script.txt`](checking/loading/loading-no-terrain-script.txt),
  [`loading-no-terrain-lines.json`](checking/loading/loading-no-terrain-lines.json);
- with `enabled = false` in the `LonePartMass` node: [`loading-no-lone-part-mass.log.gz`](checking/loading/loading-no-lone-part-mass.log.gz),
  [`loading-no-lone-part-mass-script.txt`](checking/loading/loading-no-lone-part-mass-script.txt),
  [`loading-no-lone-part-mass-lines.json`](checking/loading/loading-no-lone-part-mass-lines.json);
- as installed: [`loading-fix.log.gz`](checking/loading/loading-fix.log.gz),
  [`loading-fix-script.txt`](checking/loading/loading-fix-script.txt),
  [`loading-fix-lines.json`](checking/loading/loading-fix-lines.json).

## A wheel dropped in EVA construction

[`wheel-drop-kerbin.sfs.zip`](checking/wheel-drop/wheel-drop-kerbin.sfs.zip) and
[`wheel-drop-mun.sfs.zip`](checking/wheel-drop/wheel-drop-mun.sfs.zip), five drops per configuration by
[`run-wheel-drop.py`](automation/run-wheel-drop.py). Read in
[Checking parts lying alone: a wheel dropped in EVA construction](../../../docs/stock-workarounds/lone-parts/checking/wheel-drop.md).
In [`checking/wheel-drop/`](checking/wheel-drop/), for each body (`kerbin`, `mun`) and each configuration
(`stock`, `no-lone-part-mass`, `fix`): `wheel-drop-<body>-<configuration>.log.gz`, `-script.txt` and
`-lines.json`.

## On the runway

[`lone-parts-runway.sfs.zip`](checking/runway/lone-parts-runway.sfs.zip), made around the rover of
[`Diag2-Rover.craft`](checking/runway/Diag2-Rover.craft), loaded ten times per configuration by
[`run-lone-parts.py`](automation/run-lone-parts.py). Read in
[Checking parts lying alone: on the runway](../../../docs/stock-workarounds/lone-parts/checking/runway.md). In
[`checking/runway/`](checking/runway/), for each configuration (`stock`, `no-lone-part-mass`, `fix`):
`runway-<configuration>.log.gz`, `-script.txt` and `-lines.json`.

## A landing leg set down alone

[`landing-leg-kerbin.sfs.zip`](limits/landing-leg/landing-leg-kerbin.sfs.zip) and
[`landing-leg-minmus.sfs.zip`](limits/landing-leg/landing-leg-minmus.sfs.zip), a leg set down by hand in EVA construction,
without this fix, with it, and with it and Damper Bounce. Read in
[A landing leg set down alone](../../../docs/stock-workarounds/lone-parts/limits/stock/a-landing-leg-set-down-alone.md).
