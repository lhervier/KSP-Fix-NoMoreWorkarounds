# A rover driving in a straight line

Part of [No More Workarounds](../../../../../README.md#wheels), [End-Stop Slide](../../README.md#non-regression-tests):
one non-regression test, on stock.

**Status: checked on Kerbin.** A rover set off from standstill on flat ground, throttle held, its steering let go,
keeps its line within a quarter of a degree in 30 s, on stock and with this mod: this mod does not make a rover turn on
its own.

A car whose wheel is let go does not keep a perfect line either: the road, the tyres and the start each turn it a
little, and the game's rovers do the same. This mod must not change how far a rover turns that way. The rover is read
at every other physics step through [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): its axes,
whose heading summed step by step gives how far it turned, its speed, and which wheels touch the ground. Two installs,
each with KSP Community Fixes 1.41.1: *on stock*, without this mod; *with this mod*, as installed.

## The test

The rover of [A rover on its end-stops](../../checking/rover.md#the-protocol), 2.37 t on four TR-2L wheels, at rest on
flat ground near the space centre, brakes on, on the springs the game gives it, or this mod
([Suspensions never set](../../../fixed-tuning/README.md#suspensions-never-set)).

1. Load the save, and wait until the rover lies still.
2. Release the brakes, and hold the wheel throttle at 30 % without touching the steering.
3. Watch the rover for 30 s from there: it reaches 26 m/s.

Both installs load
[`end-stop-slide-rover-save-again.sfs.zip`](../../../../../ksp-auto-tests/wheels/end-stop-slide/checking/rover/end-stop-slide-rover-save-again.sfs.zip),
the save made without this mod
([`end-stop-slide-rover.sfs.zip`](../../../../../ksp-auto-tests/wheels/end-stop-slide/checking/rover/end-stop-slide-rover.sfs.zip))
loaded once with this mod and saved again once the rover has come to rest, what this mod wrote into it taken out.

## The rover, set off

| | on stock | with this mod |
|---|---|---|
| how far it turned in 30 s | −0.26° | 0.09° |
| fastest turn | 0.035°/s | 0.013°/s |
| time with a wheel off the ground | 0 | 0 |
| speed at the end | 26.0 m/s | 26.0 m/s |

## Played by a script

In [`ksp-auto-tests/wheels/end-stop-slide/automation/`](../../../../../ksp-auto-tests/wheels/end-stop-slide/automation/),
after `_setup/setup.py` (steps 1 and 2 make the save this test loads): `straight-line/setup.py --install stock` (or
`fix`), then `straight-line/run.py --install stock --log straight-line-stock.log.gz > straight-line-stock.txt`;
`extract.py` writes the table above from the raw log and the `KSP.log` of the session, and `validate.py --install
stock` (or `fix`) checks it, one PASS or FAIL per claim, the same on both installs: the save loaded once, the rover
read for 30 s, over 20 m/s at the end, turned by under 1°, every wheel on the ground, nothing exploded.

The raw logs and the `KSP.log` of the runs, in
[`ksp-auto-tests/wheels/end-stop-slide/non-regression/stock/straight-line/`](../../../../../ksp-auto-tests/wheels/end-stop-slide/non-regression/stock/straight-line/):
`straight-line-stock` and `straight-line-fix` (`.txt`, `.log.gz`).
