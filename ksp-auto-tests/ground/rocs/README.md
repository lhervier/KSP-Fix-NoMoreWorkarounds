# The runs: Rocs

Part of [No More Workarounds](../../../README.md#ground), [Ground](../../../docs/ground/README.md),
[Rocs](../../../docs/ground/rocs/README.md): the saves, the scripts and the `KSP.log` of every session, without this
mod and with it. The scripts are in [`automation/`](automation).

## Loading the same save

[Checking the ROCs: loading the same save](../../../docs/ground/rocs/checking/loading.md), played by the scripts of
[`automation/`](automation), on the model of every page "played by a script": `automation/_setup/setup.py` makes the
game `rocs`, puts the save made by hand into it (step 1) and saves it again with this mod (step 2,
`run-/extract-/validate-save-again.py`); `automation/loading/` holds `setup.py`, `run.py`, `extract.py` and
`validate.py`, and `rocs.py` what they share. Two installs: `stock` and `fix` (`automation/mods-stock.txt`,
`mods-fix.txt`). The page tells how to run them.

The protocol is the loading protocol of the ground, with its instruments, KSP Diag - Landed Vessel and KSP Diag -
Terrain Height, and its tables: `rocs.py` takes them from
[`../terrain/automation/terrain.py`](../terrain/automation/terrain.py), on a kerbal standing on a stone instead of a
craft on bare ground. `KSP.log` is read for what this mod writes and for the loads KSP moved the kerbal itself.

In [`checking/loading/`](checking/loading):

- the save made by hand: [`rocs-loading.sfs.zip`](checking/loading/rocs-loading.sfs.zip), Jebediah Kerman standing on
  a small Mun stone, the pod Jebediah stepped out of 6 m away; made with this mod's terrain fix, without its fix of the
  surface features;
- the save made again with this mod, which both installs load:
  [`rocs-loading-save-again.sfs.zip`](checking/loading/rocs-loading-save-again.sfs.zip), and the run that made it,
  `save-again` (`.txt`, `.log.gz`);
- the runs, a raw log and a `KSP.log` per install: `loads-stock`, `loads-fix` (`.txt`, `.log.gz`).
