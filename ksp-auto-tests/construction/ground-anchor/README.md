# The runs: Ground Anchor

Part of [No More Workarounds](../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Ground Anchor](../../../docs/construction/ground-anchor/README.md): the saves, the scripts and the `KSP.log` of
every session ([filtered](../../common/ground/README.md)), without this fix and with it. The scripts are in
[`automation/`](automation).

## The ground anchor protocol

KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1,
[KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel),
[KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight), and this fix at
`logLevel = Debug`, or not: [`ground-anchor-kerbin.sfs.zip`](checking/anchoring/ground-anchor-kerbin.sfs.zip), Bill Kerman places a
ground anchor on the desert of Kerbin beside the rover of [`Diag3-Rover.craft`](checking/anchoring/Diag3-Rover.craft),
alone, then with one of the rover's batteries attached on top of it; quicksave and quickload twice,
played by hand. Three sessions: without this fix, with this fix and `load = false` in the `GroundAnchor` node, and with
this fix as installed. Read in
[Checking the culprit: anchoring a base](../../../docs/construction/ground-anchor/checking/anchoring.md).

- [`ground-anchor-kerbin-without-this-mod.log.gz`](checking/anchoring/ground-anchor-kerbin-without-this-mod.log.gz), which
  holds a first placement, given up, before the two measured;
- [`ground-anchor-kerbin-model-fix.log.gz`](checking/anchoring/ground-anchor-kerbin-model-fix.log.gz), which holds a first
  series of both cases before the measured one, the anchor with a battery read without it set as target;
- [`ground-anchor-kerbin-fix.log.gz`](checking/anchoring/ground-anchor-kerbin-fix.log.gz).

