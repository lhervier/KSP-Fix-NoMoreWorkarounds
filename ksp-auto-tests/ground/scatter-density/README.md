# The runs: Scatter Density

Part of [No More Workarounds](../../../README.md#ground), [Ground](../../../docs/ground/README.md),
[Scatter Density](../../../docs/ground/scatter-density/README.md): the save, the scripts and the `KSP.log` of every
session, without this mod and with it. The scripts are in [`automation/`](automation).

## Back from a beach

[Checking the scatter density: back from a beach](../../../docs/ground/scatter-density/checking/back-from-a-beach.md),
played by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `scatter-density` and puts the save into it,
`automation/back-from-a-beach/` holds `setup.py`, `run.py`, `extract.py` and `validate.py`, and `scatterdensity.py`
what they share. Two installs: `stock` and `fix` (`automation/mods-stock.txt`, `mods-fix.txt`), with KSP Diag -
Scatter. The page tells how to run them.

[KSP Diag - Scatter](https://github.com/lhervier/KSP-Diag-Scatter) lists the ten objects of scatter nearest to the
craft, each named after its quad, its kind and its rank in its holder; `run.py` reads that list at each stop, and it
goes into the raw log as the tool returns it. `KSP.log` is only read for what this mod writes and for the versions.

In [`checking/back-from-a-beach/`](checking/back-from-a-beach):

- the save: [`scatter-density-back-from-a-beach.sfs.zip`](checking/back-from-a-beach/scatter-density-back-from-a-beach.sfs.zip),
  a copy of the scatter's [`scatter-loading-kerbin`](../scatter/checking/loading/scatter-loading-kerbin.sfs.zip), a
  single Mk1 command pod landed on Kerbin, about 8 km north-west of the KSC, where the scatter is grass and trees;
- the runs, a raw log and a `KSP.log` per install: `beach-stock`, `beach-fix` (`.txt`, `.log.gz`).
