# The runs: Construction Drift

Part of [No More Workarounds](../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Drift](../../../docs/construction/construction-drift/README.md): the saves, the scripts and the
`KSP.log` of every session, without this mod and with it. The scripts are in [`automation/`](automation).

## The scripts

The page is played by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `construction-drift`, puts the save made by hand into it (step 1) and
saves it again with this mod (step 2, `run-/extract-/validate-save-again.py`); `automation/edit/` holds `setup.py`,
`run.py`, `extract.py` and `validate.py`, and `constructiondrift.py` what they share. Two installs: `stock` and `fix`
(`automation/mods-stock.txt`, `mods-fix.txt`); with this mod, the setup of the page sets `logLevel = Debug` in its
`ConstructionDrift` node. The page tells how to run them.

The scripts read how the edited part sits on the part it hangs from, and the tilt of that part (`locate_part` of
KSP-Util-MCPServer), and how far a gizmo moved the part (`construction_gizmo`). `KSP.log` is read for what this mod
writes.

## A part edited at the end of a sagging arm

[Checking the drift: a part edited at the end of a sagging arm](../../../docs/construction/construction-drift/checking/edit.md).
In [`checking/edit/`](checking/edit):

- the craft of the arm, [`Flex-Arm.craft`](checking/edit/Flex-Arm.craft), and the save made by hand, on stock:
  [`construction-drift-edit.sfs.zip`](checking/edit/construction-drift-edit.sfs.zip), the arm on the launch pad of
  Kerbin, Bill Kerman on EVA under it;
- the save made again with this mod, which both installs load:
  [`construction-drift-edit-save-again.sfs.zip`](checking/edit/construction-drift-edit-save-again.sfs.zip), and the
  run that made it, `save-again` (`.txt`, `.log.gz`);
- the runs, a raw log and a `KSP.log` per install: `edit-stock`, `edit-fix` (`.txt`, `.log.gz`).