Below 50 frames per second: the same install, *Frame Limit* at 30 and KSP-Util-MCPServer, the base of
[`anchor-base-desert-airfield.sfs.zip`](checking/anchoring/anchor-base-desert-airfield.sfs.zip) loaded, then ten quicksaves and quickloads
played by [`automation/run-anchor-on-a-static.py`](automation/run-anchor-on-a-static.py) with `--from-save`
and `--only base`. Three sessions: without this fix, with this fix and `rivet = false` in the `GroundAnchor` node, and
with this fix as installed. Read in
[Checking the culprit: anchoring a base, below 50 frames per second](../../../docs/construction/ground-anchor/checking/anchoring.md#below-50-frames-per-second).

- without this fix: [`anchor-rivet-30fps-without-this-mod.log.gz`](checking/anchoring/anchor-rivet-30fps-without-this-mod.log.gz), with what the script
  printed in [`anchor-rivet-30fps-without-this-mod-script.txt`](checking/anchoring/anchor-rivet-30fps-without-this-mod-script.txt) and the readings
  of KSP Diag - Landed Vessel in [`anchor-rivet-30fps-without-this-mod-readings.json`](checking/anchoring/anchor-rivet-30fps-without-this-mod-readings.json);
- with `rivet = false` in the `GroundAnchor` node: [`anchor-rivet-30fps-rivet-fix-off.log.gz`](checking/anchoring/anchor-rivet-30fps-rivet-fix-off.log.gz), with what the script
  printed in [`anchor-rivet-30fps-rivet-fix-off-script.txt`](checking/anchoring/anchor-rivet-30fps-rivet-fix-off-script.txt) and the readings
  of KSP Diag - Landed Vessel in [`anchor-rivet-30fps-rivet-fix-off-readings.json`](checking/anchoring/anchor-rivet-30fps-rivet-fix-off-readings.json);
- with this fix as installed: [`anchor-rivet-30fps-rivet-fix-on.log.gz`](checking/anchoring/anchor-rivet-30fps-rivet-fix-on.log.gz), with what the script
  printed in [`anchor-rivet-30fps-rivet-fix-on-script.txt`](checking/anchoring/anchor-rivet-30fps-rivet-fix-on-script.txt) and the readings
  of KSP Diag - Landed Vessel in [`anchor-rivet-30fps-rivet-fix-on-readings.json`](checking/anchoring/anchor-rivet-30fps-rivet-fix-on-readings.json).

## The anchor on a static protocol

KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1, both instruments, this fix at
`logLevel = Debug`, and KSP-Util-MCPServer: in a new sandbox game, [`Diag3-Rover-Two-Anchors.craft`](non-regression/stock/an-anchor-on-a-static/Diag3-Rover-Two-Anchors.craft)
launched from the SPH onto the runway of the KSC, then in another game onto the runway of the Desert
Airfield, Bill Kerman aboard with his inventory emptied; Bill places an anchor alone and an anchor with a
battery on it, by hand; then [`automation/run-anchor-on-a-static.py`](automation/run-anchor-on-a-static.py)
reads both anchors as placed, and after each of five quicksaves and quickloads. Played again without this
fix. Read in [An anchor on a static](../../../docs/construction/ground-anchor/non-regression/stock/an-anchor-on-a-static.md).

- [`anchor-on-a-static-with-this-mod.log.gz`](non-regression/stock/an-anchor-on-a-static/anchor-on-a-static-with-this-mod.log.gz), one session for
  both runways, the Desert Airfield first, followed by three more quicksaves and quickloads there that are
  not part of the test; [`anchor-on-a-static-runway-without-this-mod.log.gz`](non-regression/stock/an-anchor-on-a-static/anchor-on-a-static-runway-without-this-mod.log.gz)
  and [`anchor-on-a-static-desert-airfield-without-this-mod.log.gz`](non-regression/stock/an-anchor-on-a-static/anchor-on-a-static-desert-airfield-without-this-mod.log.gz);
- what the script printed, and the readings of both instruments, for each runway with and without this fix:
  - the runway of the KSC, with this fix: [`anchor-on-a-static-runway-with-this-mod-script.txt`](non-regression/stock/an-anchor-on-a-static/anchor-on-a-static-runway-with-this-mod-script.txt) and
    [`anchor-on-a-static-runway-with-this-mod-readings.json`](non-regression/stock/an-anchor-on-a-static/anchor-on-a-static-runway-with-this-mod-readings.json);
  - the runway of the KSC, without it: [`anchor-on-a-static-runway-without-this-mod-script.txt`](non-regression/stock/an-anchor-on-a-static/anchor-on-a-static-runway-without-this-mod-script.txt) and
    [`anchor-on-a-static-runway-without-this-mod-readings.json`](non-regression/stock/an-anchor-on-a-static/anchor-on-a-static-runway-without-this-mod-readings.json);
  - the Desert Airfield, with this fix: [`anchor-on-a-static-desert-airfield-with-this-mod-script.txt`](non-regression/stock/an-anchor-on-a-static/anchor-on-a-static-desert-airfield-with-this-mod-script.txt) and
    [`anchor-on-a-static-desert-airfield-with-this-mod-readings.json`](non-regression/stock/an-anchor-on-a-static/anchor-on-a-static-desert-airfield-with-this-mod-readings.json);
  - the Desert Airfield, without it: [`anchor-on-a-static-desert-airfield-without-this-mod-script.txt`](non-regression/stock/an-anchor-on-a-static/anchor-on-a-static-desert-airfield-without-this-mod-script.txt) and
    [`anchor-on-a-static-desert-airfield-without-this-mod-readings.json`](non-regression/stock/an-anchor-on-a-static/anchor-on-a-static-desert-airfield-without-this-mod-readings.json).

## The absolute value of the lowest point

[`lone-parts-mun-loading-fix.log.gz`](work-in-progress/stock/the-absolute-value-of-the-lowest-point/lone-parts-mun-loading-fix.log.gz),
the `KSP.log` of a session that loaded the save of parts lying alone on the Mun with this mod: none of the six parts
has the line the page looks for. Read in
[The absolute value of the lowest point](../../../docs/construction/ground-anchor/work-in-progress/stock/the-absolute-value-of-the-lowest-point.md).
