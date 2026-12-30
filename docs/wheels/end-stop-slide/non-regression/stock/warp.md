# A rover on its end-stops after a time warp

Part of [No More Workarounds](../../../../../README.md#wheels), [End-Stop Slide](../../README.md#non-regression-tests):
one non-regression test, on stock.

**Status: checked on Kerbin.** A rover braked on a slope, resting on its end-stops, its time warped on rails for a
minute as a player does near a rover at rest: once back to normal time, with this mod, its tyres read its whole weight
and it holds, as before the warp ([After a time warp](../../README.md#after-a-time-warp)). On stock, it slides down the
slope after the warp as before it.

The rover and each of its wheels are read at every other physics step through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): its velocity over the ground and its axes, how
deep each suspension is (1 on its end-stop), the load each tyre reads, its mass and the gravity. The share of the weight
is the loads of the four tyres summed, over the rover's mass times the gravity. Two installs, each with KSP Community
Fixes 1.41.1: *on stock*, without this mod; *with this mod*, as installed.

## The test

The rover of [A rover on its end-stops](../../checking/rover.md#the-protocol), 2.37 t on four TR-2L wheels, braked on
a slope of about 20° west of the space centre.

1. Load the save.
2. Soften its springs onto its end-stops: on stock, Spring/Damper set by hand and Spring Strength 0.3, in the window of
   a front wheel and of a rear wheel; with this mod, by the script, with the tool `suspension_tuning_auto`, for a mass
   of 0.01 t on Kerbin, shared by the vessel's centre of mass, and a compression of 33 %.
3. Wait 3 s, and warp the time on rails for 60 s, as *Warp To* does.
4. Watch the rover for 30 s once back to normal time.

Both installs load
[`end-stop-slide-rover-slope-save-again.sfs.zip`](../../../../../ksp-auto-tests/wheels/end-stop-slide/checking/rover/end-stop-slide-rover-slope-save-again.sfs.zip),
the save made without this mod
([`end-stop-slide-rover-slope.sfs.zip`](../../../../../ksp-auto-tests/wheels/end-stop-slide/checking/rover/end-stop-slide-rover-slope.sfs.zip))
loaded once with this mod and saved again once the rover has come to rest, what this mod wrote into it taken out.

## The rover, after the warp

| | on stock | with this mod |
|---|---|---|
| all four wheels on their end-stops | 95 % of the time | 100 % of the time |
| share of the weight the tyres read (median) | 27 % | 96 % |
| top speed over the ground, from 2 s on | 1.16 m/s | 10 mm/s |
| how far it turned in 30 s | −7.8° | 0.00° |
| top speed over the last 10 s | 1.16 m/s | 0.47 mm/s |
| parts at the end | 19 of 19 | 19 of 19 |

With this mod, the rover leaves the rails as the warp ends with its wheels on their end-stops, and holds: it moves at
10 mm/s for a moment 2 s after, then lies still. On stock, it slides down, brakes on, at a steady 1.2 m/s.

## Played by a script

In [`ksp-auto-tests/wheels/end-stop-slide/automation/`](../../../../../ksp-auto-tests/wheels/end-stop-slide/automation/),
after `_setup/setup.py` (steps 1 and 3 make the save this test loads): `warp/setup.py --install stock` (or `fix`),
then `warp/run.py --install stock --log warp-stock.log.gz > warp-stock.txt`; `extract.py` writes the table above
from the raw log and the `KSP.log` of the session, and `validate.py --install stock` (or `fix`) checks it, one PASS or
FAIL per claim: on both installs, the save loaded once, the rover read for 30 s after the warp, every part kept,
nothing exploded; on stock, the rover over 0.3 m/s; with this mod, every wheel on its end-stop half the time at least,
the tyres reading 90 % of the weight at least, the rover under 0.02 m/s from 2 s on and under 1 mm/s over the last
10 s.

The raw logs and the `KSP.log` of the runs, in
[`ksp-auto-tests/wheels/end-stop-slide/non-regression/stock/warp/`](../../../../../ksp-auto-tests/wheels/end-stop-slide/non-regression/stock/warp/):
`warp-stock` and `warp-fix` (`.txt`, `.log.gz`).
