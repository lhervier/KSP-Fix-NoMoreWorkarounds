# Kopernicus: the terrain

Part of [No More Workarounds](../../../../../README.md#ground), [Terrain](../../README.md#non-regression-tests): one
non-regression test, on Kopernicus.

**Status: checked, no problem — the ground is as stable under Kopernicus as without it.** Kopernicus
rebuilds the terrain of every body it touches, so the frame this fix computes in has to still be the
frame the quads hang from. If it were not, the safeguard would leave that terrain as stock builds it,
with a warning per body in the log and nothing else.

## Where the quads are placed

Whether the quads still hang in the frame this fix computes: the series of
[Scatter with colliders](../../../scatter/non-regression/kopernicus/scatter-with-colliders.md) answers that for a stock body, because KSP
Diag - Scatter also logs, at every load, the distance from the centre of Kerbin to the transform of
each terrain quad around the kerbal — the very number this fix places. On Kopernicus 1.12.1.247 with the
collider patch, over the six loads of each install, for the 173 quads present in all six of them
([the logs](../../../../../ksp-auto-tests/ground/scatter/non-regression/kopernicus/scatter-with-colliders), files
`collider-stock-load*.log` and `collider-tpf-load*.log`):

| install | spread of a quad's height over six loads, median | at worst |
|---|---|---|
| under Kopernicus, without this fix | 116.0 mm | 200.8 mm |
| under Kopernicus, with this fix | 0.079 mm | 0.265 mm |

The safeguard never fired, the log reported Kerbin's terrain placed in double precision, and what is
left is in the tenths of a millimetre — the same order as the campaigns without Kopernicus. On a stock
body, Kopernicus leaves the quads hanging in the frame this fix computes.

## The collision surface itself

The readings above are the position the quads are placed at — the cause — not the surface a craft rests
on, which only [KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight)
reads. That surface was read on Earth in [Real Solar System](../../README.md#non-regression-tests),
a stock body rebuilt by Kopernicus: Real Solar System's Earth is Kerbin, reconfigured by Kopernicus 248
to another radius and another terrain. The protocol is the one of
[Checking the ground: loading the same save](../../checking/loading.md#the-ground-over-six-loads):
one save, loaded six times, with and without this fix. Under the craft, the collision surface spreads
over 292.3 mm without this fix and 0.283 mm with it, and the craft, loaded again and again with this
fix, never moved.

## Read in the source

`DisableFarAwayColliders` (`RuntimeUtility/SinkingBugFix.cs`) disables every collider of a body whose
centre is more than 10,000 km from the world origin, which never includes the terrain under the craft:
not expected to interact with this fix.
