# The runs: Construction Collider

Part of [No More Workarounds](../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Collider Fix](../../../docs/construction/construction-collider/README.md): the saves, the scripts and the
`KSP.log` of every session, without this mod and with it. The scripts are in [`automation/`](automation).

## The scripts

The page is played by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `construction-collider`, puts the save made on stock into it (step 1) and
saves it again with this mod (step 2, `run-/extract-/validate-save-again.py`); `automation/tool-switch/` holds
`setup.py`, `run.py`, `extract.py` and `validate.py`, and `constructioncollider.py` what they share. Two installs:
`stock` and `fix` (`automation/mods-stock.txt`, `mods-fix.txt`); with this mod, the setup of the page sets
`logLevel = Debug` in its `ConstructionCollider` node. The page tells how to run them.

The scripts read how many of a foot's colliders are triggers, and how far the pod leans (`locate_part` of
KSP-Util-MCPServer); `construction_tool` opens the construction panel and picks its tools, `mouse_click` clicks the
foot, `walk_to` walks Bill. `KSP.log` is read for what this mod writes.

## A foot switched between tools

[Checking a foot switched between tools](../../../docs/construction/construction-collider/checking/tool-switch.md).
In [`checking/tool-switch/`](checking/tool-switch):

- the save made on stock, the one of the GIF of the page of the fix:
  [`construction-collider-tool-switch.sfs.zip`](checking/tool-switch/construction-collider-tool-switch.sfs.zip), the
  stand of girders on Minmus, Bill Kerman on EVA next to it;
- the save made again with this mod, which both installs load:
  [`construction-collider-tool-switch-save-again.sfs.zip`](checking/tool-switch/construction-collider-tool-switch-save-again.sfs.zip),
  and the run that made it, `save-again` (`.txt`, `.log.gz`);
- the runs, a raw log and a `KSP.log` per install: `tool-switch-stock`, `tool-switch-fix` (`.txt`, `.log.gz`).
