# Checking the anchor: anchoring a base

Part of [No More Workarounds](../../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Ground Anchor](../README.md#checked): a ground anchor deployed on the desert of Kerbin, alone, then with a battery on
top of it, each saved and loaded twice, on stock and with this mod as installed.

<img src="../imgs/ground-anchor.gif" width="640" alt="On stock: Bill deploys a ground anchor from his inventory and sets one of the rover's batteries on top of it: its screws go into the ground; saved and loaded, the anchor comes back a few millimetres higher, its screws showing; saved and loaded again, the base stands in the air on its screws">

*The anchor with a battery of this page, on stock: deployed, then saved and loaded twice, the loads cut to a second.*

Two instruments take the readings, both with the anchor as target.
[KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel) reads *Settled*, the distance from the
centre of Kerbin to the anchor's origin once physics runs; *On rails*, where the load put it before; *Moved*, the
difference. [KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight) reads *Ground under
craft*, the collider of the ground under the anchor. The height of the anchor above the ground, in the tables below,
is *Settled*, less the radius of Kerbin, 600,000,000 mm, less *Ground under craft*.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with Harmony, ModuleManager, KSP Community
Fixes 1.41.1, both instruments, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays
the protocol. Two installs: *on stock*, without this mod; *with this mod*, as installed.

## The protocol

Bill Kerman, an engineer, on EVA beside a rover on the desert of Kerbin, a ground anchor in his inventory.

1. Load the save, wait until every craft but the rover lies still.
2. Walk Bill 3 m away from the rover: the anchor shows in front of him, and touching the rover, it would be refused.
3. Open Bill's part action window, click the deploy icon of the anchor in his inventory, press the jump key; wait
   until the anchor is riveted, its screws in.
4. For the anchor with a battery: in EVA construction mode, with the Place tool, click one of the rover's batteries,
   then the top of the anchor: the battery is attached to it.
5. Set the anchor as target, and *Record* in both instruments.
6. Save the game, load that save, wait, *Record*; twice.

The anchor alone first; then the save loaded again, and the anchor with a battery. Every craft but the rover: on
stock, the rover may creep at a load, its wheels sliding at 8 mm/s for minutes; it plays no part in the measurement.

The save made by hand on stock, [`ground-anchor-anchoring.sfs.zip`](../../../../ksp-auto-tests/construction/ground-anchor/checking/anchoring/ground-anchor-anchoring.sfs.zip),
is the starting point: loaded once with this mod, the game saved again once every craft has come to rest, and what
this mod wrote into the save taken out,
[`ground-anchor-anchoring-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/ground-anchor/checking/anchoring/ground-anchor-anchoring-save-again.sfs.zip)
is the save both installs load. Unzip it into the folder of a sandbox game and load it from that game.

## The anchor alone and the anchor with a battery

The height of the anchor above the ground, in mm, and *Moved*:

| | on stock | | with this mod | |
|---|---|---|---|---|
| | height | *Moved* | height | *Moved* |
| the anchor alone, deployed | −20.82 | | +0.00 | |
| first load | +20.46 | −363.43 | +0.00 | +0.00 |
| second load | +19.47 | −323.46 | +0.10 | +0.09 |
| the anchor with a battery, deployed | −20.84 | | +0.00 | |
| first load | +20.53 | −324.38 | +0.02 | +0.03 |
| second load | +316.44 | −0.24 | +0.02 | +0.00 |

*Moved* is empty for an anchor just deployed: no load has put it anywhere yet.

## What the measurements say

**On stock, a load puts the anchor 41 mm higher than it was deployed.** Deployed, it rests on its collider, its origin
20.8 mm under the ground; loaded, its origin is 19.5 to 20.5 mm above it. That is
[the anchor's model](../README.md#the-anchors-model): its collider's 20.8 mm, counted the wrong way. An anchor alone
stays there at every load. That is the case KSP Community Fixes' issue
[#214](https://github.com/KSPModdingLibs/KSPCommunityFixes/issues/214) reports.

**On stock, every load first raises the anchor to the height KSP computes.** *Moved* is the pass of
`Vessel.CheckGroundCollision` putting it back down from there, 32 to 36 cm. For an anchor alone, the pass runs at
every load. For the anchor with a battery, at the first load only: at the second, the base stays where the load
raised it, 316 mm above the ground, its screws in the air, held there by its anchor. That is
[the height KSP computes](../README.md#the-height-ksp-computes).

**With this mod, the anchor and the base stay where they were deployed.** The load puts them back where they were
saved, and every reading is within 0.1 mm of the ground, alone or with the battery, at both loads.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves, and move the mouse pointer: nobody may use
the mouse meanwhile. In
[`ksp-auto-tests/construction/ground-anchor/automation/`](../../../../ksp-auto-tests/construction/ground-anchor/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `ground-anchor`, and the saves made by hand put into it | `_setup` | `python setup.py --step 1` |
| The save saved again with this mod | `_setup` | `python setup.py --step 2` |
| The install: on stock, or with this mod | `anchoring` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `anchoring` | `python run.py --install stock --log anchoring-stock.log.gz > anchoring-stock.txt` |

With this mod, `setup.py` sets `logLevel = Debug` in its `GroundAnchor` node, for `KSP.log` to tell each anchor it
freezes as it is unpacked. `run.py` deploys the anchor as the jump key does, through the tool `deploy_ground_part` of
KSP-Util-MCPServer, once the deploy icon is clicked; the clicks go where the game shows the slots and the parts. It
prints a raw log: a section per step, one line per reading of the game. From it and the `KSP.log` of the session,
`extract.py` writes the tables of this page, and `validate.py --install stock` (or `fix`) checks what this page says
of them, one PASS or FAIL per claim: on both, six loads, every craft but the rover at rest at each wait, two anchors
deployed and riveted, the battery on its anchor, every reading taken; on stock, the anchor deployed 18 to 23 mm under
the ground, the anchor alone back 15 to 25 mm above it at each load, the base more than 100 mm above it at its second
load; with this mod, `KSP.log` saying the collider was lowered and four anchors frozen as they were unpacked, and
every reading within 1 mm of the ground. Each script tells how to run it.

Step 2 of `_setup` makes the save this page loads: it installs this mod, loads the save made by hand, waits until every
craft lies still, saves the game and takes out of the save what this mod wrote. It checks what it made, one PASS or
FAIL per claim: this mod running, every craft at rest and loaded, KSP putting a craft back on the ground once at most,
the save holding Bill and the rover, landed, and nothing of this mod left in it.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/construction/ground-anchor/checking/anchoring/`](../../../../ksp-auto-tests/construction/ground-anchor/checking/anchoring/):

- the save made by hand: [`ground-anchor-anchoring.sfs.zip`](../../../../ksp-auto-tests/construction/ground-anchor/checking/anchoring/ground-anchor-anchoring.sfs.zip);
- the save made again with this mod, which every run loads:
  [`ground-anchor-anchoring-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/ground-anchor/checking/anchoring/ground-anchor-anchoring-save-again.sfs.zip);
- saving it again (step 2 of `_setup`):
  [`save-again.txt`](../../../../ksp-auto-tests/construction/ground-anchor/checking/anchoring/save-again.txt),
  [`save-again.log.gz`](../../../../ksp-auto-tests/construction/ground-anchor/checking/anchoring/save-again.log.gz);
- on stock: [`anchoring-stock.txt`](../../../../ksp-auto-tests/construction/ground-anchor/checking/anchoring/anchoring-stock.txt),
  [`anchoring-stock.log.gz`](../../../../ksp-auto-tests/construction/ground-anchor/checking/anchoring/anchoring-stock.log.gz);
- this mod as installed: [`anchoring-fix.txt`](../../../../ksp-auto-tests/construction/ground-anchor/checking/anchoring/anchoring-fix.txt),
  [`anchoring-fix.log.gz`](../../../../ksp-auto-tests/construction/ground-anchor/checking/anchoring/anchoring-fix.log.gz).
