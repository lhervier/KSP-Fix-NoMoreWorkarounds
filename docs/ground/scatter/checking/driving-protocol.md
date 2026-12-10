# The protocol: the scatter, while the world moves

Part of [No More Workarounds](../../../../README.md#ground), [Scatter](../README.md#checked), for
[Checking the scatter: driving on while the world moves](driving.md): how the scatter around a rover that keeps driving
is read by [KSP Diag - Scatter](https://github.com/lhervier/KSP-Diag-Scatter), just before and just after the game moves
its whole world: the object of scatter nearest to the rover, read at its root point, where the origin of its model is
drawn ([its page](https://github.com/lhervier/KSP-Diag-Scatter/blob/main/docs/what-it-measures.md#the-root-point-of-an-object)). The protocol is the same on
stock and with this mod.

KSP keeps the craft you fly near the centre of Unity's world. Every 500 m it drives, the game moves the
whole world back under it: this is called the *floating origin*, and
[KSP Diag - Floating Origin](https://github.com/lhervier/KSP-Diag-FloatingOrigin) explains it and shows how
far the craft is from it. This protocol reads one object of scatter on either side of one such move, a
few metres apart, then the same few metres farther on, with no move in between, to tell what the move does from
what the few metres do.

## The save

[`scatter-driving-kerbin.sfs.zip`](../../../../ksp-auto-tests/ground/scatter/checking/driving/scatter-driving-kerbin.sfs.zip), the rover of
[Checking the ground: driving on while the world moves](../../terrain/checking/driving.md#the-saves): a sandbox game of KSP 1.12.5, a rover alone on the
flat grass south of the runway of the KSC, facing due south. The scatter there is grass. Copy it into the
folder of a sandbox game and load it from that game.

## The protocol

1. **Terrain scatter must be on**: *Settings → Graphics → Terrain Scatters*. No other landed craft may be loaded:
   while one is, the game does not move the origin.
2. **Load the save**, and wait for the scene to settle: the game moves the origin onto the rover as the
   scene opens.
3. **Drive due south until the rover is about 498 m from the origin**, and stop. *Origin distance* in the
   window of Diag FloatingOrigin tells how far it is; without it, 498 m from where the rover started.
4. **In the window of Diag Scatter, press *Pin* on the first line, the object nearest to the rover, then
   *Record*.**
5. **Creep on until the origin moves**, and stop: *Origin distance* drops back near zero. Press *Record* again:
   the same object, still pinned.
6. **Drive on as far again**, with no move, and press *Record* a third time.
7. **Load the save again**, and play steps 3 to 6 once more: each load draws other roundings. Six loads.

Compare the three lines of a load: between the first and the second, the move of the world; between the second
and the third, a few metres of driving alone. If *Root* and *Ground under root* change by the same amount, the
object moved with its ground; if *Above ground* changes, it moved against it.

## Played by a script

See [Checking the scatter: driving on while the world moves, played by a script](driving.md#played-by-a-script).
