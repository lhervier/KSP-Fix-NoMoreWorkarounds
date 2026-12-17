# The runs: Construction Panel Hover

Part of [No More Workarounds](../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Panel Hover Fix](../../../docs/construction/construction-panel-hover/README.md): the saves, the scripts
and the `KSP.log` of every session, without this mod and with it. The scripts are in [`automation/`](automation).

## The scripts

The page is played by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `construction-panel-hover`, puts the save made without this mod into it
(step 1) and saves it again with this mod (step 2, `run-/extract-/validate-save-again.py`);
`automation/over-the-window/` holds `setup.py`, `run.py`, `extract.py` and `validate.py`, and
`constructionpanelhover.py` what they share. Two installs: `stock` and `fix` (`automation/mods-stock.txt`,
`mods-fix.txt`); with this mod, the setup of the page sets `logLevel = Debug` in its `ConstructionPanelHover` node.

The scripts read the part held in EVA construction mode, whether it shows, whether the game would place it, and the
colliders it is listed as touching (`EVAConstructionModeEditor`, by `get_member` of KSP-Util-MCPServer), the parts of
each craft (`list_parts`), and the loaded vessels (`list_vessels`). `construction_tool` opens the construction panel
and picks the Place tool, `part_menu` opens Bill's part action window and drags it, `read_inventories` says where its
inventory and the jetpack lie, `mouse_click` and `mouse_move` do the rest. `KSP.log` is read for what this mod writes.

## A part hidden while it touches another

[Checking a part hidden while it touches another](../../../docs/construction/construction-panel-hover/checking/over-the-window.md).
In [`checking/over-the-window/`](checking/over-the-window):

- the save made without this mod, the one of the page of the fix:
  [`construction-panel-hover-over-the-window.sfs.zip`](checking/over-the-window/construction-panel-hover-over-the-window.sfs.zip),
  Bill on EVA on Kerbin, next to a rover without wheels, a jetpack in his inventory, Jebediah nearby;
- the save made again with this mod, which both installs load:
  [`construction-panel-hover-over-the-window-save-again.sfs.zip`](checking/over-the-window/construction-panel-hover-over-the-window-save-again.sfs.zip),
  and the run that made it, `save-again` (`.txt`, `.log.gz`);
- the runs, a raw log and a `KSP.log` per install: `over-the-window-stock`, `over-the-window-fix` (`.txt`, `.log.gz`).
