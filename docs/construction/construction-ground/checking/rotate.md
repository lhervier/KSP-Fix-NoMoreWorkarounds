# Checking the ground: turning a part into it

Part of [No More Workarounds](../../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Ground](../README.md#checked): a truss segment of a base on Minmus turned into the ground with the gizmo
of the Rotate tool, on stock and with this mod as installed, and the base saved and loaded again.

The readings and the installs are those of
[Checking the ground: moving a part into it](move.md): how far the gizmo turned the segment, the tilt of every part of
the base, and where the anchor comes back at a load
([KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel)); KSP 1.12.5 with the Breaking Ground
expansion, Harmony, ModuleManager, KSP Community Fixes 1.41.1, the instrument and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer); *on stock*, without this mod, and *with this
mod*, as installed; snapping off.

## The protocol

The same base, from its own copy of the same save: a ground anchor on Minmus and three Modular Girder Segments on it,
the third hanging down from the far end of the second, its bottom 0.42 m above the ground.

1. Load the save, wait until every craft lies still, record the anchor, read the tilt of every part.
2. Open the construction panel, Move tool, click the third segment, drag its gizmo 0.35 m down: its bottom is still
   above the ground. Release it with the Place tool.
3. Rotate tool, click the segment again, drag its gizmo 45° around its horizontal axis *x*: turned that far, a corner
   of the segment goes into the ground. The segment is released between the two tools: on stock, a part switched
   between tools while selected is released with colliders that collide with nothing.
4. Read the base, the segment still selected; release it, wait until every craft lies still, read the base again.
5. Save the game, load that save, wait, record the anchor, read the base.

The save made by hand,
[`construction-ground-rotate.sfs.zip`](../../../../ksp-auto-tests/construction/construction-ground/checking/rotate/construction-ground-rotate.sfs.zip),
is a copy of that of the move, made on stock. As for the move, it is the starting point: loaded once with this mod,
saved again once at rest, what this mod wrote taken out,
[`construction-ground-rotate-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-ground/checking/rotate/construction-ground-rotate-save-again.sfs.zip)
is the save both installs load.

## The segment, the base and the anchor

| | on stock | with this mod |
|---|---|---|
| the segment, moved down by the Move gizmo | 0.350 m, of the 0.35 m asked | 0.350 m, of the 0.35 m asked |
| the segment, turned by the Rotate gizmo | 45.00°, of the 45° asked | 15.75°, where it touches the ground |
| the base released: largest change of tilt | 0.04° | 0.00° |
| the base loaded again: largest change of tilt | 0.23° | 0.01° |
| the anchor loaded again: *Moved* | +0.000 mm | −0.000 mm |

The tilt of each part, in degrees from the vertical, on stock:

| part | at the start | after the gizmos | released | loaded again |
|---|---|---|---|---|
| anchor | 0.03° | 0.03° | 0.03° | 0.02° |
| segment 1 | 0.00° | 0.00° | 0.03° | 0.13° |
| segment 2 | 90.00° | 90.00° | 89.96° | 89.77° |
| segment 3 | 180.00° | 135.00° | 134.99° | 134.99° |

With this mod:

| part | at the start | after the gizmos | released | loaded again |
|---|---|---|---|---|
| anchor | 0.02° | 0.02° | 0.02° | 0.03° |
| segment 1 | 0.00° | 0.00° | 0.00° | 0.00° |
| segment 2 | 90.00° | 90.00° | 90.00° | 90.00° |
| segment 3 | 180.00° | 164.25° | 164.25° | 164.25° |

## What the measurements say

**On stock, nothing stops the segment from turning into the ground, and it stays there; with this mod as installed,
it stops turning where it touches the ground.** On stock, the segment turns the whole 45°: with this mod, the same
segment, from the same pose, touches the ground at 15.75°, so that on stock a corner goes into it. Unlike the
segment driven half into the ground by the Move gizmo, that corner is not pushed out: the base keeps its shape, within
0.23°, and its anchor its place, released and loaded again. The part is left in the ground, a placement the game
accepts. With this mod, the segment stops at 15.75°, `KSP.log` saying where, and nothing moves.

## Played by a script

The scripts are those of [moving a part into it](move.md#played-by-a-script), in the folder `rotate` of
[`ksp-auto-tests/construction/construction-ground/automation/`](../../../../ksp-auto-tests/construction/construction-ground/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `construction-ground`, and the saves made by hand put into it | `_setup` | `python setup.py --step 1` |
| The save saved again with this mod | `_setup` | `python setup.py --step 3` |
| The install: on stock, or with this mod | `rotate` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `rotate` | `python run.py --install stock --log rotate-stock.log.gz > rotate-stock.txt` |

`validate.py --install stock` (or `fix`) checks what this page says, one PASS or FAIL per claim: on both, that every
click selected the segment, without snapping, the segment went the 0.35 m down asked, every craft at rest at each
wait, the edited save holding the base; on stock, that the segment turned the 45° asked; with this mod, that it
stopped between 5 and 40°, `KSP.log` saying so, no part turned by more than 0.5°, released or loaded again, the anchor
back within 1 mm. Step 3 of `_setup` checks the save it makes as step 2 does for the move.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/construction/construction-ground/checking/rotate/`](../../../../ksp-auto-tests/construction/construction-ground/checking/rotate/):

- the save made by hand: [`construction-ground-rotate.sfs.zip`](../../../../ksp-auto-tests/construction/construction-ground/checking/rotate/construction-ground-rotate.sfs.zip);
- the save made again with this mod, which every run loads:
  [`construction-ground-rotate-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-ground/checking/rotate/construction-ground-rotate-save-again.sfs.zip);
- saving it again (step 3 of `_setup`):
  [`save-again.txt`](../../../../ksp-auto-tests/construction/construction-ground/checking/rotate/save-again.txt),
  [`save-again.log.gz`](../../../../ksp-auto-tests/construction/construction-ground/checking/rotate/save-again.log.gz);
- on stock: [`rotate-stock.txt`](../../../../ksp-auto-tests/construction/construction-ground/checking/rotate/rotate-stock.txt),
  [`rotate-stock.log.gz`](../../../../ksp-auto-tests/construction/construction-ground/checking/rotate/rotate-stock.log.gz);
- this mod as installed: [`rotate-fix.txt`](../../../../ksp-auto-tests/construction/construction-ground/checking/rotate/rotate-fix.txt),
  [`rotate-fix.log.gz`](../../../../ksp-auto-tests/construction/construction-ground/checking/rotate/rotate-fix.log.gz).
