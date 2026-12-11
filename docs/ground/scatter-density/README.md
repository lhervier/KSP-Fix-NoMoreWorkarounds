# Scatter Density

Part of [No More Workarounds](../../../README.md#ground), [Ground](../README.md): how many trees, how much grass a
terrain quad grows, and why stock makes it depend on the quads built before it. Where that happens in the stock code,
how this fix takes it away, how that is checked, and what is still to check.

> **Come back from a beach, and the trees and the grass are gone.** Stock counts the scatter of each terrain quad as
> it builds it, and a beach counts against the trees and the grass. What the beach takes off is carried to the next
> quads built, wherever they are: until it is paid back, they grow no trees and no grass. Loading the game again brings
> them back.

## Why it matters

It shows, and it lasts. A rover driven along the shore, a plane flown low over an island, a craft set down by the sea:
the terrain built next, around the KSC or wherever the craft goes, has lost its trees and its grass, and keeps them
lost for as long as it stays built. Nothing else breaks: stock scatter has no collider, so no craft rests on it. But a
landscape that empties around you, and fills again at the next load, is a bug players notice.

## The culprit

Stock adds the density of each kind of scatter, vertex by vertex, to one running total per kind while it builds a
quad, then gives the quad the scatter of every total above zero and sets those back to zero. A beach lists the trees
and the grass at a negative density, and so do snow, deserts and the sea floor: the total they leave below zero is
never set back, and the next quads built pay it with their own trees and grass.

**→ Full chapter: [The culprit: the scatter density](the-culprit.md)**

## The fix

One Harmony patch sets a total left below zero back to zero once stock has used the totals of a quad, as stock does
with a total above zero: a beach still keeps trees and grass off its own quad, and off no other. It is on by default;
`enabled = false` in the `ScatterDensity` node turns it off ([Settings](../../common/settings.md)).

**→ Full chapter: [The fix: the scatter density](the-fix.md)**

## Checked

Measured on stock, and with this mod as installed, in an install with
[KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes): KSP 1.12.5 with Harmony, ModuleManager,
KSP Community Fixes 1.41.1, [KSP Diag - Scatter](https://github.com/lhervier/KSP-Diag-Scatter), which lists the
objects of scatter nearest to a craft, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which
plays the protocol, by a script.

- **Back from a beach**: a pod on Kerbin is put down on a small island 30 km away, then home again. On stock, none of
  the ten trees and tufts of grass nearest to it comes back, and no scatter grows around it at all; with this mod, all
  ten, each within 0.008 mm of where it stood against the ground.

  **→ Full chapter: [Checking the scatter density: back from a beach](checking/back-from-a-beach.md)**

The save, the scripts and the readings of every session are in
[the runs of the scatter density](../../../ksp-auto-tests/ground/scatter-density/README.md).

## Work in progress

What is still to check: why it is a question, what is already known, and the test planned to answer it.

### Other bodies

**Bodies of planet packs: planned.** On stock, Kerbin keeps its trees, grass, pines and cacti off its beaches, snow,
tundra, deserts, ice caps, sea floor and savannah this way, and Eve, Duna and Laythe their rocks off seas, ice caps and
beaches ([The culprit](the-culprit.md#a-density-below-zero)); only Kerbin's is measured. The bodies of planet packs are
still to read.

### Other mods

**BurstPQS and Kopernicus: planned.** [BurstPQS](https://github.com/Phantomical/BurstPQS) builds the totals in its own
jobs, then calls the stock `PQSLandControl.OnQuadBuilt` for each quad, where this fix runs: read in its code, not
played yet. [Kopernicus](https://github.com/Kopernicus/Kopernicus) can give a body scatter of its own, built otherwise:
not read yet.
