# The runs: Suspension Colliders

Part of [No More Workarounds](../../../README.md#wheels),
[Suspension Colliders](../../../docs/wheels/suspension-colliders/README.md): the script, its output and the `KSP.log` of
every session ([filtered](../../common/ground/README.md)), on stock, with this mod and every fix turned off but Lone
Part Mass, with this mod and this fix turned off, and with this mod as installed. The script is in
[`automation/`](automation).

KSP 1.12.5 on Windows, played in French, `GameData` holding Harmony, ModuleManager, KSP Community Fixes 1.41.1,
KSP-Util-MCPServer, KSP Diag - Suspension, KSP Diag - Landed Vessel, and this mod or not. Each configuration is a
single session of KSP, which played both saves.

## A lone wheel on the runway

The save of [parts lying alone on the runway](../../stock-workarounds/lone-parts/checking/runway/lone-parts-runway.sfs.zip),
played three times for each wheel by [`run-lone-wheel-rest.py`](automation/run-lone-wheel-rest.py). Read in
[A lone wheel on the runway](../../../docs/wheels/suspension-colliders/checked/a-lone-wheel-on-the-runway.md).

- on stock: [`stock.log.gz`](checked/lone-wheel-runway/stock.log.gz),
  [`stock-script.txt`](checked/lone-wheel-runway/stock-script.txt);
- with every fix off but Lone Part Mass: [`lone-part-mass-only.log.gz`](checked/lone-wheel-runway/lone-part-mass-only.log.gz),
  [`lone-part-mass-only-script.txt`](checked/lone-wheel-runway/lone-part-mass-only-script.txt);
- with `enabled = false` in the `SuspensionColliders` node:
  [`no-suspension-colliders.log.gz`](checked/lone-wheel-runway/no-suspension-colliders.log.gz),
  [`no-suspension-colliders-script.txt`](checked/lone-wheel-runway/no-suspension-colliders-script.txt);
- as installed: [`fix.log.gz`](checked/lone-wheel-runway/fix.log.gz),
  [`fix-script.txt`](checked/lone-wheel-runway/fix-script.txt).

The same sessions played the save of [parts lying alone on the Mun](../../stock-workarounds/lone-parts/checking/loading/lone-parts-mun.sfs.zip):
[`stock-script.txt`](checked/lone-wheel-mun/stock-script.txt),
[`no-suspension-colliders-script.txt`](checked/lone-wheel-mun/no-suspension-colliders-script.txt),
[`fix-script.txt`](checked/lone-wheel-mun/fix-script.txt).
