# Checking the snapping: two arms sagging each its own way

Part of [No More Workarounds](../../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Snap](../README.md#checked): two TD-12 decouplers, each at the end of an arm sticking out of the same hub,
one east, one west, each arm sagging about its own axis; snapping on, a handle of the gizmo of each clicked in Absolute
mode without any drag, with the Move tool, then, the save loaded again, with the Rotate tool, on stock and with this
mod as installed.

Two readings, both from the game, by KSP-Util-MCPServer: how far a click moved or turned a decoupler
(`construction_gizmo`), and how each decoupler sits on the tank it hangs from (`locate_part`): how far along its arm
its origin is from the tank's, how far aside the axis of the tank, and the angle between the two nodes that join them.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with the Breaking Ground expansion,
Harmony, ModuleManager, KSP Community Fixes 1.41.1, and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Two installs: *on
stock*, without this mod; *with this mod*, as installed. Snapping is on.

## The protocol

The vessel, on the launch pad of Kerbin, launched from
[`Flex-Arms.craft`](../../../../ksp-auto-tests/construction/construction-snap/checking/two-arms/Flex-Arms.craft): a full
Kerbodyne S3-3600 standing, the root; a Rockomax HubMax on it; out of each side of the hub, east and west, an arm of two
Modular Girder Segments, a full FL-T400 at their end and a TD-12 decoupler on the top node of the tank, its origin
1.0317 m from the tank's; the Mk1 pod Bill Kerman came out of, on the north side of the hub. Each arm sags about its
own axis under its tank, by 0.4° and 0.6°. Bill, an engineer, stands on the pad north of the hub, within reach of
both decouplers. The arms are shorter than the one of [the click](click.md), for Bill to reach both.

1. Load the save, wait until every craft lies still, read both decouplers.
2. For the east decoupler, then the west one: open the construction panel with the Move tool, turn the camera to the
   decoupler, click it, switch its gizmo to Absolute, click a handle without dragging, twice; release it with the
   Place tool, wait until every craft lies still, read both decouplers; close the panel.
3. Load the save again, wait, read both decouplers.
4. The same as 2 with the Rotate tool, one click on each.

The save made by hand on stock,
[`construction-snap-two-arms.sfs.zip`](../../../../ksp-auto-tests/construction/construction-snap/checking/two-arms/construction-snap-two-arms.sfs.zip),
is the starting point: loaded once with this mod, the game saved again once every craft has come to rest, and what
this mod wrote into the save taken out,
[`construction-snap-two-arms-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-snap/checking/two-arms/construction-snap-two-arms-save-again.sfs.zip)
is the save both installs load. Unzip it into the folder of a sandbox game and load it from that game.

## The clicks and the decouplers

| | on stock | with this mod |
|---|---|---|
| Move, first click on the east decoupler | 57.50 mm, ends 43.18 mm aside | 31.73 mm, ends 1.0000 m along, 0.13 mm aside |
| Move, first click on the west decoupler | 44.72 mm, ends 34.99 mm aside | 31.72 mm, ends 1.0000 m along, 0.12 mm aside |
| Move, second click, east and west | 0.01 mm, 0.03 mm | 0.00 mm, 0.00 mm |
| Rotate, the click on the east decoupler | 4.70° | 0.00° |
| Rotate, the click on the west decoupler | 5.63° | 0.00° |

How each decoupler sits on its tank, on stock:

| | decoupler | along the arm | aside the axis | angle between the nodes |
|---|---|---|---|---|
| at the start | east | 1.0317 m | 0.08 mm | 0.00° |
| at the start | west | 1.0317 m | 0.08 mm | 0.00° |
| after the Move clicks on the east decoupler | east | 0.9989 m | 43.18 mm | 0.00° |
| after the Move clicks on the west decoupler | west | 0.9996 m | 34.99 mm | 0.00° |
| loaded again | east | 1.0317 m | 0.08 mm | 0.00° |
| loaded again | west | 1.0317 m | 0.08 mm | 0.00° |
| after the Rotate click on the east decoupler | east | 1.0318 m | 4.08 mm | 4.70° |
| after the Rotate click on the west decoupler | west | 1.0318 m | 4.08 mm | 5.63° |

With this mod:

| | decoupler | along the arm | aside the axis | angle between the nodes |
|---|---|---|---|---|
| at the start | east | 1.0317 m | 0.08 mm | 0.00° |
| at the start | west | 1.0317 m | 0.08 mm | 0.00° |
| after the Move clicks on the east decoupler | east | 1.0000 m | 0.13 mm | 0.00° |
| after the Move clicks on the west decoupler | west | 1.0000 m | 0.12 mm | 0.00° |
| loaded again | east | 1.0317 m | 0.08 mm | 0.00° |
| loaded again | west | 1.0317 m | 0.08 mm | 0.00° |
| after the Rotate click on the east decoupler | east | 1.0317 m | 0.21 mm | 0.00° |
| after the Rotate click on the west decoupler | west | 1.0317 m | 0.21 mm | 0.00° |

The full tables, both decouplers at every reading, are in the Markdown the scripts write (below).

## What the measurements say

**On stock, each decoupler is thrown its own way off the lines of its arm; with this mod as installed, both fall onto
the grid of the vessel as it was built, whichever way their arm sags.** On stock, the Move click rounds each decoupler
against the axes of the game's world, which neither arm follows: the east one ends 43 mm aside the axis of its tank,
the west one 35 mm, each its own way. The Rotate click tilts them by 4.70° and 5.63° on their tanks. With this mod, the
Move click rounds the offset of each decoupler from its tank in the frame of the vessel: 1.0317 m along its arm becomes
1.0000 m, the nearest step of 0.2 m, as in the editor, where a decoupler attached to a tank is not on the grid either;
nothing aside, on both arms alike, and a second click leaves them there. Their rotation in that frame being on the grid
of 15° already, the Rotate click leaves both as they are, although their arms sag in opposite ways.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer, the same as for [the click](click.md#played-by-a-script),
in the folder `two-arms` of
[`ksp-auto-tests/construction/construction-snap/automation/`](../../../../ksp-auto-tests/construction/construction-snap/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `construction-snap`, and the saves made by hand put into it | `_setup` | `python setup.py --step 1` |
| The save saved again with this mod | `_setup` | `python setup.py --step 3` |
| The install: on stock, or with this mod | `two-arms` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `two-arms` | `python run.py --install stock --log two-arms-stock.log.gz > two-arms-stock.txt` |

`validate.py --install stock` (or `fix`) checks what this page says, one PASS or FAIL per claim: on both, that each
click selected its decoupler, its gizmo in Absolute mode, two Move clicks then one Rotate click on each, without a
drag, snapping on, every craft at rest at each wait, both decouplers on their nodes at the start and loaded again; on
stock, that the first Move click sent each more than 10 mm aside the axis of its tank, and the Rotate click turned each
by more than 1°; with this mod, that the first Move click put each 1 m along its arm within 1 mm of the axis, the
second click within 0.1 mm, the Rotate click within 0.1°, `KSP.log` telling six parts snapped. Step 3 of `_setup`
checks the save it makes: this mod running, every craft at rest, both decouplers on their nodes, the save holding the
arms and Bill as the save it started from, nothing of this mod left in it.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/construction/construction-snap/checking/two-arms/`](../../../../ksp-auto-tests/construction/construction-snap/checking/two-arms/):

- the craft: [`Flex-Arms.craft`](../../../../ksp-auto-tests/construction/construction-snap/checking/two-arms/Flex-Arms.craft);
- the save made by hand: [`construction-snap-two-arms.sfs.zip`](../../../../ksp-auto-tests/construction/construction-snap/checking/two-arms/construction-snap-two-arms.sfs.zip);
- the save made again with this mod, which every run loads:
  [`construction-snap-two-arms-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-snap/checking/two-arms/construction-snap-two-arms-save-again.sfs.zip);
- saving it again (step 3 of `_setup`):
  [`save-again.txt`](../../../../ksp-auto-tests/construction/construction-snap/checking/two-arms/save-again.txt),
  [`save-again.log.gz`](../../../../ksp-auto-tests/construction/construction-snap/checking/two-arms/save-again.log.gz);
- on stock: [`two-arms-stock.txt`](../../../../ksp-auto-tests/construction/construction-snap/checking/two-arms/two-arms-stock.txt),
  [`two-arms-stock.log.gz`](../../../../ksp-auto-tests/construction/construction-snap/checking/two-arms/two-arms-stock.log.gz);
- this mod as installed: [`two-arms-fix.txt`](../../../../ksp-auto-tests/construction/construction-snap/checking/two-arms/two-arms-fix.txt),
  [`two-arms-fix.log.gz`](../../../../ksp-auto-tests/construction/construction-snap/checking/two-arms/two-arms-fix.log.gz).
