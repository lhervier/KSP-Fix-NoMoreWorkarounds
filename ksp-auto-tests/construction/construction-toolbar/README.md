# The runs: Construction Toolbar

Part of [No More Workarounds](../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Toolbar Fix](../../../docs/construction/construction-toolbar/README.md): the saves, the scripts and the
`KSP.log` of every session, without this mod and with it. The scripts are in [`automation/`](automation).

## The scripts

The pages are played by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `construction-toolbar`, puts the save made without this mod into it
(step 1) and saves it again with this mod (step 2, `run-/extract-/validate-save-again.py`); each page has its folder,
`automation/<page>/`, with `setup.py`, `run.py`, `extract.py` and `validate.py`, and `constructiontoolbar.py` holds
what they share. Two installs: `stock` and `fix` (`automation/mods-stock.txt`, `mods-fix.txt`); with this mod, the
setup of a page sets `logLevel = Debug` in its `ConstructionToolbar` node.

The setup of each page also sets lines of KSP's `settings.cfg`: `ALARM_ROW_DISPLAYED_FLIGHT = False`, for the next
alarm to be hidden when the save is loaded, and, for the pages of other screen sizes and interface scales, the window
size (`SCREEN_RESOLUTION_WIDTH`, `SCREEN_RESOLUTION_HEIGHT`) and the scales (`UI_SCALE`, `UI_SCALE_TIME`). The window
size is also passed to KSP when it starts, as Unity reads it from elsewhere.

The scripts find what they click by moving the pointer over the screen and reading the interface objects under it
(`mouse_move` of KSP-Util-MCPServer), then click with `mouse_click`; `construction_tool` opens the construction mode
and says which tool is selected, `get_state` whether the next alarm shows, `set_warp` holds the drawer open while it
is measured, `read_tracking_station` lists the rows of the tracking station. `KSP.log` is read for what this mod
writes.

## The pages

| Page | Protocols | Window, scales | Folder |
|---|---|---|---|
| [Checking the construction tools](../../../docs/construction/construction-toolbar/checking/tools.md) | the tools | 1280 × 720, 100 % | [`checking/tools/`](checking/tools) |
| [Checking the warp-to-morning drawer](../../../docs/construction/construction-toolbar/checking/drawer.md) | the drawer | 1280 × 720, 100 % | [`checking/drawer/`](checking/drawer) |
| [Checking the construction mode with the next alarm](../../../docs/construction/construction-toolbar/checking/alarm.md) | the next alarm | 1280 × 720, 100 % | [`checking/alarm/`](checking/alarm) |
| [Checking other screen sizes and interface scales](../../../docs/construction/construction-toolbar/checking/interface-scales.md) | the three above | 1280 × 720, interface at 80 % | [`checking/interface-80/`](checking/interface-80) |
| | | 1280 × 720, interface at 150 % | [`checking/interface-150/`](checking/interface-150) |
| | | 1280 × 720, time display at 80 % | [`checking/time-80/`](checking/time-80) |
| | | 1280 × 720, time display at 150 % | [`checking/time-150/`](checking/time-150) |
| | | 1920 × 1080, 100 % | [`checking/window-1080/`](checking/window-1080) |
| | | 1920 × 1080, interface at 150 % | [`checking/window-1080-interface-150/`](checking/window-1080-interface-150) |
| [Checking the tracking station](../../../docs/construction/construction-toolbar/non-regression/stock/tracking-station.md), non-regression | the tracking station | 1280 × 720, 100 % | [`non-regression/stock/tracking-station/`](non-regression/stock/tracking-station) |

In each folder, the runs, a raw log and a `KSP.log` per install: `<page>-stock`, `<page>-fix` (`.txt`, `.log.gz`).

Every page loads the same save. In [`checking/tools/`](checking/tools):

- the save made without this mod, the one of the page of the fix:
  [`construction-toolbar-tools.sfs.zip`](checking/tools/construction-toolbar-tools.sfs.zip), a small capsule on the
  launch pad, at night, Bill Kerman, an engineer, on EVA next to it;
- the save made again with this mod, which both installs load:
  [`construction-toolbar-tools-save-again.sfs.zip`](checking/tools/construction-toolbar-tools-save-again.sfs.zip),
  and the run that made it, `save-again` (`.txt`, `.log.gz`).
