# Checking the coordinate space button

Part of [No More Workarounds](../../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Buttons Fix](../README.md#checked): Bill, an engineer on EVA, selects a nose cone turned by 45° with the
Move tool of the construction mode, then picks the Rotate tool, clicks the coordinate space button, picks the Move
tool, clicks the button, and picks the Rotate tool again. Does the label of the button read the space the gizmo uses?
On stock and with this mod as installed.

Two readings, both from the game, by KSP-Util-MCPServer: at each step, the tool in use and the space of its gizmo
(`construction_tool`), whether the gizmo lies along the axes of the nose cone (its rotation against the part's), the
label of the button (`EVAConstructionModeEditor.coordSpaceText`), and the two labels the game writes on a click, in its
language (`Localizer.Format`); and the lines of `KSP.log`.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with the Breaking Ground expansion,
Harmony, ModuleManager, KSP Community Fixes 1.41.1, and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Two installs: *on
stock*, without this mod; *with this mod*, as installed. Both in French, in a 1280 × 720 window, interface at 100 %,
KSP started fresh: the spaces of the gizmos are kept from one part to the next until KSP quits.

## The protocol

The scene of the page of the fix, west of the space centre: Bill Kerman, an engineer, on EVA five metres from a Mk1
pod standing on three small nose cones, the one facing the camera turned by 45° about its own axis: in local space,
the gizmo turns with it.

1. Load the save, wait until every craft lies still, read the craft and Bill, and the two labels of the button.
2. Open the construction mode with the Move tool. Aim the camera at the turned nose cone, 6 m away, and click it: the
   coordinate space button shows under the tools. Read.
3. Pick the Rotate tool. Read.
4. Click the coordinate space button. Read.
5. Pick the Move tool. Read.
6. Click the button. Read.
7. Pick the Rotate tool. Read.

The save made without this mod,
[`construction-buttons-snap-button.sfs.zip`](../../../../ksp-auto-tests/construction/construction-buttons/checking/snap-button/construction-buttons-snap-button.sfs.zip),
is the starting point: loaded once with this mod, the game saved again once every craft has come to rest, and what
this mod wrote into the save taken out,
[`construction-buttons-snap-button-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-buttons/checking/snap-button/construction-buttons-snap-button-save-again.sfs.zip)
is the save both installs load, the one of [Checking the snap button](snap-button.md). Unzip it into the folder of a
sandbox game and load it from that game.

## The button at each step

The labels the game writes on a click, in French: *Absolu* for absolute space, *Local* for local space. The label of
the button before any click, in its prefab: *Absolute*, never translated.

On stock:

| step | gesture | tool | gizmo space | gizmo axes | label |
|---|---|---|---|---|---|
| Move tool | the nose cone selected with the Move tool | move | absolute | not the part's | Absolute |
| Rotate tool | the Rotate tool picked | rotate | local | the part's | Absolute |
| click, Rotate tool | the button clicked | rotate | absolute | not the part's | Absolu |
| back to the Move tool | the Move tool picked | move | absolute | not the part's | Absolu |
| click, Move tool | the button clicked | move | local | the part's | Local |
| back to the Rotate tool | the Rotate tool picked | rotate | absolute | not the part's | Local |

With this mod:

| step | gesture | tool | gizmo space | gizmo axes | label |
|---|---|---|---|---|---|
| Move tool | the nose cone selected with the Move tool | move | absolute | not the part's | Absolu |
| Rotate tool | the Rotate tool picked | rotate | local | the part's | Local |
| click, Rotate tool | the button clicked | rotate | absolute | not the part's | Absolu |
| back to the Move tool | the Move tool picked | move | absolute | not the part's | Absolu |
| click, Move tool | the button clicked | move | local | the part's | Local |
| back to the Rotate tool | the Rotate tool picked | rotate | absolute | not the part's | Absolu |

## What the measurements say

**On stock, the label reads *Absolute*, in English, with the Move tool and with the Rotate tool, whose gizmo turns
with the nose cone in local space; only a click writes the label of the new space, translated, and a change of tool
leaves it as it was: back to the Rotate tool, it reads *Local*, the space the Move tool was left in, while the gizmo
is in absolute space. With this mod as installed, the label reads, translated, the space of the gizmo of the tool in
use at every step.** The gizmos behave the same on both installs: each tool keeps its own space, and a click switches
the space of the tool in use. With this mod, `KSP.log` tells the label set each time a gizmo is asked for, once per
change of tool:

```
[NMW/ConstructionButtons] enabled True, snapIcon True, coordSpaceLabel True, log level Debug
[NMW/ConstructionButtons] Snap icon fix installed
[NMW/ConstructionButtons] Coordinate space label fix installed
[NMW/ConstructionButtons] [DEBUG] Snap icon set to snapped (construction mode opened)
[NMW/ConstructionButtons] [DEBUG] Coordinate space button set to World (move gizmo)
[NMW/ConstructionButtons] [DEBUG] Coordinate space button set to Self (rotate gizmo)
[NMW/ConstructionButtons] [DEBUG] Coordinate space button set to World (move gizmo)
[NMW/ConstructionButtons] [DEBUG] Coordinate space button set to World (rotate gizmo)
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
| The install: on stock, or with this mod | `coord-space-button` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `coord-space-button` | `python run.py --install stock --log coord-space-button-stock.log.gz > coord-space-button-stock.txt` |

With this mod, `setup.py` sets `logLevel = Debug` in its `ConstructionButtons` node, for `KSP.log` to tell each time
it sets a button. `run.py` picks the tools as their buttons do, clicks the nose cone where the game sees the pointer
over it, finds the coordinate space button by moving the pointer below the tools and reading the interface objects
under it (with this mod, its Construction Toolbar fix puts the tools lower than on stock), and clicks it as a mouse
does. It prints a raw log: one line per reading of the game. From it and the `KSP.log` of the session, `extract.py`
writes the tables of this page, and `validate.py --install stock` (or `fix`) checks what this page says of them, one
PASS or FAIL per claim: on both, every craft at rest and whole, Bill standing idle, the nose cone selected, both clicks
on the button, the game's label of absolute space other than the prefab's, the tools and the spaces of their gizmos
as in the tables, the gizmo along the nose cone in local space only, and the label of the new space after each click;
on stock, *Absolute* with the Move tool and with the Rotate tool, and *Local* back to the Rotate tool; with this mod,
the label of the space of the gizmo at every step, and `KSP.log` telling the label set twice for each gizmo. Each
script tells how to run it.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/construction/construction-buttons/checking/coord-space-button/`](../../../../ksp-auto-tests/construction/construction-buttons/checking/coord-space-button/);
the saves and the run that made the second one, in
[`checking/snap-button/`](../../../../ksp-auto-tests/construction/construction-buttons/checking/snap-button/), with
[Checking the snap button](snap-button.md):

- on stock: [`coord-space-button-stock.txt`](../../../../ksp-auto-tests/construction/construction-buttons/checking/coord-space-button/coord-space-button-stock.txt),
  [`coord-space-button-stock.log.gz`](../../../../ksp-auto-tests/construction/construction-buttons/checking/coord-space-button/coord-space-button-stock.log.gz);
- this mod as installed: [`coord-space-button-fix.txt`](../../../../ksp-auto-tests/construction/construction-buttons/checking/coord-space-button/coord-space-button-fix.txt),
  [`coord-space-button-fix.log.gz`](../../../../ksp-auto-tests/construction/construction-buttons/checking/coord-space-button/coord-space-button-fix.log.gz).
