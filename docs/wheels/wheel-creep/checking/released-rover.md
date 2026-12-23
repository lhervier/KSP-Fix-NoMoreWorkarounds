# Checking the culprit: a rover rolling in a hollow

Part of [No More Workarounds](../../../../README.md#wheels), [Wheel Creep](../README.md#checked):
[a tyre has no static grip](../a-tyre-has-no-static-grip.md).

If a tyre has no static grip, a rover that comes to rest, brakes off, has nothing to hold it sideways as it stops: it
pivots on itself, though nobody steers. A rover released on the side of a hollow shows it: it rolls down, climbs the
other side, stops, and rolls back. With this mod, it should keep its heading.

The heading of the rover is read on the navball through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), and its wheels ten times a second: where they
are, whether their tyre touches the ground, the load on it. How far it turns between two moments is told from its
wheels.

As for [the trike](parked-trike.md#three-installs-for-once), three installs, each with KSP Community Fixes 1.41.1: *on
stock*, without this mod; *without this fix*, this mod with `enabled = false` in the `WheelCreep` node of its
`settings.cfg`; *with this mod*, as installed. On stock, the rover is thrown off the ground as it loads, a defect other
fixes of this mod take away: it never rolls in its hollow.

## The protocol

1. Load the save, and wait 5 s, brakes on.
2. Release the brakes, and touch nothing for 25 s.

All three installs load
[`wheel-creep-released-rover-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/wheel-creep/checking/released-rover/wheel-creep-released-rover-save-again.sfs.zip):
`WheelCreep Rover`, a rover of 14 t on six TR-2L wheels, 26 parts, parked on Eve on the side of a hollow, brakes on,
its wheels straight. It is the save made by hand
([`wheel-creep-released-rover.sfs.zip`](../../../../ksp-auto-tests/wheels/wheel-creep/checking/released-rover/wheel-creep-released-rover.sfs.zip))
loaded once with this mod, its suspensions set for the mass they carry (*Current*, in the *Suspensions* window of
[Fixed Tuning](../../fixed-tuning/README.md)), and saved again once the rover has come to rest. The save keeps that
setting, which only this mod reads; everything else this mod wrote into it is taken out.

## What it shows

| | on stock | without this fix | with this mod |
|---|---|---|---|
| all six tyres on the ground, brakes on | 16 % of the time | all the time | all the time |
| all six tyres on the ground, brakes off | 2 % of the time | all the time | all the time |
| navball, brakes released → 25 s later | | 071° → 080° | 071° → 072° |
| turned after 10 s, still rolling down | | 0.06° | 0.02° |
| turned after 15 s, about to stop | | 3.03° | 0.54° |
| turned after 20 s, rolling back | | 8.20° | 0.53° |
| turned after 25 s | | 8.65° | 0.49° |
| turned in the 2 s around its stop | | 1.97° | 0.00° |
| turned at the most | | 8.65° | 0.60° |

**On stock**, the rover is thrown off the ground as it loads, spins, and comes to rest away from its hollow, not
standing on its six wheels: nothing of what follows can be seen.

**Without this fix**, it keeps its heading while it rolls down, then turns as it slows, stops and starts again: 8° in
the ten seconds around its stop, for half a degree over the fifteen others. Once it rolls faster, it hardly turns any
more.

**With this mod**, it stops without pivoting. The half degree it turns by while it climbs comes from the curvature of
the ground, which its wheels follow.

## Played by a script

In [`ksp-auto-tests/wheels/wheel-creep/automation/`](../../../../ksp-auto-tests/wheels/wheel-creep/automation/), after
`_setup/setup.py` (steps 1 and 3 make the save this test loads): `released-rover/setup.py --install stock` (or `fix`,
or `fix-off`, which turns this fix off), then `released-rover/run.py --install stock --log released-rover-stock.log.gz
> released-rover-stock.txt`; `extract.py` writes one row per stage, then one every 5 s once the brakes are released,
from the raw log and the `KSP.log` of the session, and `validate.py --install stock` (or `fix`, `fix-off`) checks
them, one PASS or FAIL per claim: on stock, the six tyres on the ground less than half of the time; without this fix,
the six tyres on the ground and carrying 95 to 105 % of the weight, the rover turning by more than 5°, more than 1° of
them in the 2 s around its stop; with this mod, the same tyres and weight, the rover never turning by more than 1°,
and by less than 0.1° around its stop.

The raw logs and the `KSP.log` of the runs, in
[`ksp-auto-tests/wheels/wheel-creep/checking/released-rover/`](../../../../ksp-auto-tests/wheels/wheel-creep/checking/released-rover/):
`released-rover-stock`, `released-rover-fix-off` and `released-rover-fix` (`.txt`, `.log.gz`).
