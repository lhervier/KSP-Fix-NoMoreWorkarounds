# Kopernicus: the terrain

Part of [No More Workarounds](../../../../../README.md#ground), [Terrain](../../README.md#non-regression-tests): one
non-regression test, on Kopernicus.

**Status: checked, no problem — the ground is as stable under Kopernicus as without it.** Kopernicus
rebuilds the terrain of every body it touches, so the frame this fix computes in has to still be the
frame the quads hang from. If it were not, the safeguard would leave that terrain as stock builds it,
with a warning per body in the log and nothing else.

That is played by [Kopernicus: a landed craft reloaded in flight](a-landed-craft-reloaded-in-flight.md): under
Kopernicus, on four stock bodies, `KSP.log` says each terrain placed in double precision, the safeguard never fires,
and the ground under the craft comes back at the same place, as without Kopernicus. On a body Kopernicus rebuilds to
another radius and another terrain, the Earth of Real Solar System, it is played by
[Checking the ground: loading the same save](../../checking/loading.md#the-moon-and-earth).

## Read in the source

`DisableFarAwayColliders` (`RuntimeUtility/SinkingBugFix.cs`) disables every collider of a body whose
centre is more than 10,000 km from the world origin, which never includes the terrain under the craft:
not expected to interact with this fix.
