# Checking the snapping: a click on a handle in Absolute mode

Part of [No More Workarounds](../../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Snap](../README.md#checked): a TD-12 decoupler at the end of a cantilevered arm, snapping on, a handle of
its gizmo clicked in Absolute mode without any drag, with the Move tool, then with the Rotate tool, on stock and with
this mod as installed.

Two readings, both from the game, by KSP-Util-MCPServer: how far a click moved or turned the decoupler
(`construction_gizmo`), and how the decoupler sits on the tank it hangs from (`locate_part`): how far along the arm its
origin is from the tank's, how far aside the axis of the tank, and the angle between the two nodes that join them.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with the Breaking Ground expansion,
Harmony, ModuleManager, KSP Community Fixes 1.41.1, and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Two installs: *on
stock*, without this mod; *with this mod*, as installed. Snapping is on.

## The protocol

The arm of [Construction Drift](../../construction-drift/checking/translate.md#the-protocol), on the launch pad of Kerbin,
launched from
[`Flex-Arm.craft`](../../../../ksp-auto-tests/construction/construction-snap/checking/click/Flex-Arm.craft): a full
Kerbodyne S3-3600 standing, the root; a Rockomax HubMax on it; four Modular Girder Segments sticking out of the hub; a
full FL-T400 at their end; a TD-12 decoupler on the top node of the tank, its origin 1.0317 m from the tank's, 40 kg,
light enough for an engineer alone on Kerbin; the Mk1 pod Bill Kerman came out of. Its end sags by 1.6° under the
tank. Bill, an engineer, stands on the pad under the arm.

1. Load the save, wait until every craft lies still, read the decoupler.
2. Open the construction panel, Move tool, click the decoupler, switch its gizmo to Absolute, click a handle without
   dragging, twice.
3. Release it with the Place tool, wait until every craft lies still, read it.
4. Load the save again, wait, read the decoupler.
5. Rotate tool, click the decoupler, switch its gizmo to Absolute, click a handle without dragging, once.
6. Release it, wait, read it.

The save made by hand on stock,
[`construction-snap-click.sfs.zip`](../../../../ksp-auto-tests/construction/construction-snap/checking/click/construction-snap-click.sfs.zip),
is the starting point: loaded once with this mod, the game saved again once every craft has come to rest, and what
this mod wrote into the save taken out,
[`construction-snap-click-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-snap/checking/click/construction-snap-click-save-again.sfs.zip)
is the save both installs load. Unzip it into the folder of a sandbox game and load it from that game.

## The clicks and the decoupler

| | on stock | with this mod |
|---|---|---|
| Move, first click: how far the decoupler went | 78.79 mm | 31.72 mm |
| Move, second click | 0.19 mm | 0.00 mm |
| Rotate, the click: how far it turned | 3.19° | 0.00° |

How the decoupler sits on its tank, on stock:

| | along the arm | aside the axis | angle between the nodes |
|---|---|---|---|
| at the start | 1.0317 m | 0.09 mm | 0.00° |
| after the Move click | 0.9975 m | 70.95 mm | 0.00° |
| loaded again | 1.0317 m | 0.09 mm | 0.00° |
| after the Rotate click | 1.0318 m | 4.09 mm | 3.19° |

With this mod:

| | along the arm | aside the axis | angle between the nodes |
|---|---|---|---|
| at the start | 1.0317 m | 0.09 mm | 0.00° |
| after the Move click | 1.0000 m | 0.12 mm | 0.00° |
| loaded again | 1.0317 m | 0.09 mm | 0.00° |
| after the Rotate click | 1.0317 m | 0.17 mm | 0.00° |

## What the measurements say

**On stock, a click without a drag throws the decoupler off the arm's lines; with this mod as installed, it puts it on
the grid of the vessel as it was built, or leaves it where it is.** On stock, the Move click rounds the decoupler
against the axes of the game's world: it goes 79 mm, and ends 71 mm aside the axis of its tank. The Rotate click tilts
it by 3.19° on its tank. How far depends on how the axes of the world lie against the ground at the moment of the
click, which changes from one session to the next (12.09° in an earlier session), up to half a step on every axis.
With this mod, the Move click rounds the offset of the decoupler from its tank in the frame of the vessel: 1.0317 m
along the arm becomes 1.0000 m, the nearest step of 0.2 m, as in the editor, nothing aside; a second click leaves it
there. Its rotation in that frame being on the grid of 15° already, the Rotate click leaves it as it is, although the
arm sags by 1.6° under it.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves, and move the mouse pointer: nobody may use
the mouse meanwhile. In
[`ksp-auto-tests/construction/construction-snap/automation/`](../../../../ksp-auto-tests/construction/construction-snap/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `construction-snap`, and the save made by hand put into it | `_setup` | `python setup.py --step 1` |
| The save saved again with this mod | `_setup` | `python setup.py --step 2` |
| The install: on stock, or with this mod | `click` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `click` | `python run.py --install stock --log click-stock.log.gz > click-stock.txt` |

`setup.py` turns snapping on in `settings.cfg`, and with this mod sets `logLevel = Debug` in its `ConstructionSnap`
node, for `KSP.log` to tell each part it snapped. `run.py` prints a raw log: a section per step, one line per reading
of the game. From it and the `KSP.log` of the session, `extract.py` writes the tables of this page, and `validate.py
--install stock` (or `fix`) checks what this page says of them, one PASS or FAIL per claim: on both, that each click
selected the decoupler, its gizmo in Absolute mode, three clicks without a drag, snapping on, every craft at rest at
each wait, the decoupler on its node at the start and loaded again; on stock, that the Move click sent it more than
10 mm aside the axis of its tank, and the Rotate click turned it by more than 1°; with this mod, that the Move click
put it 1 m along the arm within 1 mm of the axis, the second click within 0.1 mm, the Rotate click within 0.1°,
`KSP.log` telling three parts snapped. Each script tells how to run it.

Step 2 of `_setup` makes the save this page loads: it installs this mod, loads the save made by hand, waits until every
craft lies still, reads the decoupler, saves the game and takes out of the save what this mod wrote. It checks what it
made, one PASS or FAIL per claim: this mod running, every craft at rest, the decoupler on its node, the save holding
the arm and Bill as the save it started from, and nothing of this mod left in it.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/construction/construction-snap/checking/click/`](../../../../ksp-auto-tests/construction/construction-snap/checking/click/):

- the craft of the arm: [`Flex-Arm.craft`](../../../../ksp-auto-tests/construction/construction-snap/checking/click/Flex-Arm.craft);
- the save made by hand: [`construction-snap-click.sfs.zip`](../../../../ksp-auto-tests/construction/construction-snap/checking/click/construction-snap-click.sfs.zip);
- the save made again with this mod, which every run loads:
  [`construction-snap-click-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-snap/checking/click/construction-snap-click-save-again.sfs.zip);
- saving it again (step 2 of `_setup`):
  [`save-again.txt`](../../../../ksp-auto-tests/construction/construction-snap/checking/click/save-again.txt),
  [`save-again.log.gz`](../../../../ksp-auto-tests/construction/construction-snap/checking/click/save-again.log.gz);
- on stock: [`click-stock.txt`](../../../../ksp-auto-tests/construction/construction-snap/checking/click/click-stock.txt),
  [`click-stock.log.gz`](../../../../ksp-auto-tests/construction/construction-snap/checking/click/click-stock.log.gz);
- this mod as installed: [`click-fix.txt`](../../../../ksp-auto-tests/construction/construction-snap/checking/click/click-fix.txt),
  [`click-fix.log.gz`](../../../../ksp-auto-tests/construction/construction-snap/checking/click/click-fix.log.gz).
