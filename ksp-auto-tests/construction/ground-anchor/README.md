# The runs: Ground Anchor

Part of [No More Workarounds](../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Ground Anchor](../../../docs/construction/ground-anchor/README.md): the saves, the scripts and the `KSP.log` of every
session ([filtered](../../common/ground/README.md)), without this mod and with it. The scripts are in
[`automation/`](automation).

## The scripts

The pages are played by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `ground-anchor`, puts the saves made by hand into it (step 1) and saves
each again with this mod (steps 2 to 5, `run-/extract-/validate-save-again.py`); `automation/anchoring/`,
`automation/below-50-frames-per-second/` and `automation/an-anchor-on-a-static/` each hold `setup.py`, `run.py`,
`extract.py` and `validate.py`, and `groundanchor.py` what they share. Two installs: `stock` and `fix`
(`automation/mods-stock.txt`, `mods-fix.txt`); with this mod, the setup of a page sets `logLevel = Debug` in its
`GroundAnchor` node, and the setup of `below-50-frames-per-second` caps KSP at 30 frames per second in its
`settings.cfg`. The pages tell how to run them.

The scripts deploy an anchor as the jump key does (`deploy_ground_part` of KSP-Util-MCPServer), once the deploy icon of
its slot is clicked, and read it with
[KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel) and
[KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight). `KSP.log` is read for what this mod
writes.

## Anchoring a base

[Checking the anchor: anchoring a base](../../../docs/construction/ground-anchor/checking/anchoring.md). In
[`checking/anchoring/`](checking/anchoring):

- the save made by hand, on stock: [`ground-anchor-anchoring.sfs.zip`](checking/anchoring/ground-anchor-anchoring.sfs.zip),
  Bill Kerman on EVA beside a rover on the desert of Kerbin, a ground anchor in his inventory;
- the save made again with this mod, which both installs load:
  [`ground-anchor-anchoring-save-again.sfs.zip`](checking/anchoring/ground-anchor-anchoring-save-again.sfs.zip), and
  the run that made it, `save-again` (`.txt`, `.log.gz`);
- the runs, a raw log and a `KSP.log` per install: `anchoring-stock`, `anchoring-fix` (`.txt`, `.log.gz`).

## Below 50 frames per second

[Checking the anchor: below 50 frames per second](../../../docs/construction/ground-anchor/checking/below-50-frames-per-second.md).
In [`checking/below-50-frames-per-second/`](checking/below-50-frames-per-second):

- the save made by hand, on stock:
  [`ground-anchor-below-50-frames-per-second.sfs.zip`](checking/below-50-frames-per-second/ground-anchor-below-50-frames-per-second.sfs.zip),
  a base held in the air by its anchor on the Desert Airfield, an anchor alone beside it, the rover and Bill Kerman;
- the save made again with this mod, which both installs load:
  [`ground-anchor-below-50-frames-per-second-save-again.sfs.zip`](checking/below-50-frames-per-second/ground-anchor-below-50-frames-per-second-save-again.sfs.zip),
  and the run that made it, `save-again` (`.txt`, `.log.gz`);
- the runs, a raw log and a `KSP.log` per install: `below-50-frames-per-second-stock`,
  `below-50-frames-per-second-fix` (`.txt`, `.log.gz`).

## An anchor on a static

[An anchor on a static](../../../docs/construction/ground-anchor/non-regression/stock/an-anchor-on-a-static.md). In
[`non-regression/stock/an-anchor-on-a-static/`](non-regression/stock/an-anchor-on-a-static):

- the saves made by hand, on stock: [`ground-anchor-static-runway.sfs.zip`](non-regression/stock/an-anchor-on-a-static/ground-anchor-static-runway.sfs.zip)
  and [`ground-anchor-static-desert-airfield.sfs.zip`](non-regression/stock/an-anchor-on-a-static/ground-anchor-static-desert-airfield.sfs.zip),
  the rover on each runway, two ground anchors in its cabin, Bill Kerman on EVA beside it;
- the saves made again with this mod, which both installs load: `ground-anchor-static-runway-save-again` and
  `ground-anchor-static-desert-airfield-save-again` (`.sfs.zip`), and the runs that made them,
  `static-runway-save-again` and `static-desert-airfield-save-again` (`.txt`, `.log.gz`);
- the runs, a raw log and a `KSP.log` per install, both runways in each: `an-anchor-on-a-static-stock`,
  `an-anchor-on-a-static-fix` (`.txt`, `.log.gz`).

## The absolute value of the lowest point

[`lone-parts-mun-loading-fix.log.gz`](work-in-progress/stock/the-absolute-value-of-the-lowest-point/lone-parts-mun-loading-fix.log.gz),
the `KSP.log` of a session that loaded the save of parts lying alone on the Mun with this mod: none of the six parts
has the line the page looks for. Read in
[The absolute value of the lowest point](../../../docs/construction/ground-anchor/work-in-progress/stock/the-absolute-value-of-the-lowest-point.md).
