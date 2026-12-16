# The runs: Construction Air Walk

Part of [No More Workarounds](../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Air Walk Fix](../../../docs/construction/construction-air-walk/README.md): the saves, the scripts and
the `KSP.log` of every session, without this mod and with it. The scripts are in [`automation/`](automation).

## The scripts

The page is played by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `construction-air-walk`, puts the save made without this mod into it
(step 1) and saves it again with this mod (step 2, `run-/extract-/validate-save-again.py`); `automation/walk-off/`
(Checked) and `automation/walking-along-the-crane/` (a non-regression test) each hold `setup.py`, `run.py`,
`extract.py` and `validate.py`, and `constructionairwalk.py` what they share; both load the same save. Two
installs: `stock` and `fix` (`automation/mods-stock.txt`, `mods-fix.txt`); with this mod, the setup of the page sets
`logLevel = Debug` in its `ConstructionAirWalk` node. The page tells how to run them.

The scripts read, on the kerbal's part, the count the game keeps of his contact with the solar panel he stands on
(`Part.currentCollisions`), whether he counts as landed and his height above the ground (`get_member` of
KSP-Util-MCPServer); and which parts are on the crane (`list_parts`). `construction_tool` opens the construction panel,
picks the Place tool and closes the panel, `read_inventories` reads the kerbal's inventory, `mouse_click` clicks the
docking port or the slot of the solar panel in that inventory, then the ground, `walk` walks the
kerbal off the crane. `KSP.log` is read for what this mod writes.

## A kerbal walking off a crane after holding a part

[Checking a kerbal walking off a crane after holding a part](../../../docs/construction/construction-air-walk/checking/walk-off.md).
In [`checking/walk-off/`](checking/walk-off):

- the save made without this mod, the one of the page of the fix:
  [`construction-air-walk-walk-off.sfs.zip`](checking/walk-off/construction-air-walk-walk-off.sfs.zip), Harraud on
  EVA on the Mun, standing on a solar panel on top of a crane, another one in his inventory;
- the save made again with this mod, which both installs load:
  [`construction-air-walk-walk-off-save-again.sfs.zip`](checking/walk-off/construction-air-walk-walk-off-save-again.sfs.zip),
  and the run that made it, `save-again` (`.txt`, `.log.gz`);
- the runs, a raw log and a `KSP.log` per install: `walk-off-stock`, `walk-off-fix` (`.txt`, `.log.gz`).

## Walking along the crane

[Walking along the crane](../../../docs/construction/construction-air-walk/non-regression/stock/walking-along-the-crane.md),
a non-regression test, on the save of `walk-off`. In
[`non-regression/stock/walking-along-the-crane/`](non-regression/stock/walking-along-the-crane): the runs, a raw log and
a `KSP.log` per install, `walking-along-the-crane-stock`, `walking-along-the-crane-fix` (`.txt`, `.log.gz`).
