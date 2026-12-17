# Checking the construction tools

Part of [No More Workarounds](../../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Toolbar Fix](../README.md#checked): in EVA construction mode, Bill clicks the middle of the Move tool,
then the pointer rests on the top of the Place tool and clicks there; then the middle of the Rotate tool, and the
middle of the Place tool. Does each tool take its click? On stock and with this mod as installed.

<img src="../imgs/toolbar.gif" width="640" alt="On stock: Bill on EVA next to a small capsule on the launch pad; the construction mode is opened, the pointer rests on the top of the Place tool, the drawer of the time display slides down under it with its tooltip, Warp to next morning, and the click warps time to the next sunrise">

*The click on the top of the Place tool, on stock, played by hand: the drawer slides down under the pointer, and
time warps to the next sunrise.*

Two readings, both from the game, by KSP-Util-MCPServer: at each step, the interface object that lies under the
pointer, the topmost one where the pointer rests, the tool selected after each click and what the game's time did;
and the lines of `KSP.log`.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with the Breaking Ground expansion, Harmony,
ModuleManager, KSP Community Fixes 1.41.1, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer),
which plays the protocol. Two installs: *on stock*, without this mod; *with this mod*, as installed. Both in a
1280 × 720 window, interface at 100 %, the next alarm hidden when the save is loaded.

## The protocol

The scene of the page of the fix: a small capsule on the launch pad of a sandbox game, at night; Bill Kerman, its
engineer, on EVA next to it, the active vessel (only an engineer opens the construction mode).

1. Load the save, wait until every craft lies still, read the craft and Bill.
2. Open the construction mode. The Place tool, the first of the four buttons right of the list of parts, is
   selected.
3. Click the middle of the Move tool, the second button.
4. Move the pointer from the middle of the screen onto the top of the Place tool, a quarter of the way down, in
   eight steps, as a hand does, and rest it there.
5. Click there. If time warps, let the warp end, and open the construction mode again if it closed.
6. Click the middle of the Rotate tool, the third button.
7. Click the middle of the Place tool.

