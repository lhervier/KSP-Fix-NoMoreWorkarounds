# Checking the snap button

Part of [No More Workarounds](../../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Buttons Fix](../README.md#checked): Bill, an engineer on EVA, opens the construction mode with the Place
tool, then the game is paused and resumed; the snap button is clicked, the game paused and resumed, twice. Does the
icon of the button show the snap in use? On stock and with this mod as installed.

Two readings, both from the game, by KSP-Util-MCPServer: at each step, the snap setting
(`GameSettings.VAB_USE_ANGLE_SNAP`) and the icon of the button (the sprite of `EVAConstructionModeEditor.angleSnapSprite`:
the hexagon, moves by steps, or the circle, fine moves); and the lines of `KSP.log`.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with the Breaking Ground expansion,
Harmony, ModuleManager, KSP Community Fixes 1.41.1, and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Two installs: *on
stock*, without this mod; *with this mod*, as installed. Both in French, in a 1280 × 720 window, interface at 100 %,
the snap setting at its default, steps, KSP started fresh.

## The protocol

The scene of the page of the fix, west of the space centre: Bill Kerman, an engineer, on EVA five metres from a Mk1
pod standing on three small nose cones.

1. Load the save, wait until every craft lies still, read the craft and Bill.
2. Open the construction mode: the Place tool is selected. Read the setting and the icon.
3. Pause the game and resume it, as Escape does, without the menu. Read them again.
4. Click the snap button: the setting switches to fine moves. Read them; pause and resume; read them.
5. Click it again: the setting switches back to steps. Read them; pause and resume; read them.

The save made without this mod,
[`construction-buttons-snap-button.sfs.zip`](../../../../ksp-auto-tests/construction/construction-buttons/checking/snap-button/construction-buttons-snap-button.sfs.zip),
is the starting point: loaded once with this mod, the game saved again once every craft has come to rest, and what
this mod wrote into the save taken out,
[`construction-buttons-snap-button-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-buttons/checking/snap-button/construction-buttons-snap-button-save-again.sfs.zip)
is the save both installs load. Unzip it into the folder of a sandbox game and load it from that game.

## The snap button at each step

On stock:

| step | gesture | setting | icon |
|---|---|---|---|
| opened | the construction mode opened | steps | fine |
| paused | paused and resumed | steps | fine |
| first click | the button clicked | fine | fine |
| paused after the first click | paused and resumed | fine | fine |
| second click | the button clicked | steps | steps |
| paused after the second click | paused and resumed | steps | fine |

With this mod:

| step | gesture | setting | icon |
|---|---|---|---|
| opened | the construction mode opened | steps | steps |
| paused | paused and resumed | steps | steps |
| first click | the button clicked | fine | fine |
| paused after the first click | paused and resumed | fine | fine |
| second click | the button clicked | steps | steps |
| paused after the second click | paused and resumed | steps | steps |

## What the measurements say

**On stock, the icon shows fine moves when the construction mode opens, and again after each pause, while parts move
by steps; only a click on the button sets the icon of the setting. With this mod as installed, the icon shows the
setting at every step.** On stock, the first click switches to fine moves and leaves the circle on screen: nothing
changes there, and only the second click shows the hexagon. With this mod, `KSP.log` tells the icon set when the mode
opens and after each pause, whatever the setting:

```
[NMW/ConstructionButtons] enabled True, snapIcon True, coordSpaceLabel True, log level Debug
[NMW/ConstructionButtons] Snap icon fix installed
[NMW/ConstructionButtons] Coordinate space label fix installed
[NMW/ConstructionButtons] [DEBUG] Snap icon set to snapped (construction mode opened)
[NMW/ConstructionButtons] [DEBUG] Snap icon set to snapped (game unpaused)
[NMW/ConstructionButtons] [DEBUG] Snap icon set to fine (game unpaused)
[NMW/ConstructionButtons] [DEBUG] Snap icon set to snapped (game unpaused)
```

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves, and move the mouse pointer: nobody may
use the mouse meanwhile. In
[`ksp-auto-tests/construction/construction-buttons/automation/`](../../../../ksp-auto-tests/construction/construction-buttons/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `construction-buttons`, and the save made without this mod put into it | `_setup` | `python setup.py --step 1` |
| The save saved again with this mod | `_setup` | `python setup.py --step 2` |
| The install: on stock, or with this mod | `snap-button` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `snap-button` | `python run.py --install stock --log snap-button-stock.log.gz > snap-button-stock.txt` |

`setup.py` sets `VAB_USE_ANGLE_SNAP = True` in KSP's `settings.cfg`, and, with this mod, `logLevel = Debug` in its
`ConstructionButtons` node, for `KSP.log` to tell each time it sets a button. `run.py` opens the construction mode as
its button in the toolbar does, finds the snap button by moving the pointer over the bottom left of the screen and
reading the interface objects under it, and clicks it as a mouse does; it pauses and resumes the game as Escape does,
without the menu. It prints a raw log: one line per reading of the game. From it and the `KSP.log` of the session,
`extract.py` writes the tables of this page, and `validate.py --install stock` (or `fix`) checks what this page says
of them, one PASS or FAIL per claim: on both, every craft at rest and whole, Bill standing idle, both clicks on the
button, the game paused and resumed three times, the setting switched by each click, and the icon of the setting
right after each click; on stock, the circle when the mode opens, after the first pause and after the last one, while
the setting is steps; with this mod, the icon of the setting at every step, and `KSP.log` telling the icon set once
when the mode opens and once per pause. Each script tells how to run it.

Step 2 of `_setup` makes the save this page loads: it installs this mod, loads the save made without it, waits until
every craft lies still, reads the craft and Bill, saves the game and takes out of the save what this mod wrote. It
checks what it made, one PASS or FAIL per claim: this mod running, every craft at rest, the tripod with its 4 parts,
Bill standing idle with nothing in hand, the save holding them as the save it started from, and nothing of this mod
left in it.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/construction/construction-buttons/checking/snap-button/`](../../../../ksp-auto-tests/construction/construction-buttons/checking/snap-button/):

- the save made without this mod, the scene of the page of the fix:
  [`construction-buttons-snap-button.sfs.zip`](../../../../ksp-auto-tests/construction/construction-buttons/checking/snap-button/construction-buttons-snap-button.sfs.zip);
- the save made again with this mod, which every run loads:
  [`construction-buttons-snap-button-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-buttons/checking/snap-button/construction-buttons-snap-button-save-again.sfs.zip);
- saving it again (step 2 of `_setup`):
  [`save-again.txt`](../../../../ksp-auto-tests/construction/construction-buttons/checking/snap-button/save-again.txt),
  [`save-again.log.gz`](../../../../ksp-auto-tests/construction/construction-buttons/checking/snap-button/save-again.log.gz);
- on stock: [`snap-button-stock.txt`](../../../../ksp-auto-tests/construction/construction-buttons/checking/snap-button/snap-button-stock.txt),
  [`snap-button-stock.log.gz`](../../../../ksp-auto-tests/construction/construction-buttons/checking/snap-button/snap-button-stock.log.gz);
- this mod as installed: [`snap-button-fix.txt`](../../../../ksp-auto-tests/construction/construction-buttons/checking/snap-button/snap-button-fix.txt),
  [`snap-button-fix.log.gz`](../../../../ksp-auto-tests/construction/construction-buttons/checking/snap-button/snap-button-fix.log.gz).
