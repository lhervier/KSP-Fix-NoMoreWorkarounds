# An anchor on a static

Part of [No More Workarounds](../../../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Ground Anchor](../../README.md#non-regression-tests): one non-regression test, on stock.

**Status: checked on Kerbin, on the runway of the KSC and on the runway of the Desert Airfield.** An anchor deployed
alone, and an anchor under a battery, on each runway, then the game saved and loaded three times: with this mod, both
stay within 0.16 mm of the runway, deployed and at every load. Without it, the runway comes back up to 110 mm apart
over the loads, and the anchor under a battery, which KSP leaves where it was saved, ends up to 81 mm from
it.

*Why.* KSP rivets an anchor to whatever it rests on, a static as well as the terrain: it freezes the anchor where it
stands. This mod loads an anchored vessel where it was saved ([the load](../../README.md#the-load)), which
only holds if what it stands on comes back where it was too. On a runway, that is a static, which this mod keeps in
place ([Statics](../../../../ground/statics/README.md)). The statics come in two kinds, placed by stock code of their
own: the KSC is a `PQSCity`, and the launch sites of Making History, the Desert Airfield among them, are `PQSCity2`.
The test checks one runway of each.

## The test

The rover of [anchoring a base](../../checking/anchoring.md), with two ground anchors in the inventory of its cabin,
launched onto the runway of the KSC, its brakes on, Bill Kerman out on EVA beside it, his inventory emptied: with his
parachute and his jetpack in it, there is no room for an anchor. Then:

1. Load the save, wait until every craft but the rover lies still.
2. Open the construction panel, click the slot of an anchor in the cabin's inventory, then an empty slot of Bill's:
   the anchor goes to Bill. Close the panel.
3. Walk Bill 3 m away from the rover, open his part action window, click the deploy icon of the anchor, press the
   jump key; wait until the anchor is riveted. Walk him back to the rover.
4. The same for the second anchor, Bill walking 3 m aside instead.
5. In EVA construction mode, with the Place tool, click one of the rover's batteries, then the top of the second
   anchor: the battery is attached to it.
6. Set the anchor alone as target, *Record* in both instruments; then the same for the anchor with the battery.
7. Save the game, load that save, wait, and the readings of step 6; three times.

Then the same on the runway of the Desert Airfield, from another save.

Two instruments take the readings, as in [anchoring a base](../../checking/anchoring.md), both with the anchor as
target. [KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel) reads *Settled*, the distance
from the centre of Kerbin to the anchor's origin once physics runs. [KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight)
reads *Ground under craft*, the collider the anchor rests on: here the runway. The height of the anchor above the
runway is *Settled*, less the radius of Kerbin, 600,000,000 mm, less *Ground under craft*; how far the runway moved,
*Ground under craft* under the anchor alone, from where it was when the anchor was deployed.

KSP 1.12.5 with the Making History expansion, Harmony, ModuleManager, KSP Community Fixes 1.41.1, both instruments,
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the test, and this mod as installed;
then the same without this mod.

The saves made by hand on stock,
[`ground-anchor-static-runway.sfs.zip`](../../../../../ksp-auto-tests/construction/ground-anchor/non-regression/stock/an-anchor-on-a-static/ground-anchor-static-runway.sfs.zip)
and
[`ground-anchor-static-desert-airfield.sfs.zip`](../../../../../ksp-auto-tests/construction/ground-anchor/non-regression/stock/an-anchor-on-a-static/ground-anchor-static-desert-airfield.sfs.zip),
are the starting point: each loaded once with this mod, the game saved again once every craft has come to rest, and
what this mod wrote into the save taken out,
[`ground-anchor-static-runway-save-again.sfs.zip`](../../../../../ksp-auto-tests/construction/ground-anchor/non-regression/stock/an-anchor-on-a-static/ground-anchor-static-runway-save-again.sfs.zip)
and
[`ground-anchor-static-desert-airfield-save-again.sfs.zip`](../../../../../ksp-auto-tests/construction/ground-anchor/non-regression/stock/an-anchor-on-a-static/ground-anchor-static-desert-airfield-save-again.sfs.zip)
are the saves both installs load.

## The result

The height of each anchor above the runway, and how far the runway under the anchor alone moved, in mm.

### The runway of the KSC

| | with this mod | | | without it | | |
|---|---|---|---|---|---|---|
| | alone | with a battery | the runway | alone | with a battery | the runway |
| deployed | +0.12 | +0.07 | +0.0 | −20.72 | −20.75 | +0.0 |
| load 1 | +0.06 | +0.07 | +0.1 | +20.59 | +20.62 | −69.5 |
| load 2 | +0.00 | +0.03 | +0.2 | +20.61 | −23.11 | −17.2 |
| load 3 | +0.16 | +0.15 | +0.0 | +20.68 | −80.57 | +40.1 |

### The runway of the Desert Airfield

| | with this mod | | | without it | | |
|---|---|---|---|---|---|---|
| | alone | with a battery | the runway | alone | with a battery | the runway |
| deployed | +0.02 | −0.02 | +0.0 | −20.79 | −20.79 | +0.0 |
| load 1 | +0.01 | +0.03 | +0.0 | +20.89 | +20.89 | +17.2 |
| load 2 | +0.05 | +0.01 | +0.0 | +20.57 | +71.94 | −34.1 |
| load 3 | +0.02 | +0.01 | +0.0 | +20.56 | −14.26 | +51.9 |

## What the results say

**Without this mod, the base stands on a runway that moves under it.** The runway, a static, comes back up to 110 mm
apart over the loads at the KSC, and 86 mm on the Desert Airfield: the culprit of
[the statics](../../../../ground/statics/README.md). KSP puts the anchor alone back on it at every load, 20.6 to
20.9 mm above it, the anchor's own culprit ([the anchor's model](../../README.md#the-anchors-model)). The anchor with
the battery, a vessel of two parts, it puts back at its first load only: then it leaves it where it was saved, and the
runway comes back elsewhere under it, the base ending 80.6 mm under the runway at the KSC, 71.9 mm above it on the
Desert Airfield.

**With this mod, the anchors stay where they were deployed, on both kinds of statics.** The runway comes back within
0.2 mm at the KSC and does not move on the Desert Airfield, and the anchors, alone or with the battery, stay within
0.16 mm of it, deployed and at every load.

## Played by a script

As in [anchoring a base](../../checking/anchoring.md#played-by-a-script), in
[`ksp-auto-tests/construction/ground-anchor/automation/`](../../../../../ksp-auto-tests/construction/ground-anchor/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `ground-anchor`, and the saves made by hand put into it | `_setup` | `python setup.py --step 1` |
| The saves saved again with this mod | `_setup` | `python setup.py --step 4`, then `--step 5` |
| The install: on stock, or with this mod | `an-anchor-on-a-static` | `python setup.py --install stock` (or `fix`) |
| The test, on the same install | `an-anchor-on-a-static` | `python run.py --install stock --log an-anchor-on-a-static-stock.log.gz > an-anchor-on-a-static-stock.txt` |

`validate.py --install stock` (or `fix`) checks what this page says, one PASS or FAIL per claim: on both, eight loads,
every craft but the rover at rest at each wait, four anchors taken from the cabin, deployed and riveted, a battery on
the second anchor of each runway, every reading taken; without this mod, both anchors deployed 18 to 23 mm under the
runway, and the base more than 50 mm off the runway of the KSC at a load; with this mod, `KSP.log` saying the collider
was lowered and twelve anchors frozen as they were unpacked, and both anchors within 2 mm of the runway, deployed and
at every load, on both runways. Steps 4 and 5 of `_setup` make the saves this page loads, as step 2 does for anchoring
a base.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/construction/ground-anchor/non-regression/stock/an-anchor-on-a-static/`](../../../../../ksp-auto-tests/construction/ground-anchor/non-regression/stock/an-anchor-on-a-static/):

- the saves made by hand, and made again with this mod: `ground-anchor-static-runway` and
  `ground-anchor-static-desert-airfield` (`.sfs.zip`, and `-save-again.sfs.zip`);
- saving them again (steps 4 and 5 of `_setup`): `static-runway-save-again` and `static-desert-airfield-save-again`
  (`.txt`, `.log.gz`);
- without this mod: [`an-anchor-on-a-static-stock.txt`](../../../../../ksp-auto-tests/construction/ground-anchor/non-regression/stock/an-anchor-on-a-static/an-anchor-on-a-static-stock.txt),
  [`an-anchor-on-a-static-stock.log.gz`](../../../../../ksp-auto-tests/construction/ground-anchor/non-regression/stock/an-anchor-on-a-static/an-anchor-on-a-static-stock.log.gz);
- with this mod as installed: [`an-anchor-on-a-static-fix.txt`](../../../../../ksp-auto-tests/construction/ground-anchor/non-regression/stock/an-anchor-on-a-static/an-anchor-on-a-static-fix.txt),
  [`an-anchor-on-a-static-fix.log.gz`](../../../../../ksp-auto-tests/construction/ground-anchor/non-regression/stock/an-anchor-on-a-static/an-anchor-on-a-static-fix.log.gz).
