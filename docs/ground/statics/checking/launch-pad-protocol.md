# The protocol: a launch pad of Making History

Part of [No More Workarounds](../../../../README.md#ground), [Statics](../README.md#checked), for
[Checking the culprit: launching from a launch pad of Making History](launch-pad.md): how the deck of a launch pad of
the Making History expansion is read under a craft launched from it, by
[KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight). The columns it fills are in
[its window](https://github.com/lhervier/KSP-Diag-TerrainHeight/blob/main/docs/the-window.md). The protocol is the same
without this fix and with it.

The Desert Launch Site, one of the launch sites the Making History expansion adds on Kerbin, is a deck on
four legs. The game sets it on the ground when a craft is launched from it, and only once in a session of
the game: it lifts the deck if one of its feet is under the ground, then stretches its legs down to the
ground. So this protocol launches a craft from it in several sessions of the game, and reads the ground
under the craft each time: the ray, fired from above the craft, stops on the deck the craft stands on.

## The craft

[`Capsule.craft`](../../../../ksp-auto-tests/ground/statics/checking/launch-pad/Capsule.craft), a Mk1 command pod on an
FL-T100 tank, built in the Vehicle Assembly Building of KSP 1.12.5. Copy it into the `Ships/VAB` folder
of a sandbox game. The Making History expansion must be installed: the Desert Launch Site is one of its
launch sites.

## The protocol

**1. Start KSP and open the sandbox game.**

**2. In the Vehicle Assembly Building, load the craft, choose the Desert Launch Site as the launch
site, and launch.** Wait for the digits to stop moving, then press *Record*.

**3. Recover the craft and quit KSP.** Save `KSP.log`, which KSP writes anew at every start: the launch pad says
in it whether it lifted itself (*Moving City Desert_Launch_Site Up … so legs are above ground*).

**4. Repeat steps 1 to 3**, six times in all, one line each time: the launch pad sets itself on the ground at
its first launch in a session only.

One launch says nothing on its own: it is the series that is worth reading, not a line.

## Played by a script

See [Checking the culprit: launching from a launch pad of Making History, played by a script](launch-pad.md#played-by-a-script).
