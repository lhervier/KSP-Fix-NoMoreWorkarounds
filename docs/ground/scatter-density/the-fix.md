# The fix: the scatter density

Part of [No More Workarounds](../../../README.md#ground), [Scatter Density](README.md#the-fix): what the patch does,
what it leaves alone, and how to turn it off.

Stock carries a total of scatter left below zero by a quad of beach to the quads built after it, which grow no trees
and no grass until it is paid ([The culprit: the scatter density](the-culprit.md)). So this fix sets that total back to
zero, as stock does with a positive one.

The fix is **on by default**. `enabled = false` in the `ScatterDensity` node of the settings turns it off
([Settings](../../common/settings.md)). It is one Harmony patch, in
[`Src/Ground/ScatterDensity/ScatterDensityFix.cs`](../../../Src/Ground/ScatterDensity/ScatterDensityFix.cs).

## Setting a negative total back to zero

**After `PQSLandControl.OnQuadBuilt`**, once stock has given the quad the scatter of its positive totals and set them
back to zero, every total left below zero is set back to zero too. Each quad then starts from clear totals, and grows
the scatter of its own vertices alone, whatever was built before it.

What it leaves as stock does it:

- **A negative density still keeps its kind of scatter off**: a quad of beach grows fewer trees and less grass, or
  none, as on stock; only its own quad pays for it.
- **The quads built first in a scene grow exactly what they grow on stock**: the totals are clear for them either way.
- **Where and how the scatter is drawn**: the number of objects of each kind, their seed, their place on the quad are
  stock's; drawing them from their quad is [the scatter fix](../scatter/README.md)'s, and the two do not depend on
  each other.

## Nothing written to your saves

The totals live only while the terrain is built: turning the fix off, or removing this mod, gives you the stock
scatter back at the next start of KSP.

## What it writes in KSP.log

At `Info`, once per body, the first time it sets a negative total back to zero:
`[NMW/ScatterDensity] Kerbin: a negative scatter density is no longer carried to the next quads (first dropped:
Tree00 -0.013)`. At `Debug`, one line per quad that left one, with every kind dropped.
