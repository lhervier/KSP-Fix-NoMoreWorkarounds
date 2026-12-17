# Checking the construction mode with the next alarm

Part of [No More Workarounds](../../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Toolbar Fix](../README.md#checked): in EVA construction mode, the next alarm is shown, the tools
clicked and the first header of the list of parts hovered, then the next alarm hidden and the tools clicked
again. Does the time display cover the construction mode? On stock and with this mod as installed.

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
2. Open the construction mode.
3. Click the alarm clock button, left of the time display: the next alarm shows above it, and the time display
   slides down. Find the tools and the list of parts again.
4. Click the middle of the Move tool, then the top of the Place tool, a quarter of the way down.
5. Rest the pointer on the middle of the header of the first container of the list of parts, Bill's inventory.
6. Click the alarm clock button again, which hides the next alarm. Find the tools again.
7. Click the middle of the Move tool, then the top of the Place tool.

The save made without this mod,
[`construction-toolbar-tools.sfs.zip`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/construction-toolbar-tools.sfs.zip),
is the starting point: loaded once with this mod, the game saved again once every craft has come to rest, and what this
mod wrote into the save taken out,
[`construction-toolbar-tools-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/construction-toolbar-tools-save-again.sfs.zip)
is the save both installs load. Unzip it into the folder of a sandbox game and load it from that game.

## The construction mode at each step

On stock:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| alarm clock button | 19, 15 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm showing | 297, 65 | Background_Lg |  | place | normal |
| top of the Place tool, the next alarm showing | 263, 57 | ControlIcon |  | place | normal |
| pointer on the first header of the list, the next alarm showing | 115, 48 | Warp3 | Warp3 |  |  |
| alarm clock button, again | 19, 47 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm hidden again | 297, 65 | ToolMove |  | move | normal |
| top of the Place tool, the next alarm hidden again | 263, 57 | WarpToSunriseMask |  | move | normal |

With this mod:

| step | point | under the pointer | topmost | tool after | time |
|---|---|---|---|---|---|
| alarm clock button | 19, 15 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm showing | 297, 97 | ToolMove |  | move | normal |
| top of the Place tool, the next alarm showing | 263, 89 | ToolPlace |  | place | normal |
| pointer on the first header of the list, the next alarm showing | 115, 80 | Header Image | Header Image |  |  |
| alarm clock button, again | 19, 47 | alarmButton |  | place | normal |
| middle of the Move tool, the next alarm hidden again | 297, 65 | ToolMove |  | move | normal |
| top of the Place tool, the next alarm hidden again | 263, 57 | ToolPlace |  | place | normal |

## What the measurements say

**On stock, with the next alarm shown, the time display slides down over the top of the construction mode: the click
on the middle of the Move tool falls on its background, the one on the top of the Place tool on one of its icons, and
the pointer on the first header of the list finds a time-warp arrow; no tool takes a click. The next alarm hidden
again, the Move tool takes its click, and the top of the Place tool is lost to the drawer's mask, as in
[Checking the construction tools](tools.md). With this mod as installed, the whole construction mode moves down with
the time display, 32 pixels here, and back up when the next alarm is hidden: every click selects its tool, and the
header shows under the pointer.** With this mod, `KSP.log` tells each move:

```
[NMW/ConstructionToolbar] [DEBUG] Next alarm shown: construction mode's block moved down by 32
[NMW/ConstructionToolbar] [DEBUG] Next alarm hidden: construction mode's block back in its place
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
| The install: on stock, or with this mod | `alarm` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `alarm` | `python run.py --install stock --log alarm-stock.log.gz > alarm-stock.txt` |

`setup.py` sets `ALARM_ROW_DISPLAYED_FLIGHT = False` in KSP's `settings.cfg`, for the next alarm to be hidden when the
save is loaded; with this mod, `logLevel = Debug` in its `ConstructionToolbar` node, for `KSP.log` to tell each drawer
it filters and each move of the construction mode. The script finds what it points at by moving the pointer over the
screen and reading the interface objects that lie under it, so that the same script plays any window size and interface
scale: each tool as the rectangle over which it lies under the pointer, whatever lies over it, its top a quarter of the
way down; the alarm clock button as the rectangle over which it is the topmost object; the date of the time display and
the sunrise button of its drawer while time warps at 5×, which holds the drawer open. Between two steps, the pointer
rests in the middle of the screen for two seconds, long enough for the drawer to close. With the next alarm shown or
hidden again, the tools and the header are found again: with this mod, they have moved. `run.py` opens the construction
mode as its button in the toolbar does, and reads the tool selected with `construction_tool`; it clicks and moves the
pointer with `mouse_click` and `mouse_move`. It prints a raw log: a section per protocol, one line per reading of the
game. From it and the `KSP.log` of the session, `extract.py` writes the tables of this page, and
`validate.py --install stock` (or `fix`) checks what this page says of them, one PASS or FAIL per claim: on both, the
window as large as the page says, Bill standing idle once the save is loaded and the next alarm hidden; with this mod,
`KSP.log` telling this mod on, its two patches installed, the drawer filtered at each load, the construction mode moved
down once and back once; and, the next alarm hidden again, the click on the middle of the Move tool selecting it. On
stock, that, the next alarm showing, the top of the Place tool does not take the click, that the click there does not
select it, and that the header of the list does not show under the pointer, and that, the next alarm hidden again, the
click on the top of the Place tool does not select it; with this mod, the same claims the other way. Each script tells
how to run it.

Step 2 of `_setup` makes the save this page loads: it installs this mod, loads the save made without it, waits until
every craft lies still, reads the craft and Bill, saves the game and takes out of the save what this mod wrote. It
checks what it made, one PASS or FAIL per claim: this mod running, every craft at rest, the capsule with its 2 parts,
Bill standing idle with nothing in hand, the save holding them as the save it started from, and nothing of this mod
left in it.

The raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/construction/construction-toolbar/checking/alarm/`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/alarm/):

- on stock:
  [`alarm-stock.txt`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/alarm/alarm-stock.txt),
  [`alarm-stock.log.gz`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/alarm/alarm-stock.log.gz);
- this mod as installed:
  [`alarm-fix.txt`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/alarm/alarm-fix.txt),
  [`alarm-fix.log.gz`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/alarm/alarm-fix.log.gz).

The saves, and the run that made the second one (step 2 of `_setup`), in
[`ksp-auto-tests/construction/construction-toolbar/checking/tools/`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/):
[`construction-toolbar-tools.sfs.zip`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/construction-toolbar-tools.sfs.zip),
[`construction-toolbar-tools-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/construction-toolbar-tools-save-again.sfs.zip),
[`save-again.txt`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/save-again.txt),
[`save-again.log.gz`](../../../../ksp-auto-tests/construction/construction-toolbar/checking/tools/save-again.log.gz).
