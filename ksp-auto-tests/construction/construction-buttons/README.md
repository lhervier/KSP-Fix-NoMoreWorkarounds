# The runs: Construction Buttons

Part of [No More Workarounds](../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Buttons Fix](../../../docs/construction/construction-buttons/README.md): the saves, the scripts and the
`KSP.log` of every session, without this mod and with it. The scripts are in [`automation/`](automation).

## The scripts

The pages are played by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `construction-buttons`, puts the save made without this mod into it
(step 1) and saves it again with this mod (step 2, `run-/extract-/validate-save-again.py`); each page has its folder,
`automation/<page>/`, with `setup.py`, `run.py`, `extract.py` and `validate.py`, and `constructionbuttons.py` holds
what they share. Two installs: `stock` and `fix` (`automation/mods-stock.txt`, `mods-fix.txt`); with this mod, the
setup of a page sets `logLevel = Debug` in its `ConstructionButtons` node. Every page sets `VAB_USE_ANGLE_SNAP = True`
in KSP's `settings.cfg`, the default, and is played in a KSP started fresh: the spaces of the gizmos are static fields,
kept until KSP quits.

The scripts find the snap button, the Move tool and the coordinate space button by moving the pointer over the screen
and reading the interface objects under it (`mouse_move` of KSP-Util-MCPServer), then click with `mouse_click`: with
this mod, its Construction Toolbar fix puts the tools lower than on stock. `construction_tool` opens the construction
mode, picks the tools and says the space of the gizmo, `locate_part` where to click the nose cone, `set_pause` pauses
and resumes the game. `get_member` reads the icon of the snap button, the snap setting, the label of the coordinate
space button and the rotations of the gizmos, `call_method` the two labels in the language of the game. `KSP.log` is
read for what this mod writes.

## The pages

| Page | Folder |
|---|---|
| [Checking the snap button](../../../docs/construction/construction-buttons/checking/snap-button.md) | [`checking/snap-button/`](checking/snap-button) |
| [Checking the coordinate space button](../../../docs/construction/construction-buttons/checking/coord-space-button.md) | [`checking/coord-space-button/`](checking/coord-space-button) |

In each folder, the runs, a raw log and a `KSP.log` per install: `<page>-stock`, `<page>-fix` (`.txt`, `.log.gz`).

Both pages load the same save. In [`checking/snap-button/`](checking/snap-button):

- the save made without this mod, the one of the page of the fix:
  [`construction-buttons-snap-button.sfs.zip`](checking/snap-button/construction-buttons-snap-button.sfs.zip), Bill,
  an engineer, on EVA west of the space centre, five metres from a Mk1 pod standing on three small nose cones, the one
  facing the camera turned by 45° about its own axis;
- the save made again with this mod, which both installs load:
  [`construction-buttons-snap-button-save-again.sfs.zip`](checking/snap-button/construction-buttons-snap-button-save-again.sfs.zip),
  and the run that made it, `save-again` (`.txt`, `.log.gz`).
