# Checking the anchor: below 50 frames per second

Part of [No More Workarounds](../../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Ground Anchor](../README.md#checked): a base held in the air by its anchor on the Desert Airfield, loaded ten times
with the game capped at 30 frames per second, on stock and with this mod as installed.

Below 50 frames per second, a rendered frame lasts longer than a physics step, and KSP rivets an anchor again one
frame after it is loaded: [the rivet, one frame late](../README.md#the-rivet-one-frame-late). The reading is
[KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel), with the anchor of the base as target:
*Moved*, how far the base came to rest from where the load put it, negative downwards.
[KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight) reads the ground under it.

The install is that of [anchoring a base](anchoring.md): KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes
1.41.1, both instruments, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the
protocol; *Frame Limit* at 30 and vertical sync off in KSP's settings, which the game follows within a frame or so:
29.7 to 30.3 frames per second, measured over two seconds after the first load. Two installs: *on stock*, without
this mod; *with this mod*, as installed.

## The protocol

A base on the Desert Airfield: a Stamp-O-Tron ground anchor with one of the rover's batteries on top of it, deployed
on stock and saved after loads that left it in the air, 115 mm above the ground; beside it, an anchor alone, the rover
and Bill Kerman on EVA.

1. Load the save, wait until every craft but the rover lies still.
2. Set the anchor of the base as target, and *Record*.
3. Save the game, load that save, wait, *Record*; nine times.

The save made by hand on stock,
[`ground-anchor-below-50-frames-per-second.sfs.zip`](../../../../ksp-auto-tests/construction/ground-anchor/checking/below-50-frames-per-second/ground-anchor-below-50-frames-per-second.sfs.zip),
is the starting point: loaded once with this mod, the game saved again once every craft has come to rest, and what
this mod wrote into the save taken out,
[`ground-anchor-below-50-frames-per-second-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/ground-anchor/checking/below-50-frames-per-second/ground-anchor-below-50-frames-per-second-save-again.sfs.zip)
is the save both installs load. Unzip it into the folder of a sandbox game and load it from that game.

## The base, load after load

*Moved* of the base, in mm:

| load | on stock | with this mod |
|---|---|---|
| 1 | −0.244 | +0.000 |
| 2 | −0.973 | +0.000 |
| 3 | −0.973 | +0.000 |
| 4 | +0.143 | +0.000 |
| 5 | −0.243 | +0.000 |
| 6 | −0.243 | +0.000 |
| 7 | −0.973 | +0.000 |
| 8 | −0.973 | +0.000 |
| 9 | −0.973 | +0.000 |
| 10 | −0.974 | +0.000 |
| in all | −6.426 | +0.000 |

## What the measurements say

**On stock, the base goes down at almost every load.** Free for one physics step, the anchor falls 0.243 mm; for two,
0.973 mm: nine loads of ten, 6.4 mm in all, and nothing says it stops. The fourth went up by 0.143 mm: the Desert
Airfield is a static, and on stock it comes back up to tens of millimetres apart from one load to the next
([the culprit of the statics](../../../ground/statics/README.md)); at that load, it came back above the bottom of the
anchor, and pushed the base up before the rivet caught it.

**With this mod, the base does not move.** Frozen as it is unpacked, it stays where the load put it, *Moved* at 0.000
at every load, 115 mm above a ground that no longer moves. Either way it is small, but it depends on the frame rate:
the same base, from the same save, stays put on a fast computer and moves on a slow one.

## Played by a script

As in [anchoring a base](anchoring.md#played-by-a-script), in
[`ksp-auto-tests/construction/ground-anchor/automation/`](../../../../ksp-auto-tests/construction/ground-anchor/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `ground-anchor`, and the saves made by hand put into it | `_setup` | `python setup.py --step 1` |
| The save saved again with this mod | `_setup` | `python setup.py --step 3` |
| The install: on stock, or with this mod | `below-50-frames-per-second` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `below-50-frames-per-second` | `python run.py --install stock --log below-50-frames-per-second-stock.log.gz > below-50-frames-per-second-stock.txt` |

`setup.py` sets `FRAMERATE_LIMIT = 30` and `SYNC_VBL = 0` in KSP's `settings.cfg`, and with this mod
`logLevel = Debug` in its `GroundAnchor` node. `run.py` measures the frame rate after the first load. `validate.py
--install stock` (or `fix`) checks what this page says, one PASS or FAIL per claim: on both, ten loads, every craft but
the rover at rest at each wait, the base read at each load, 25 to 35 frames per second; on stock, the base going down
by more than 0.2 mm at more than half the loads, and by more than 0.5 mm in all; with this mod, `KSP.log` saying the
collider was lowered and twenty anchors frozen as they were unpacked, two at each load, and *Moved* within 0.01 mm at
every load.

Step 3 of `_setup` makes the save this page loads, as step 2 does for anchoring a base, and checks besides that the base
came to rest within 25 mm of where the save put it.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/construction/ground-anchor/checking/below-50-frames-per-second/`](../../../../ksp-auto-tests/construction/ground-anchor/checking/below-50-frames-per-second/):

- the save made by hand: [`ground-anchor-below-50-frames-per-second.sfs.zip`](../../../../ksp-auto-tests/construction/ground-anchor/checking/below-50-frames-per-second/ground-anchor-below-50-frames-per-second.sfs.zip);
- the save made again with this mod, which every run loads:
  [`ground-anchor-below-50-frames-per-second-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/ground-anchor/checking/below-50-frames-per-second/ground-anchor-below-50-frames-per-second-save-again.sfs.zip);
- saving it again (step 3 of `_setup`):
  [`save-again.txt`](../../../../ksp-auto-tests/construction/ground-anchor/checking/below-50-frames-per-second/save-again.txt),
  [`save-again.log.gz`](../../../../ksp-auto-tests/construction/ground-anchor/checking/below-50-frames-per-second/save-again.log.gz);
- on stock: [`below-50-frames-per-second-stock.txt`](../../../../ksp-auto-tests/construction/ground-anchor/checking/below-50-frames-per-second/below-50-frames-per-second-stock.txt),
  [`below-50-frames-per-second-stock.log.gz`](../../../../ksp-auto-tests/construction/ground-anchor/checking/below-50-frames-per-second/below-50-frames-per-second-stock.log.gz);
- this mod as installed: [`below-50-frames-per-second-fix.txt`](../../../../ksp-auto-tests/construction/ground-anchor/checking/below-50-frames-per-second/below-50-frames-per-second-fix.txt),
  [`below-50-frames-per-second-fix.log.gz`](../../../../ksp-auto-tests/construction/ground-anchor/checking/below-50-frames-per-second/below-50-frames-per-second-fix.log.gz).
