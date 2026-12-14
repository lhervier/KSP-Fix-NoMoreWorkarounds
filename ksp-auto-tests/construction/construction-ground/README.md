# The runs: Construction Ground

Part of [No More Workarounds](../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Ground](../../../docs/construction/construction-ground/README.md): the saves, the scripts and the
`KSP.log` of every session, without this mod and with it. The scripts are in [`automation/`](automation).

## The scripts

Both pages are played by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `construction-ground`, puts the saves made by hand into it (step 1) and
saves each again with this mod (steps 2 and 3, `run-/extract-/validate-save-again.py`); `automation/move/` and
`automation/rotate/` each hold `setup.py`, `run.py`, `extract.py` and `validate.py`, and `constructionground.py` what
they share. Two installs: `stock` and `fix` (`automation/mods-stock.txt`, `mods-fix.txt`); with this mod, the setup of
a page sets `logLevel = Debug` in its `ConstructionGround` node. The pages tell how to run them.

The scripts read the tilt of every part of the base (`locate_part` of KSP-Util-MCPServer), how far a gizmo moved or
turned the segment (`construction_gizmo`), and where the anchor comes back at a load
([KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel)). `KSP.log` is read for what this mod
writes.

## Moving a part into the ground

[Checking the ground: moving a part into it](../../../docs/construction/construction-ground/checking/move.md). In
[`checking/move/`](checking/move):

- the save made by hand, on stock: [`construction-ground-move.sfs.zip`](checking/move/construction-ground-move.sfs.zip),
  a ground anchor on Minmus and three Modular Girder Segments on it, Bill Kerman on EVA by it, the pod and storage unit
  he came with;
- the save made again with this mod, which both installs load:
  [`construction-ground-move-save-again.sfs.zip`](checking/move/construction-ground-move-save-again.sfs.zip), and the
  run that made it, `save-again` (`.txt`, `.log.gz`);
- the runs, a raw log and a `KSP.log` per install: `move-stock`, `move-fix` (`.txt`, `.log.gz`).

## Turning a part into the ground

[Checking the ground: turning a part into it](../../../docs/construction/construction-ground/checking/rotate.md). In
[`checking/rotate/`](checking/rotate):

- the save made by hand, a copy of the one of the move, the pages being independent:
  [`construction-ground-rotate.sfs.zip`](checking/rotate/construction-ground-rotate.sfs.zip);
- the save made again with this mod, which both installs load:
  [`construction-ground-rotate-save-again.sfs.zip`](checking/rotate/construction-ground-rotate-save-again.sfs.zip),
  and the run that made it, `save-again` (`.txt`, `.log.gz`);
- the runs, a raw log and a `KSP.log` per install: `rotate-stock`, `rotate-fix` (`.txt`, `.log.gz`).
