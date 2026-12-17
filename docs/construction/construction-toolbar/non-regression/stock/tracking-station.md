# Checking the tracking station

Part of [No More Workarounds](../../../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Toolbar Fix](../../README.md#non-regression-tests): one non-regression test, on stock.

**Status: unchanged.** In the tracking station, the warp-to-morning button is greyed with nothing selected:
the click does not warp. Once the kerbal's row is clicked, which selects him, the button warps to the next morning.
On both installs, the same.

*Why.* The tracking station has its own warp-to-morning button, always shown, without a drawer, and this fix
puts nothing there: its filter goes on the drawer of the time display in flight only. This checks that the
button of the tracking station works as on stock.

Two readings, both from the game, by KSP-Util-MCPServer: at each click, the interface object that lies under
the pointer and what the game's time did, and the list of the tracking station, the row selected; and the lines
of `KSP.log`.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this test is played in an install that has it: KSP 1.12.5 with the Breaking Ground expansion, Harmony,
ModuleManager, KSP Community Fixes 1.41.1, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer),
which plays the protocol. Two installs: *on stock*, without this mod; *with this mod*, as installed. Both in a
1280 × 720 window, interface at 100 %, the next alarm hidden when the save is loaded.

## The protocol

The scene of the page of the fix: a small capsule on the launch pad of a sandbox game, at night; Bill Kerman, its
engineer, on EVA next to it, the active vessel (only an engineer opens the construction mode).

1. Load the save, wait until every craft lies still, read the craft and Bill.
2. Go to the tracking station. Its warp-to-morning button, the sun at the top of the screen, is always shown, without
   a drawer.
3. Click it, nothing selected.
4. Click the kerbal's row, *Bill Kerman*, in the list of tracked objects.
5. Click the warp-to-morning button again, and let the warp end.

When the capsule broke up as the save loaded, as it may on the launch pad, the tracking station shows the kerbal's
row lit with nothing selected, and a click on it does nothing: the save is then loaded again, four times at most.

The save made without this mod,
[`construction-toolbar-tools.sfs.zip`](../../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/construction-toolbar-tools.sfs.zip),
is the starting point: loaded once with this mod, the game saved again once every craft has come to rest, and what this
mod wrote into the save taken out,
[`construction-toolbar-tools-save-again.sfs.zip`](../../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/construction-toolbar-tools-save-again.sfs.zip)
is the save both installs load. Unzip it into the folder of a sandbox game and load it from that game.

## The tracking station at each step

On stock:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| warp-to-morning button, nothing selected | 380, 18 | WarpToMorning |  |  | normal |
| row of the kerbal | 138, 174 | TrackingStationWidget(Clone) |  |  | normal |
| warp-to-morning button, the kerbal selected | 380, 18 | WarpToMorning |  |  | warps, +1.8 h |

With this mod:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| warp-to-morning button, nothing selected | 380, 18 | WarpToMorning |  |  | normal |
| row of the kerbal | 138, 174 | TrackingStationWidget(Clone) |  |  | normal |
| warp-to-morning button, the kerbal selected | 380, 18 | WarpToMorning |  |  | warps, +1.8 h |

The list of the tracking station, before and after the click on the kerbal's row, on stock:

| selected | rows |
|---|---|
| nothing | Capsule, Bill Kerman |
| Bill Kerman | Capsule, Bill Kerman (lit) |

With this mod:

| selected | rows |
|---|---|
| nothing | Capsule, Bill Kerman |
| Bill Kerman | Capsule, Bill Kerman (lit) |

## What the measurements say

**On both installs, the click with nothing selected does not warp time, the click on the kerbal's row selects him,
and the button then warps time to the next morning.** This mod writes nothing about the tracking station in
`KSP.log`.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment variable
`KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock install, kept for
the tests, is best. They start KSP and quit it themselves, and move the mouse pointer: nobody may use the mouse
meanwhile. In
[`ksp-auto-tests/construction/construction-toolbar/automation/`](../../../../../ksp-auto-tests/construction/construction-toolbar/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `construction-toolbar`, and the save made without this mod put into it | `_setup` | `python setup.py --step 1` |
| The save saved again with this mod | `_setup` | `python setup.py --step 2` |
| The install: on stock, or with this mod | `tracking-station` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `tracking-station` | `python run.py --install stock --log tracking-station-stock.log.gz > tracking-station-stock.txt` |

`setup.py` sets `ALARM_ROW_DISPLAYED_FLIGHT = False` in KSP's `settings.cfg`, for the next alarm to be hidden when the
save is loaded; with this mod, `logLevel = Debug` in its `ConstructionToolbar` node, for `KSP.log` to tell each drawer
it filters and each move of the construction mode. `run.py` finds the warp-to-morning button of the tracking station as
the rectangle over which it is the topmost object, and the kerbal's row with `read_tracking_station`, which also says
which row is selected. `run.py` goes to the tracking station with `go_to_scene` and clicks with `mouse_click`. It prints
a raw log: a section per protocol, one line per reading of the game. From it and the `KSP.log` of the session,
`extract.py` writes the tables of this page, and `validate.py --install stock` (or `fix`) checks what this page says of
them, one PASS or FAIL per claim: on both, the window as large as the page says, Bill standing idle once the save is
loaded and the next alarm hidden; with this mod, `KSP.log` telling this mod on, its two patches installed; and on both,
the same claims: the click with nothing selected not warping time, the click on the kerbal's row selecting him, and the
button then warping to the morning. Each script tells how to run it.

Step 2 of `_setup` makes the save this page loads: it installs this mod, loads the save made without it, waits until
every craft lies still, reads the craft and Bill, saves the game and takes out of the save what this mod wrote. It
checks what it made, one PASS or FAIL per claim: this mod running, every craft at rest, the capsule with its 2 parts,
Bill standing idle with nothing in hand, the save holding them as the save it started from, and nothing of this mod
left in it.

The raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/construction/construction-toolbar/non-regression/stock/tracking-station/`](../../../../../ksp-auto-tests/construction/construction-toolbar/non-regression/stock/tracking-station/):

- on stock:
  [`tracking-station-stock.txt`](../../../../../ksp-auto-tests/construction/construction-toolbar/non-regression/stock/tracking-station/tracking-station-stock.txt),
  [`tracking-station-stock.log.gz`](../../../../../ksp-auto-tests/construction/construction-toolbar/non-regression/stock/tracking-station/tracking-station-stock.log.gz);
- this mod as installed:
  [`tracking-station-fix.txt`](../../../../../ksp-auto-tests/construction/construction-toolbar/non-regression/stock/tracking-station/tracking-station-fix.txt),
  [`tracking-station-fix.log.gz`](../../../../../ksp-auto-tests/construction/construction-toolbar/non-regression/stock/tracking-station/tracking-station-fix.log.gz).

The saves, and the run that made the second one (step 2 of `_setup`), in
[`ksp-auto-tests/construction/construction-toolbar/checking/tools/`](../../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/):
[`construction-toolbar-tools.sfs.zip`](../../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/construction-toolbar-tools.sfs.zip),
[`construction-toolbar-tools-save-again.sfs.zip`](../../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/construction-toolbar-tools-save-again.sfs.zip),
[`save-again.txt`](../../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/save-again.txt),
[`save-again.log.gz`](../../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/save-again.log.gz).
