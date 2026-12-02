# Parallax: its scatter grows the same at every load

Part of [No More Workarounds](../../../../../README.md#ground), [Scatter](../../README.md#non-regression-tests): one
non-regression test, on Parallax.

**Status: checked on Eve — with the ground of stock KSP, an object of the scatter of Parallax here and
there grows at one load and not at the next; with this fix, the same objects grow at every load.**
Parallax decides where each object of its scatter grows from the mesh of the terrain quad, and stock builds
that mesh a little differently at every load
([A frame that moves: the floating origin](../../../how-ksp-builds-the-ground/README.md#a-frame-that-moves-the-floating-origin)): an
object that sits right on one of the thresholds Parallax applies grows at one load and not at the next.
This fix builds the same mesh at every load, and the object makes the same choice every time.

## The protocol

KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1,
[Parallax Continued](https://github.com/Gameslinx/Parallax-Continued) 1.0.4 rebuilt to orient its objects as
1.0.5 does, so that nothing turns from one load to the next, with its stock textures and what it requires, and
[KSP Diag - Colliders](https://github.com/lhervier/KSP-Diag-Colliders); this fix, or not.

Unzip [`rocks-eve-jeb.sfs.zip`](../../../../../ksp-auto-tests/ground/scatter/non-regression/parallax/its-scatter-grows-the-same-at-every-load/rocks-eve-jeb.sfs.zip)
into the folder of a sandbox game and load it: a kerbal on the ground of Eve, among rocks and plants. Look
at him from straight above, from some 40 m, and take a screenshot; load the same save again at once, with
no time played, and take the same screenshot; twelve times. Then the same without this fix, and with it.

## Twelve loads

![Without this fix, the grove at the left of the view, at the first load and at the twelve loads after it: a white plant under the red ones, at the bottom right, shows at loads 1, 7 and 9](../../imgs/non-regression/parallax/its-scatter-grows-the-same-at-every-load/plant-without-this-mod.jpg)

![With this fix, the same grove at the same thirteen loads: the white plant never shows](../../imgs/non-regression/parallax/its-scatter-grows-the-same-at-every-load/plant-with-this-mod.jpg)

*The grove at the left of the view, cropped, at the first load (0) and at the twelve loads after it. Top:
without this fix. Bottom: with it. The line of KSP Diag - Floating Origin at each load and the `KSP.log`
of each session:
[`the-same-objects/`](../../../../../ksp-auto-tests/ground/scatter/non-regression/parallax/its-scatter-grows-the-same-at-every-load/the-same-objects/).*

Without this fix, the white plant under the red ones shows at 3 loads out of 12; with it, at none. The
same series played three times more with other builds of Parallax gave 9 loads out of 36 without this
fix, and none out of 32 with it.

What still changes on Eve from one load to the next with this fix, the small pebbles drawn in the
texture of the ground, comes from Parallax itself and not from the ground
([The texture of the ground slides](../../../terrain/non-regression/parallax/what-it-does-with-the-ground.md#the-texture-of-the-ground-slides)).
