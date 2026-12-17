# Checking a part hidden while it touches another

Part of [No More Workarounds](../../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Panel Hover Fix](../README.md#checked): Bill, an engineer on EVA, takes a jetpack from his part action
window in EVA construction mode with the Place tool, pushes it against the frame of a rover, slides the mouse onto the
window, then brings it back over bare grass and clicks; and the same gesture without touching the frame first, the
control. On stock and with this mod as installed.

<img src="../imgs/panel-hover.gif" width="100%" alt="Bill next to a rover without wheels, his part action window open beside it; the jetpack taken from the window is pushed against the frame of the rover, the mouse slides onto the window, then back over bare grass, where the jetpack stays red wherever it goes">

*The scene of this page, on stock, played by hand: the jetpack against the frame, the mouse over the window, then
back on the grass, still red.*

Two readings, both from the game, by KSP-Util-MCPServer: the part held at each step (whether it shows, whether the
game would place it there, `EVAConstructionModeEditor.isPlacementValid`, and the colliders it is listed as touching,
`Part.cargoColliders`), and the lines of `KSP.log`.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with the Breaking Ground expansion,
Harmony, ModuleManager, KSP Community Fixes 1.41.1, and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Two installs: *on
stock*, without this mod; *with this mod*, as installed.

## The protocol

The scene of the page of the fix, on Kerbin, north of the runway: Rover A, without wheels, its frame on the grass;
Bill Kerman, an engineer, on EVA beside it, a jetpack in his inventory; Jebediah Kerman, on EVA too, nearby.

1. Load the save, wait until every craft lies still, read the craft and Bill.
2. Open the construction panel with the Place tool. Open Bill's part action window and drag it next to the frame of
   the rover on screen; click the jetpack in its inventory: it follows the mouse.
3. Move the mouse into the frame, right next to the window: the jetpack touches the frame. Read the part held.
4. Move the mouse onto the window: the jetpack is hidden, only its icon follows the mouse. Read the part held.
5. Move the mouse over bare grass, away from everything. Read the part held, click, read what is held and whether
   the jetpack lies on the ground.

The control, *nothing-touched*: the same, with the mouse over bare grass at step 3 instead of the frame. The save is
loaded again before each gesture.

The mouse jumps from one point to the next, as it does when moved fast: the jetpack never slides off the frame on its
way to the window. By hand, the window must touch the frame on screen for the same result
([the page of the fix](../README.md#checked)).

The save made without this mod,
[`construction-panel-hover-over-the-window.sfs.zip`](../../../../ksp-auto-tests/construction/construction-panel-hover/checking/over-the-window/construction-panel-hover-over-the-window.sfs.zip),
is the starting point: loaded once with this mod, the game saved again once every craft has come to rest, and what
this mod wrote into the save taken out,
[`construction-panel-hover-over-the-window-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-panel-hover/checking/over-the-window/construction-panel-hover-over-the-window-save-again.sfs.zip)
is the save both installs load. Unzip it into the folder of a sandbox game and load it from that game.

## The jetpack at each step

On stock:

| gesture | step | shows | placeable | touching |
|---|---|---|---|---|
| touching-the-frame | in the frame | yes | no | truss3x |
| touching-the-frame | over the window | no | no | truss3x |
| touching-the-frame | back on the grass | yes | no | truss3x |
| nothing-touched | on the grass | yes | yes | none |
| nothing-touched | over the window | no | no | none |
| nothing-touched | back on the grass | yes | yes | none |

The click on the grass:

| gesture | held after the click | jetpack on the ground |
|---|---|---|
| touching-the-frame | evaJetpack | none |
| nothing-touched | nothing | Jetpack d'AEV |

With this mod:

| gesture | step | shows | placeable | touching |
|---|---|---|---|---|
| touching-the-frame | in the frame | yes | no | truss3x |
| touching-the-frame | over the window | no | no | none |
| touching-the-frame | back on the grass | yes | yes | none |
| nothing-touched | on the grass | yes | yes | none |
| nothing-touched | over the window | no | no | none |
| nothing-touched | back on the grass | yes | yes | none |

The click on the grass:

| gesture | held after the click | jetpack on the ground |
|---|---|---|
| touching-the-frame | nothing | Jetpack d'AEV |
| nothing-touched | nothing | Jetpack d'AEV |

## What the measurements say

**On stock, the jetpack hidden over the window while it touches the frame comes back still listed as touching it: red
on bare grass, and the click leaves it in hand. Without the frame, the same gesture places it. With this mod as
installed, the jetpack is red in the frame as on stock, comes back from the window touching nothing, and the click
places it.** On stock, the game hides the held part while the mouse is over the window; the physics engine reports no
end of contact for a hidden collider, and the frame stays in the list. With this mod, `KSP.log` tells the contact it
forgot when the jetpack was hidden:

```
[NMW/ConstructionPanelHover] enabled True, log level Debug
[NMW/ConstructionPanelHover] Hidden part contacts reset fix installed
[NMW/ConstructionPanelHover] [DEBUG] Held part Jetpack d'AEV hidden, 1 contact(s) forgotten: truss3x
```

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves, and move the mouse pointer: nobody may
use the mouse meanwhile. In
[`ksp-auto-tests/construction/construction-panel-hover/automation/`](../../../../ksp-auto-tests/construction/construction-panel-hover/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `construction-panel-hover`, and the save made without this mod put into it | `_setup` | `python setup.py --step 1` |
| The save saved again with this mod | `_setup` | `python setup.py --step 2` |
| The install: on stock, or with this mod | `over-the-window` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `over-the-window` | `python run.py --install stock --log over-the-window-stock.log.gz > over-the-window-stock.txt` |

With this mod, `setup.py` sets `logLevel = Debug` in its `ConstructionPanelHover` node, for `KSP.log` to tell each
contact it forgets. `run.py` turns the camera to a heading of 300° and a pitch of 15°, 5 m away; it opens Bill's
window as a right click on him does, drags it by its title bar, expands its inventory when the game shows it
collapsed, and clicks the jetpack there, as a player does. It reads the part held at each step from
`EVAConstructionModeEditor` (`get_member`), and finds the jetpack placed as a loaded vessel holding it. It prints a raw
log: a section per gesture, one line per reading of the game. From it and the `KSP.log` of the session, `extract.py`
writes the tables of this page, and `validate.py --install stock` (or `fix`) checks what this page says of them, one
PASS or FAIL per claim: on both, every craft at rest and whole at each load, Bill standing idle, the Place tool on,
the jetpack in hand, red and touching the frame in the frame, hidden over the window, and the control placeable on
the grass and placed by the click; on stock, that the jetpack back on the grass is still red, still listed as touching
the frame, and that the click leaves it in hand; with this mod, that it is placeable there, touching nothing, that
the click places it, and that `KSP.log` tells the frame forgotten once. Each script tells how to run it.

Step 2 of `_setup` makes the save this page loads: it installs this mod, loads the save made without it, waits until
every craft lies still, reads the craft and Bill, saves the game and takes out of the save what this mod wrote. It
checks what it made, one PASS or FAIL per claim: this mod running, every craft at rest, the rover with its 15 parts,
the two kerbals, Bill standing idle with nothing in hand, the save holding them as the save it started from, and
nothing of this mod left in it.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/construction/construction-panel-hover/checking/over-the-window/`](../../../../ksp-auto-tests/construction/construction-panel-hover/checking/over-the-window/):

- the save made without this mod, the scene of the page of the fix:
  [`construction-panel-hover-over-the-window.sfs.zip`](../../../../ksp-auto-tests/construction/construction-panel-hover/checking/over-the-window/construction-panel-hover-over-the-window.sfs.zip);
- the save made again with this mod, which every run loads:
  [`construction-panel-hover-over-the-window-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-panel-hover/checking/over-the-window/construction-panel-hover-over-the-window-save-again.sfs.zip);
- saving it again (step 2 of `_setup`):
  [`save-again.txt`](../../../../ksp-auto-tests/construction/construction-panel-hover/checking/over-the-window/save-again.txt),
  [`save-again.log.gz`](../../../../ksp-auto-tests/construction/construction-panel-hover/checking/over-the-window/save-again.log.gz);
- on stock: [`over-the-window-stock.txt`](../../../../ksp-auto-tests/construction/construction-panel-hover/checking/over-the-window/over-the-window-stock.txt),
  [`over-the-window-stock.log.gz`](../../../../ksp-auto-tests/construction/construction-panel-hover/checking/over-the-window/over-the-window-stock.log.gz);
- this mod as installed: [`over-the-window-fix.txt`](../../../../ksp-auto-tests/construction/construction-panel-hover/checking/over-the-window/over-the-window-fix.txt),
  [`over-the-window-fix.log.gz`](../../../../ksp-auto-tests/construction/construction-panel-hover/checking/over-the-window/over-the-window-fix.log.gz).
