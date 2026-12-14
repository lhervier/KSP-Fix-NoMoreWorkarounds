# Checking the ground: moving a part into it

Part of [No More Workarounds](../../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Ground](../README.md#checked): a truss segment of a base on Minmus driven into the ground with the gizmo
of the Move tool, on stock and with this mod as installed, and the base saved and loaded again.

Three readings, all from the game: how far the gizmo moved the segment; the tilt of every part of the base, the angle
of its up axis from the vertical, which tells its shape; and where the anchor of the base comes back at a load, read by
[KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel) with the anchor as target (*Moved*: how
far it came to rest from where the save put it).

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with the Breaking Ground expansion,
Harmony, ModuleManager, KSP Community Fixes 1.41.1, the instrument, and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Two installs: *on
stock*, without this mod; *with this mod*, as installed. Snapping is off: with it, the gizmo in *Absolute* mode rounds
the position of the part against the axes of the world, not those of the base, and takes it off its axis.

## The protocol

The base of [Why it matters](../README.md#why-it-matters), built on stock by hand, on Minmus: a Stamp-O-Tron ground
anchor, the root of the base, and three Modular Girder Segments on it, the first standing on the anchor, the second
lying across from its top, the third hanging down from the far end of the second, its bottom 0.42 m above the ground;
Bill Kerman, an engineer, on EVA beside it.

1. Load the save, wait until every craft lies still, record the anchor, read the tilt of every part.
2. Open the construction panel, Move tool, click the third segment, drag its gizmo 0.7 m down along its vertical axis:
   half the height of the segment into the ground.
3. Read the base, the segment still selected; release it with the Place tool, wait until every craft lies still, read
   the base again.
4. Save the game, load that save, wait, record the anchor, read the base.

The save made by hand, [`construction-ground-move.sfs.zip`](../../../../ksp-auto-tests/construction/construction-ground/checking/move/construction-ground-move.sfs.zip),
was made on stock, where the collider of the anchor stops 20.8 mm above its bottom: this mod brings it down to the
bottom, and the first load with this mod puts the base back on the ground, 19 mm higher. It is the starting point:
loaded once with this mod, the game saved again once every craft has come to rest, and what this mod wrote into the
save taken out,
[`construction-ground-move-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-ground/checking/move/construction-ground-move-save-again.sfs.zip)
is the save both installs load. Unzip it into the folder of a sandbox game and load it from that game.

How far the segment can go matters on stock. Driven 1 m down, it passes under the surface of the ground, which has no
thickness, and stays there: nothing pushes it out, and the base keeps its shape. Half into the ground, as here, the
ground still pushes it out.

## The segment, the base and the anchor

| | on stock | with this mod |
|---|---|---|
| the segment, moved by the gizmo | 0.700 m, of the 0.7 m asked | 0.422 m, where it touches the ground |
| the base released: largest change of tilt | 1.55° | 0.00° |
| the base loaded again: largest change of tilt | 3.70° | 0.03° |
| the anchor loaded again: *Moved* | +151.578 mm | +0.000 mm |

The tilt of each part, in degrees from the vertical, on stock:

| part | at the start | after the gizmo | released | loaded again |
|---|---|---|---|---|
| anchor | 0.00° | 0.00° | 0.00° | 2.29° |
| segment 1 | 0.00° | 0.00° | 0.86° | 3.28° |
| segment 2 | 90.00° | 89.99° | 88.45° | 86.30° |
| segment 3 | 180.00° | 180.00° | 178.54° | 176.69° |

With this mod:

| part | at the start | after the gizmo | released | loaded again |
|---|---|---|---|---|
| anchor | 0.00° | 0.00° | 0.00° | 0.03° |
| segment 1 | 0.00° | 0.00° | 0.00° | 0.00° |
| segment 2 | 90.00° | 89.99° | 89.99° | 89.99° |
| segment 3 | 180.00° | 180.00° | 180.00° | 180.00° |

The change of tilt of the third segment is counted from its pose after the gizmo, where it was placed; that of the
other parts from the start.

## What the measurements say

**On stock, nothing stops the segment, and the base pays for it at once and at the next load; with this mod as
installed, the segment stops at the ground, and the base keeps its shape.** On stock, the segment goes the whole
0.7 m, half into the ground. Released, it is pushed out, and bends the base on its way: every part turns, by up to
1.55°. The save keeps the segment where the gizmo left it, under the ground: loaded again, it is pushed out again, the
base bends by up to 3.70°, and lifts its anchor 151.6 mm off the ground, where the anchor, riveted again, holds it in
the air. With this mod, the segment stops after 0.422 m, its bottom on the ground, and nothing moves, released or
loaded again.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves, and move the mouse pointer: nobody may use
the mouse meanwhile. In
[`ksp-auto-tests/construction/construction-ground/automation/`](../../../../ksp-auto-tests/construction/construction-ground/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `construction-ground`, and the saves made by hand put into it | `_setup` | `python setup.py --step 1` |
| The save saved again with this mod | `_setup` | `python setup.py --step 2` |
| The install: on stock, or with this mod | `move` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `move` | `python run.py --install stock --log move-stock.log.gz > move-stock.txt` |

`setup.py` turns snapping off in `settings.cfg`, and with this mod sets `logLevel = Debug` in its `ConstructionGround`
node, for `KSP.log` to tell where the ground stopped the segment. `run.py` prints a raw log: a section per step, one
line per reading of the game. From it and the `KSP.log` of the session, `extract.py` writes the tables of this page,
and `validate.py --install stock` (or `fix`) checks what this page says of them, one PASS or FAIL per claim: on both,
that every click selected the segment, without snapping, every craft at rest at each wait, the edited save holding
the base; on stock, that the segment went the 0.7 m asked, the base loaded again bent by more than 1°, its anchor
lifted by more than 50 mm; with this mod, that the segment stopped between 0.3 and 0.6 m, `KSP.log` saying so, no part
turned by more than 0.5°, released or loaded again, the anchor back within 1 mm. Each script tells how to run it.

Step 2 of `_setup` makes the save this page loads: it installs this mod, loads the save made by hand, waits until every
craft lies still, records the anchor, saves the game and takes out of the save what this mod wrote. It checks what it
made, one PASS or FAIL per claim: this mod running, every craft at rest, KSP putting the base back on the ground once
at most, the anchor within 25 mm of where the save put it, the save holding the base, Bill and the pod, landed, and
nothing of this mod left in it.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/construction/construction-ground/checking/move/`](../../../../ksp-auto-tests/construction/construction-ground/checking/move/):

- the save made by hand: [`construction-ground-move.sfs.zip`](../../../../ksp-auto-tests/construction/construction-ground/checking/move/construction-ground-move.sfs.zip);
- the save made again with this mod, which every run loads:
  [`construction-ground-move-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-ground/checking/move/construction-ground-move-save-again.sfs.zip);
- saving it again (step 2 of `_setup`):
  [`save-again.txt`](../../../../ksp-auto-tests/construction/construction-ground/checking/move/save-again.txt),
  [`save-again.log.gz`](../../../../ksp-auto-tests/construction/construction-ground/checking/move/save-again.log.gz);
- on stock: [`move-stock.txt`](../../../../ksp-auto-tests/construction/construction-ground/checking/move/move-stock.txt),
  [`move-stock.log.gz`](../../../../ksp-auto-tests/construction/construction-ground/checking/move/move-stock.log.gz);
- this mod as installed: [`move-fix.txt`](../../../../ksp-auto-tests/construction/construction-ground/checking/move/move-fix.txt),
  [`move-fix.log.gz`](../../../../ksp-auto-tests/construction/construction-ground/checking/move/move-fix.log.gz).
