# Driving on while the world moves, by a ROC

Part of [No More Workarounds](../../../../README.md#ground), [Rocs](../README.md#work-in-progress): one point of the
work in progress, on stock.

**Status: planned.**

*Why.* Every 500 m the craft you fly travels, KSP moves the floating origin back onto it, and with it the
terrain sphere, which carries the ground and the holders of the surface features alike. With the terrain
fix alone, the ground no longer jumps at that move, but the holders still do, as the scatter's do
([Checking the scatter: driving on while the world moves](../../scatter/checking/driving.md)).

*The test.* A rover alone, driven to stop by a surface feature just short of 500 m from where it
started, then crept on until the origin moves, filmed before and after the move: with this mod and
`enabled = false` in the `Rocs` node, then with this fix as installed. No other craft may stand landed nearby: while one is
loaded, KSP does not move the origin.

*What should happen.* With the fix of the surface features off, the feature jumps against the ground at the
move, by a few centimetres; with this fix as installed, nothing jumps.
