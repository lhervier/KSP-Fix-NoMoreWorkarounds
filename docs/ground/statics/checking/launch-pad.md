# Checking the culprit: launching from a launch pad of Making History

Part of [No More Workarounds](../../../../README.md#ground), [Statics](../README.md#checked): the measurements that
check [the statics](../the-culprit.md) on a launch pad of the Making History expansion, the Desert Launch Site, on stock
and with this fix.

[KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight) takes the readings: it
measures the ground under a craft, here the deck of the launch pad the craft stands on. It has its own
page, with its method.

This fix is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes),
the base most players run, so the campaign on this page is run in an install that has it: KSP 1.12.5
with the Making History expansion, Harmony, ModuleManager, KSP Community Fixes 1.41.1, the instrument,
and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol — and this fix,
or not. *On stock*, below, means that install without this fix.

The Desert Launch Site is a deck on four legs, placed by `PQSCity2` like a static of the KSC. The game
sets it on the ground once in a session of the game, when a craft is first launched from it: it lifts
itself if one of its feet is under the ground, then stretches its legs down to the ground
([Measuring a launch pad against the ground](../the-fix.md#measuring-a-launch-pad-against-the-ground)).
So a capsule is launched from it in six sessions, one launch each, and the deck under it is read each
time. It is [the launch pad protocol](launch-pad-protocol.md), played by its
script, [`run-launch-pad.py`](../../../../ksp-auto-tests/ground/statics/automation/run-launch-pad.py), once without this fix and once with
it. The sessions without this fix are logged in
[`launch-pad-stock-1.log.gz`](../../../../ksp-auto-tests/ground/statics/checking/launch-pad/launch-pad-stock-1.log.gz) to
[`launch-pad-stock-6.log.gz`](../../../../ksp-auto-tests/ground/statics/checking/launch-pad/launch-pad-stock-6.log.gz), with what the
script printed in [`launch-pad-stock-script.txt`](../../../../ksp-auto-tests/ground/statics/checking/launch-pad/launch-pad-stock-script.txt)
and every line it recorded in [`launch-pad-stock-lines.json`](../../../../ksp-auto-tests/ground/statics/checking/launch-pad/launch-pad-stock-lines.json).
The sessions with this fix are logged in
[`launch-pad-fix-1.log.gz`](../../../../ksp-auto-tests/ground/statics/checking/launch-pad/launch-pad-fix-1.log.gz) to
[`launch-pad-fix-6.log.gz`](../../../../ksp-auto-tests/ground/statics/checking/launch-pad/launch-pad-fix-6.log.gz); what the script printed is in
[`launch-pad-fix-script.txt`](../../../../ksp-auto-tests/ground/statics/checking/launch-pad/launch-pad-fix-script.txt), and every line it recorded in
[`launch-pad-fix-lines.json`](../../../../ksp-auto-tests/ground/statics/checking/launch-pad/launch-pad-fix-lines.json).

**→ Full chapter: [The protocol: a launch pad of Making History](launch-pad-protocol.md)**

## The deck, over six launches

**On stock**, the first launch:

![Without this fix, the capsule on the deck of the Desert Launch Site, read by Diag TerrainHeight](../imgs/checking/launch-pad/table-1-stock.png)

The height KSP computes reads 820,000.000 mm at all twelve launches, the ground the game flattens around
the launch site. *Difference*, the deck the capsule stands on above that ground:

| launch | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| *Difference*, without this fix | +4,329.019 mm | +4,329.019 mm | +4,260.216 mm | +4,329.019 mm | +3,736.212 mm | +4,329.019 mm |
| *Difference*, with this fix | +3,720.300 mm | +3,720.300 mm | +3,720.300 mm | +3,720.300 mm | +3,720.300 mm | +3,720.299 mm |

Without this fix, `KSP.log` holds a line written by the launch pad in every session but the fifth, saying
it moved itself up *so legs are above ground*: by 0.02490234 m in sessions 1, 2, 4 and 6, by
0.002441406 m in session 3. With this fix, it holds no such line in any session, and
one line of this fix in each: the launch pad taken out of its terrain sphere while its legs are measured.

**With this fix**, in that same install, with this fix as the only difference, the first launch:

![With this fix, the capsule on the deck of the Desert Launch Site, read by Diag TerrainHeight](../imgs/checking/launch-pad/table-1-fix.jpg)

The deck spreads over 592.8 mm without this fix, and 0.001 mm with it.

## The feet, over six launches

The foot of the launch pad nearest the camera, from the south-west of the capsule, at each launch.

**On stock:**

| | |
|---|---|
| ![Launch 1](../imgs/checking/launch-pad/foot-1-stock.png) | ![Launch 2](../imgs/checking/launch-pad/foot-2-stock.png) |
| launch 1 | launch 2 |
| ![Launch 3](../imgs/checking/launch-pad/foot-3-stock.png) | ![Launch 4](../imgs/checking/launch-pad/foot-4-stock.png) |
| launch 3 | launch 4 |
| ![Launch 5](../imgs/checking/launch-pad/foot-5-stock.png) | ![Launch 6](../imgs/checking/launch-pad/foot-6-stock.png) |
| launch 5 | launch 6 |

On the screenshots, the frame stands above the sand in the five sessions where the launch pad lifted
itself, on the sand in session 5.

**With this fix:**

| | |
|---|---|
| ![Launch 1](../imgs/checking/launch-pad/foot-1-fix.jpg) | ![Launch 2](../imgs/checking/launch-pad/foot-2-fix.jpg) |
| launch 1 | launch 2 |
| ![Launch 3](../imgs/checking/launch-pad/foot-3-fix.jpg) | ![Launch 4](../imgs/checking/launch-pad/foot-4-fix.jpg) |
| launch 3 | launch 4 |
| ![Launch 5](../imgs/checking/launch-pad/foot-5-fix.jpg) | ![Launch 6](../imgs/checking/launch-pad/foot-6-fix.jpg) |
| launch 5 | launch 6 |

## What the measurements say

**On stock, the launch pad measures the ground from a rounded position.** It sets itself on the ground
while the craft is being launched, hanging from its terrain sphere, so from a position rounded to a
float step ([The culprit: the statics](../the-culprit.md)), different from one session to the next.
When the rounding takes one of its feet under the ground, it lifts itself; when it does not, it stays
where it is. On these six sessions, it lifted itself five times, by different amounts, and its deck
spreads over 592.8 mm.

**With this fix, the launch pad is in the same place at every launch.** It measures the ground from a
position in double ([Measuring a launch pad against the ground](../the-fix.md#measuring-a-launch-pad-against-the-ground)):
none of its feet comes out under the ground, it never lifts itself, and its deck reads the same height at
all six launches, within a thousandth of a millimetre.

**Its feet stand on the ground at every launch, with this fix and without it.** The launch pad stretches
its legs down to the ground in either case; what changes on stock is the height of everything above the
feet, the deck the craft stands on included.

**With this fix, the launch pad stands lower than stock usually sets it.** Its deck reads 3,720.300 mm
above the ground, where stock set it 540 to 609 mm higher in the five sessions it lifted itself, and
3,736.212 mm in the one it did not, within a float step of this fix. It is not a new place: it is the
one stock gives the launch pad whenever the rounding leaves its feet above the ground.
