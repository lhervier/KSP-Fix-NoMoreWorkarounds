# The runs: Wheel Clearance

Part of [No More Workarounds](../../../README.md#off-rails),
[Wheel Clearance Fix](../../../docs/off-rails/wheel-clearance/README.md): the saves, the scripts and the `KSP.log` of
every session, with ReStock, without this mod and with it. The scripts are in [`automation/`](automation).

## The scripts

`automation/_setup/setup.py` makes the game `wheel-clearance` and puts the three saves into it; no save is made again
with this mod, which would hold a rover already set down. `automation/contract-rover/` (Checked) and
`automation/broken-wheels/` (a non-regression test) each hold `setup.py`, `run.py`, `extract.py` and `validate.py`, and
`wheelclearance.py` what they share. Two installs, both with ReStock: `restock-stock` and `restock-fix`
(`automation/mods-restock-stock.txt`, `mods-restock-fix.txt`); with this mod, the setup of the page sets
`logLevel = Debug` in its `WheelClearance` node. The pages tell how to run them.

The scripts load a save and touch nothing: they sample the rover (`sample_members` of KSP-Util-MCPServer), and read
`KSP.log` for how far KSP moved it up and for what this mod writes.

## A contract's rover with ReStock

[Checking a contract's rover with ReStock](../../../docs/off-rails/wheel-clearance/checking/contract-rover.md). In
[`checking/contract-rover/`](checking/contract-rover):

- the save: [`wheel-clearance-contract-rover.sfs.zip`](checking/contract-rover/wheel-clearance-contract-rover.sfs.zip),
  the unfinished rover of a contract on Minmus, never loaded;
- the runs, a raw log and a `KSP.log` per install: `contract-rover-restock-stock`, `contract-rover-restock-fix`
  (`.txt`, `.log.gz`).

## A rover with broken wheels

[A rover with broken wheels](../../../docs/off-rails/wheel-clearance/non-regression/restock/broken-wheels.md), a
non-regression test. In [`non-regression/restock/broken-wheels/`](non-regression/restock/broken-wheels):

- the saves: `wheel-clearance-one-broken-wheel`, `wheel-clearance-four-broken-wheels` (`.sfs.zip`), the same rover, its
  wheels broken in the save;
- the runs: `broken-wheels-restock-stock`, `broken-wheels-restock-fix` (`.txt`, `.log.gz`).
