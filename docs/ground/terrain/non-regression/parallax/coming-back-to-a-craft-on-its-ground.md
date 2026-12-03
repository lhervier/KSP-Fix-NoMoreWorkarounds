# Parallax: coming back to a craft on its ground

Part of [No More Workarounds](../../../../../README.md#ground), [Terrain](../../README.md#non-regression-tests): one
non-regression test, on Parallax.

**Status: checked on Kerbin — with Parallax installed, a craft left parked comes back as it does without
Parallax.** Over six round trips of a rover in the tundra of Kerbin, the parked capsule came back within
31 mm without this fix, and within 0.12 mm with it.

## Where to drive

The rover drives 2.6 km away in a straight line, and back. On the ground of Parallax, that line has to stay
clear of every object of its scatter with a collider: a rock or a tree on the way stops the rover. On
Kerbin, the oaks of Parallax grow from 52 m up in the grasslands, the highlands, the shores and the
mountains, its pines from 140 m, its palms on the shores and its cacti in the deserts and the badlands
(`Parallax_StockScatterTextures/Configs/Kerbin.cfg`); none of those grows in the tundra. The pines that
stand there are of the stock scatter, which has no collider: a rover driven into one goes through it. The
grass west of the KSC, where [the approach protocol](../../checking/approach.md#the-protocol)
parks its craft, lies at about 65 m, where the oaks of Parallax can grow.

## The test

KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1,
[Parallax Continued](https://github.com/Gameslinx/Parallax-Continued) 1.0.5 with its stock textures and what
it requires, Deferred, both instruments,
[KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel) and
[KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight), and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol; this fix with its
defaults (at `logLevel = Debug`), or not.

**The save**, [`approach-kerbin-tundra.sfs.zip`](../../../../../ksp-auto-tests/ground/terrain/non-regression/parallax/coming-back-to-a-craft-on-its-ground/approach-kerbin-tundra.sfs.zip),
made without this fix: the two craft of the approach protocol, in the tundra of Kerbin at 72° north, around
midday. The craft the readings are about, a Mk1 command pod on an FL-T100 tank, is landed at latitude
72.0008°, longitude 29.9958°, and is the target of the rover, landed 26 m to its south-east, facing
south-east, the way it drives off.

![The rover at its starting spot in the tundra of Kerbin, the parked capsule to its left, 26 m away](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/the-save.jpg)

*The save, seen from behind the rover, the way it drives off.*

**The protocol**: [the approach protocol](../../checking/approach.md#the-protocol), played by its
script, [`run-approach.py`](../../../../../ksp-auto-tests/common/automation/run-approach.py), the rover driving off south-east
(`--heading 135`): six round trips, five records per trip in both instruments, without this fix, then with
it.

## Six round trips

**Without this fix**, the ground under the parked capsule comes back at another height each time the
capsule is loaded again, and the capsule with it, as without Parallax: back beside it, *Moved* from −13.2
to +25.7 mm.

**With this fix**, the ground and the capsule come back to the same place: back beside it, *Moved* from
−0.075 to +0.058 mm.

Read off the screenshots below:

| | without this fix | with this fix |
|---|---|---|
| *Moved* back beside the capsule, trips 1 to 6 (KSP Diag - Landed Vessel) | −9.313, −13.234, +6.669, −12.164, +25.668, +5.405 mm | −0.058, +0.041, +0.041, +0.058, −0.075, −0.041 mm |
| *Settled*, spread over the 30 records (KSP Diag - Landed Vessel) | 31.139 mm | 0.115 mm |
| *Ground under craft*, spread over the 30 records (KSP Diag - Terrain Height) | 31.171 mm | 0.059 mm |

At the first record of all, as the scene opens, the capsule settles once on the ground of the session:
*Moved* +40.867 mm without this fix, +0.911 mm with it.

<p class="thumbs">
<a href="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip1-landed-vessel-without-this-mod.jpg"><img src="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip1-landed-vessel-without-this-mod.jpg" alt="Without this fix, trip 1, the parked capsule" width="96"></a>
<a href="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip1-terrain-height-without-this-mod.jpg"><img src="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip1-terrain-height-without-this-mod.jpg" alt="Without this fix, trip 1, the ground under it" width="96"></a>
<a href="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip2-landed-vessel-without-this-mod.jpg"><img src="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip2-landed-vessel-without-this-mod.jpg" alt="Without this fix, trip 2, the parked capsule" width="96"></a>
<a href="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip2-terrain-height-without-this-mod.jpg"><img src="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip2-terrain-height-without-this-mod.jpg" alt="Without this fix, trip 2, the ground under it" width="96"></a>
<a href="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip3-landed-vessel-without-this-mod.jpg"><img src="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip3-landed-vessel-without-this-mod.jpg" alt="Without this fix, trip 3, the parked capsule" width="96"></a>
<a href="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip3-terrain-height-without-this-mod.jpg"><img src="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip3-terrain-height-without-this-mod.jpg" alt="Without this fix, trip 3, the ground under it" width="96"></a>
<a href="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip4-landed-vessel-without-this-mod.jpg"><img src="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip4-landed-vessel-without-this-mod.jpg" alt="Without this fix, trip 4, the parked capsule" width="96"></a>
<a href="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip4-terrain-height-without-this-mod.jpg"><img src="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip4-terrain-height-without-this-mod.jpg" alt="Without this fix, trip 4, the ground under it" width="96"></a>
<a href="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip5-landed-vessel-without-this-mod.jpg"><img src="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip5-landed-vessel-without-this-mod.jpg" alt="Without this fix, trip 5, the parked capsule" width="96"></a>
<a href="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip5-terrain-height-without-this-mod.jpg"><img src="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip5-terrain-height-without-this-mod.jpg" alt="Without this fix, trip 5, the ground under it" width="96"></a>
<a href="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip6-landed-vessel-without-this-mod.jpg"><img src="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip6-landed-vessel-without-this-mod.jpg" alt="Without this fix, trip 6, the parked capsule" width="96"></a>
<a href="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip6-terrain-height-without-this-mod.jpg"><img src="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip6-terrain-height-without-this-mod.jpg" alt="Without this fix, trip 6, the ground under it" width="96"></a>
</p>

<details>
<summary>The tables without this fix, trip by trip</summary>

![Without this fix, trip 1, the parked capsule](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip1-landed-vessel-without-this-mod.jpg)
![Without this fix, trip 1, the ground under it](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip1-terrain-height-without-this-mod.jpg)
![Without this fix, trip 2, the parked capsule](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip2-landed-vessel-without-this-mod.jpg)
![Without this fix, trip 2, the ground under it](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip2-terrain-height-without-this-mod.jpg)
![Without this fix, trip 3, the parked capsule](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip3-landed-vessel-without-this-mod.jpg)
![Without this fix, trip 3, the ground under it](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip3-terrain-height-without-this-mod.jpg)
![Without this fix, trip 4, the parked capsule](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip4-landed-vessel-without-this-mod.jpg)
![Without this fix, trip 4, the ground under it](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip4-terrain-height-without-this-mod.jpg)
![Without this fix, trip 5, the parked capsule](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip5-landed-vessel-without-this-mod.jpg)
![Without this fix, trip 5, the ground under it](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip5-terrain-height-without-this-mod.jpg)
![Without this fix, trip 6, the parked capsule](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip6-landed-vessel-without-this-mod.jpg)
![Without this fix, trip 6, the ground under it](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip6-terrain-height-without-this-mod.jpg)

</details>

<p class="thumbs">
<a href="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip1-landed-vessel-fix.jpg"><img src="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip1-landed-vessel-fix.jpg" alt="With this fix, trip 1, the parked capsule" width="96"></a>
<a href="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip1-terrain-height-fix.jpg"><img src="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip1-terrain-height-fix.jpg" alt="With this fix, trip 1, the ground under it" width="96"></a>
<a href="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip2-landed-vessel-fix.jpg"><img src="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip2-landed-vessel-fix.jpg" alt="With this fix, trip 2, the parked capsule" width="96"></a>
<a href="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip2-terrain-height-fix.jpg"><img src="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip2-terrain-height-fix.jpg" alt="With this fix, trip 2, the ground under it" width="96"></a>
<a href="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip3-landed-vessel-fix.jpg"><img src="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip3-landed-vessel-fix.jpg" alt="With this fix, trip 3, the parked capsule" width="96"></a>
<a href="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip3-terrain-height-fix.jpg"><img src="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip3-terrain-height-fix.jpg" alt="With this fix, trip 3, the ground under it" width="96"></a>
<a href="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip4-landed-vessel-fix.jpg"><img src="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip4-landed-vessel-fix.jpg" alt="With this fix, trip 4, the parked capsule" width="96"></a>
<a href="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip4-terrain-height-fix.jpg"><img src="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip4-terrain-height-fix.jpg" alt="With this fix, trip 4, the ground under it" width="96"></a>
<a href="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip5-landed-vessel-fix.jpg"><img src="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip5-landed-vessel-fix.jpg" alt="With this fix, trip 5, the parked capsule" width="96"></a>
<a href="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip5-terrain-height-fix.jpg"><img src="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip5-terrain-height-fix.jpg" alt="With this fix, trip 5, the ground under it" width="96"></a>
<a href="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip6-landed-vessel-fix.jpg"><img src="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip6-landed-vessel-fix.jpg" alt="With this fix, trip 6, the parked capsule" width="96"></a>
<a href="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip6-terrain-height-fix.jpg"><img src="../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip6-terrain-height-fix.jpg" alt="With this fix, trip 6, the ground under it" width="96"></a>
</p>

<details>
<summary>The tables with this fix, trip by trip</summary>

![With this fix, trip 1, the parked capsule](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip1-landed-vessel-fix.jpg)
![With this fix, trip 1, the ground under it](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip1-terrain-height-fix.jpg)
![With this fix, trip 2, the parked capsule](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip2-landed-vessel-fix.jpg)
![With this fix, trip 2, the ground under it](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip2-terrain-height-fix.jpg)
![With this fix, trip 3, the parked capsule](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip3-landed-vessel-fix.jpg)
![With this fix, trip 3, the ground under it](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip3-terrain-height-fix.jpg)
![With this fix, trip 4, the parked capsule](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip4-landed-vessel-fix.jpg)
![With this fix, trip 4, the ground under it](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip4-terrain-height-fix.jpg)
![With this fix, trip 5, the parked capsule](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip5-landed-vessel-fix.jpg)
![With this fix, trip 5, the ground under it](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip5-terrain-height-fix.jpg)
![With this fix, trip 6, the parked capsule](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip6-landed-vessel-fix.jpg)
![With this fix, trip 6, the ground under it](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trip6-terrain-height-fix.jpg)

</details>

The logs, what the script printed and every line it recorded are in
[`diag`](../../../../../ksp-auto-tests/ground/terrain/README.md#with-parallax).
