# The runs: Construction Drift

Part of [No More Workarounds](../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Drift](../../../docs/construction/construction-drift/README.md): the saves, the scripts and the
`KSP.log` of every session, without this mod and with it. The scripts are in [`automation/`](automation).

## The scripts

The pages are played by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `construction-drift`, puts the saves made by hand into it (step 1) and
saves them again with this mod (steps 2 to 4, `run-/extract-/validate-save-again.py`); `automation/translate/`,
`automation/rotate/` and `automation/attach/` each hold `setup.py`, `run.py`, `extract.py` and `validate.py`, and
`constructiondrift.py` what they share. Two installs: `stock` and `fix` (`automation/mods-stock.txt`, `mods-fix.txt`);
with this mod, the setup of the page sets `logLevel = Debug` in its `ConstructionDrift` node. Each page tells how to
run them.

The scripts read how the edited part sits on the part it hangs from, and the tilt of that part (`locate_part` of
KSP-Util-MCPServer), and how far a gizmo moved the part (`construction_gizmo`), and which parts the arm holds
(`list_parts`: an attached part is a new one). `KSP.log` is read for what this mod writes.

## A part moved at the end of a sagging arm

[Checking the drift: a part moved at the end of a sagging arm](../../../docs/construction/construction-drift/checking/translate.md).
In [`checking/translate/`](checking/translate):

- the craft of the arm, [`Flex-Arm.craft`](checking/translate/Flex-Arm.craft), and the save made by hand, on stock:
  [`construction-drift-translate.sfs.zip`](checking/translate/construction-drift-translate.sfs.zip), the arm on the launch pad of
  Kerbin, Bill Kerman on EVA under it;
- the save made again with this mod, which both installs load:
  [`construction-drift-translate-save-again.sfs.zip`](checking/translate/construction-drift-translate-save-again.sfs.zip), and the
  run that made it, `save-again` (`.txt`, `.log.gz`);
- the runs, a raw log and a `KSP.log` per install: `translate-stock`, `translate-fix` (`.txt`, `.log.gz`).

## A part rotated at the end of a sagging arm

[Checking the drift: a part rotated at the end of a sagging arm](../../../docs/construction/construction-drift/checking/rotate.md).
In [`checking/rotate/`](checking/rotate):

- the craft of the arm, [`Flex-Arm.craft`](checking/rotate/Flex-Arm.craft), and the save made by hand, on stock, the
  one of the move under another name:
  [`construction-drift-rotate.sfs.zip`](checking/rotate/construction-drift-rotate.sfs.zip);
- the save made again with this mod, which both installs load:
  [`construction-drift-rotate-save-again.sfs.zip`](checking/rotate/construction-drift-rotate-save-again.sfs.zip), and
  the run that made it, `save-again` (`.txt`, `.log.gz`);
- the runs, a raw log and a `KSP.log` per install: `rotate-stock`, `rotate-fix` (`.txt`, `.log.gz`).

## A part attached again at the end of a sagging arm

[Checking the drift: a part attached again at the end of a sagging arm](../../../docs/construction/construction-drift/checking/attach.md).
In [`checking/attach/`](checking/attach):

- the craft of the arm, [`Flex-Arm.craft`](checking/attach/Flex-Arm.craft), and the save made by hand, on stock, the
  one of the move under another name:
  [`construction-drift-attach.sfs.zip`](checking/attach/construction-drift-attach.sfs.zip);
- the save made again with this mod, which both installs load:
  [`construction-drift-attach-save-again.sfs.zip`](checking/attach/construction-drift-attach-save-again.sfs.zip), and
  the run that made it, `save-again` (`.txt`, `.log.gz`);
- the runs, a raw log and a `KSP.log` per install: `attach-stock`, `attach-fix` (`.txt`, `.log.gz`).
