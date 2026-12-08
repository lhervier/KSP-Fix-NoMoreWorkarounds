# The lights of the KSC

Part of [No More Workarounds](../../../../../README.md#ground), [Statics](../../README.md#non-regression-tests): one
non-regression test, on stock.

**Status: checked on Kerbin.** In flight, the KSC out of its sphere, the lights of the runway and the
windows of the buildings come on at night and go off by day, as without this fix.

*Why.* The lights of the KSC are switched on and off by a component of their own,
`DayNightGameObjectSwitch`, which finds its body among the parents of its first object, once, in its
`Setup`, then reads the time of day where it stands every ten seconds. Out of its sphere, the KSC has no
body among its parents, so this fix lends it back to stock for the time of that `Setup`
([Lending the static back to stock code that expects it under its sphere](../../the-fix.md#lending-the-static-back-to-stock-code-that-expects-it-under-its-sphere)).
Read in the code, the switches of the KSC are set up as the flight scene loads, before this fix takes the
KSC out; the patch covers a switch set up later. The test checks what a player sees: a night and a day
at the KSC while it is out of its sphere.

## The test

The test of [Time warp, on the ground](time-warp.md#on-the-ground), which ends with a night and a day: a rover on the
runway, at least three days of time warp at the highest rate, then *Warp To* the night at the KSC, nine tenths into its
day, and *Warp To* the next noon. A screenshot after each *Warp To*, twelve seconds later, once the switches have read
the time; it looks along the runway, the VAB 1 km to the south-east, the game's interface hidden.

KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1 and KSP Diag - Terrain Height, without this mod,
then with it.

## The result

At night, with this mod, the KSC out of its sphere since the rover arrived on the runway: the lights along the runway
are on, and so are the windows of the VAB and of the buildings beside it.

![The KSC at night, from the runway, with this fix](../../imgs/non-regression/stock/the-lights-of-the-ksc/time-warp-fix-night.jpg)

At noon, they are off:

![The KSC at noon, from the runway, with this fix](../../imgs/non-regression/stock/the-lights-of-the-ksc/time-warp-fix-noon.jpg)

Without this mod, the same screenshots show the same lights on at night and off at noon:

<details>
<summary>Without this mod, at night and at noon</summary>

![The KSC at night, from the runway, without this fix](../../imgs/non-regression/stock/the-lights-of-the-ksc/time-warp-stock-night.jpg)

![The KSC at noon, from the runway, without this fix](../../imgs/non-regression/stock/the-lights-of-the-ksc/time-warp-stock-noon.jpg)

</details>

## Played by a script

The scripts of [Time warp, on the ground](time-warp.md#played-by-a-script), in
[`ksp-auto-tests/ground/statics/automation/time-warp-on-the-ground/`](../../../../../ksp-auto-tests/ground/statics/automation/time-warp-on-the-ground/):
`run.py` takes the two screenshots into the `Screenshots` folder of KSP and names them in its raw log, and
`extract.py --images <that folder>` puts them next to this page, under their names, `time-warp-<install>-night.jpg`
and `time-warp-<install>-noon.jpg`. `validate.py` checks that both were taken; what they show is described here by
hand. The raw logs and the `KSP.log` of the runs are in
[`ksp-auto-tests/ground/statics/non-regression/stock/time-warp/`](../../../../../ksp-auto-tests/ground/statics/README.md#the-time-warp-protocol).