The save made without this mod,
[`construction-toolbar-tools.sfs.zip`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/construction-toolbar-tools.sfs.zip),
is the starting point: loaded once with this mod, the game saved again once every craft has come to rest, and what this
mod wrote into the save taken out,
[`construction-toolbar-tools-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/construction-toolbar-tools-save-again.sfs.zip)
is the save both installs load. Unzip it into the folder of a sandbox game and load it from that game.

## The tools at each step

On stock:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| middle of the Move tool | 297, 65 | ToolMove |  | move | normal |
| pointer on the top of the Place tool | 263, 57 | WarpToSunriseButton | WarpToSunriseButton |  |  |
| top of the Place tool | 263, 57 | WarpToSunriseButton |  | move | warps, +1.8 h |
| middle of the Rotate tool | 331, 65 | ToolRotate |  | rotate | normal |
| middle of the Place tool | 263, 65 | WarpToSunriseMask |  | rotate | normal |

With this mod:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| middle of the Move tool | 297, 65 | ToolMove |  | move | normal |
| pointer on the top of the Place tool | 263, 57 | ToolPlace | Checkmark |  |  |
| top of the Place tool | 263, 57 | ToolPlace |  | place | normal |
| middle of the Rotate tool | 331, 65 | ToolRotate |  | rotate | normal |
| middle of the Place tool | 263, 65 | ToolPlace |  | place | normal |

## What the measurements say

**On stock, the pointer resting on the top of the Place tool finds the sunrise button of the drawer under it, and the
click there warps time to the next morning while the Move tool stays selected. The click on the middle of the Place
tool is lost too: it falls on the drawer's mask, and the Rotate tool stays selected. The Move and Rotate tools take
their clicks. With this mod as installed, the Place tool lies under the pointer at both points, takes both clicks, and
time does not warp.** With this mod, `KSP.log` tells the drawer it filtered when the save loaded, and the construction
mode's block it follows:

```
[NMW/ConstructionToolbar] enabled True, closedDrawerLetsPointerThrough True, constructionModeBelowAlarm True, log level Debug
[NMW/ConstructionToolbar] Closed drawer fix installed
[NMW/ConstructionToolbar] Construction mode below alarm fix installed
[NMW/ConstructionToolbar] [DEBUG] Filter put on the drawer mask WarpToSunriseMask of TimeQuadrant
[NMW/ConstructionToolbar] [DEBUG] Construction mode's block EVA Construction Mode follows the time display
```

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment variable
`KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock install, kept for
the tests, is best. They start KSP and quit it themselves, and move the mouse pointer: nobody may use the mouse
meanwhile. In
[`ksp-auto-tests/construction/construction-toolbar/automation/`](../../../../ksp-auto-tests/construction/construction-toolbar/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `construction-toolbar`, and the save made without this mod put into it | `_setup` | `python setup.py --step 1` |
| The save saved again with this mod | `_setup` | `python setup.py --step 2` |
| The install: on stock, or with this mod | `tools` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `tools` | `python run.py --install stock --log tools-stock.log.gz > tools-stock.txt` |

`setup.py` sets `ALARM_ROW_DISPLAYED_FLIGHT = False` in KSP's `settings.cfg`, for the next alarm to be hidden when the
save is loaded; with this mod, `logLevel = Debug` in its `ConstructionToolbar` node, for `KSP.log` to tell each drawer
it filters and each move of the construction mode. The script finds what it points at by moving the pointer over the
screen and reading the interface objects that lie under it, so that the same script plays any window size and interface
scale: each tool as the rectangle over which it lies under the pointer, whatever lies over it, its top a quarter of the
way down; the alarm clock button as the rectangle over which it is the topmost object; the date of the time display and
the sunrise button of its drawer while time warps at 5×, which holds the drawer open. Between two steps, the pointer
rests in the middle of the screen for two seconds, long enough for the drawer to close. `run.py` opens the construction
mode as its button in the toolbar does, and reads the tool selected with `construction_tool`; it clicks and moves the
pointer with `mouse_click` and `mouse_move`. It prints a raw log: a section per protocol, one line per reading of the
game. From it and the `KSP.log` of the session, `extract.py` writes the tables of this page, and
`validate.py --install stock` (or `fix`) checks what this page says of them, one PASS or FAIL per claim: on both, the
window as large as the page says, Bill standing idle once the save is loaded and the next alarm hidden; with this mod,
`KSP.log` telling this mod on, its two patches installed, the drawer filtered at each load; and the clicks on the middle
of the Move and Rotate tools selecting them. On stock, that the sunrise button lies under the pointer on the top of the
Place tool, that the click there does not select the tool and warps time, and that the click on the middle of the Place
tool does not select it; with this mod, that the Place tool lies under the pointer there, that both clicks select it,
and that time does not warp. Each script tells how to run it.

Step 2 of `_setup` makes the save this page loads: it installs this mod, loads the save made without it, waits until
every craft lies still, reads the craft and Bill, saves the game and takes out of the save what this mod wrote. It
checks what it made, one PASS or FAIL per claim: this mod running, every craft at rest, the capsule with its 2 parts,
Bill standing idle with nothing in hand, the save holding them as the save it started from, and nothing of this mod
left in it.

The raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/construction/construction-toolbar/checking/tools/`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/):

- on stock:
  [`tools-stock.txt`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/tools-stock.txt),
  [`tools-stock.log.gz`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/tools-stock.log.gz);
- this mod as installed:
  [`tools-fix.txt`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/tools-fix.txt),
  [`tools-fix.log.gz`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/tools-fix.log.gz).

The saves, and the run that made the second one (step 2 of `_setup`), in
[`ksp-auto-tests/construction/construction-toolbar/checking/tools/`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/):
[`construction-toolbar-tools.sfs.zip`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/construction-toolbar-tools.sfs.zip),
[`construction-toolbar-tools-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/construction-toolbar-tools-save-again.sfs.zip),
[`save-again.txt`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/save-again.txt),
[`save-again.log.gz`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/save-again.log.gz).
