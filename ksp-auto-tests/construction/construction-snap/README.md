# The runs: Construction Snap

Part of [No More Workarounds](../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Snap](../../../docs/construction/construction-snap/README.md): the saves, the scripts and the
`KSP.log` of every session, without this mod and with it. The scripts are in [`automation/`](automation).

## The scripts

Both pages are played by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `construction-snap`, puts the saves made by hand into it (step 1) and
saves each again with this mod (steps 2 and 3, `run-/extract-/validate-save-again.py`); `automation/click/` and `automation/two-arms/` each hold `setup.py`,
`run.py`, `extract.py` and `validate.py`, and `constructionsnap.py` what they share. Two installs: `stock` and `fix`
(`automation/mods-stock.txt`, `mods-fix.txt`); with this mod, the setup of the page sets `logLevel = Debug` in its
`ConstructionSnap` node. The pages tell how to run them.

The scripts read how far a click moved or turned the part (`construction_gizmo` of KSP-Util-MCPServer), and how the
part sits on the part it hangs from (`locate_part`); `construction_tool` switches its gizmo to Absolute. `KSP.log` is read for what this mod
writes.

## A click on a handle in Absolute mode

[Checking the snapping: a click on a handle in Absolute mode](../../../docs/construction/construction-snap/checking/click.md).
In [`checking/click/`](checking/click):

- the craft of the arm, [`Flex-Arm.craft`](checking/click/Flex-Arm.craft), the one of Construction Drift, and the
  save made by hand, on stock: [`construction-snap-click.sfs.zip`](checking/click/construction-snap-click.sfs.zip),
  the arm on the launch pad of Kerbin, Bill Kerman on EVA under it;
- the save made again with this mod, which both installs load:
  [`construction-snap-click-save-again.sfs.zip`](checking/click/construction-snap-click-save-again.sfs.zip), and the
  run that made it, `save-again` (`.txt`, `.log.gz`);
- the runs, a raw log and a `KSP.log` per install: `click-stock`, `click-fix` (`.txt`, `.log.gz`).

## Two arms sagging each its own way

[Checking the snapping: two arms sagging each its own way](../../../docs/construction/construction-snap/checking/two-arms.md).
In [`checking/two-arms/`](checking/two-arms):

- the craft, [`Flex-Arms.craft`](checking/two-arms/Flex-Arms.craft), two arms of two girders out of the same hub, and
  the save made by hand, on stock:
  [`construction-snap-two-arms.sfs.zip`](checking/two-arms/construction-snap-two-arms.sfs.zip), the vessel on the
  launch pad of Kerbin, Bill Kerman on EVA north of it;
- the save made again with this mod, which both installs load:
  [`construction-snap-two-arms-save-again.sfs.zip`](checking/two-arms/construction-snap-two-arms-save-again.sfs.zip),
  and the run that made it, `save-again` (`.txt`, `.log.gz`);
- the runs, a raw log and a `KSP.log` per install: `two-arms-stock`, `two-arms-fix` (`.txt`, `.log.gz`).
