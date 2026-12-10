# The protocol: the scatter, along a flight

Part of [No More Workarounds](../../../../README.md#ground), [Scatter](../README.md#checked), for
[Checking the scatter: in flight](flight.md): how the scatter is read by
[KSP Diag - Scatter](https://github.com/lhervier/KSP-Diag-Scatter) along a flight low over the Mun: the object of
scatter nearest to the pod, read at its root point, where the origin of its model is drawn
([its page](https://github.com/lhervier/KSP-Diag-Scatter/blob/main/docs/what-it-measures.md#the-root-point-of-an-object)),
and followed for a few seconds. The protocol is the same on stock and with this mod.

[The protocol load after load](loading-protocol.md) reads scatter
built right after a load, around a craft that does not move. Over a flight, the world origin follows the
craft, moving the whole world back under it every few hundred metres it flies: following one object for a few
seconds of flight shows whether it stays on its ground through those moves.

## The save

[`scatter-flight.sfs.zip`](../../../../ksp-auto-tests/ground/scatter/checking/flight/scatter-flight.sfs.zip), a sandbox game of
KSP 1.12.5: a single Mk1 command pod in a circular equatorial orbit 5 km over the Mun, the same save as
[PQSBench's](https://github.com/lhervier/KSP-Util-PQSBench/blob/main/perfs/README.md). Some of the Mun's
relief rises above that orbit, so the pod crashes into it after a while. Copy it into the folder of a
sandbox game and load it from that game.

## The protocol

1. **Terrain scatter must be on**: *Settings → Graphics → Terrain Scatters*.
2. **Load the save**, and open the window of Diag Scatter (`Alt+F6`).
3. **30 s into the flight, press *Pin* on the first line**, the object nearest to the pod, **then *Record***;
   press *Record* again 1 s later, and 4 s later: three lines of the same object, while the pod flew on by some
   2 km.
4. **Play step 3 again every two minutes**, five times in all, before the pod crashes into the relief.

*Above ground* answers on its own: the same in the three lines, the object stayed on its ground as the world
moved; changing, it moved against it.

## What the lines are worth

The pod flies 5 km above the ground, so the object followed stands kilometres from the world origin: its heights
carry the precision of that distance, a quarter of a millimetre at 3 km, where the landed saves resolve them to a
few micrometres
([precision](https://github.com/lhervier/KSP-Diag-Scatter/blob/main/docs/what-it-measures.md#precision)).

## Played by a script

See [Checking the scatter: in flight, played by a script](flight.md#played-by-a-script).
