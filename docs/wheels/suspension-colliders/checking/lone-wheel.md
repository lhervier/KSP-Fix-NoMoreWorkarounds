# Checking the culprit: a lone wheel on the runway

Part of [No More Workarounds](../../../../README.md#wheels), [Suspension Colliders](../README.md#checked):
[a suspension carries colliders with it](../a-suspension-carries-colliders-with-it.md).

If a suspension carries a collider into the ground at every extension, a wheel lying alone on its side, on its tyre and
its bracket at once, is pushed up a little each time its suspension extends: as long as the suspension moves, the wheel
hops. Two TR-2L wheels lie alone on the runway, one on the springs the game gives it, one on springs a player set by
hand, stiff and little damped. With this mod, both should lie still.

The wheels are read at every other physics step through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): their height and vertical speed, their lean,
whether their tyre touches the ground, how deep their suspension is. Two installs, each with KSP Community Fixes 1.41.1:
*on stock*, without this mod; *with this mod*, as installed.

## The protocol

1. Load the save.
2. Touch nothing for 50 s: the wheels are read over the last 20 s.

Three loads in each install, in one session of KSP. On stock, a wheel lying alone is thrown up at the load, by the mass
the game adds to it ([Lone Part Mass](../../../stock-workarounds/lone-parts/README.md)): the first 30 s let it come back
down.

Both installs load
[`suspension-colliders-lone-wheel-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/suspension-colliders/checking/lone-wheel/suspension-colliders-lone-wheel-save-again.sfs.zip):
Bill Kerman on EVA on the runway of the space centre, next to a rover, and six parts lying around, each a craft of a
single part, two of them TR-2L wheels. It is the save made without this mod
([`suspension-colliders-lone-wheel.sfs.zip`](../../../../ksp-auto-tests/wheels/suspension-colliders/checking/lone-wheel/suspension-colliders-lone-wheel.sfs.zip))
loaded once with this mod and saved again once everything has come to rest, what this mod wrote into it taken out.

The second wheel is on Spring/Damper by hand, *Spring Strength* 2, *Damper Strength* 0.35. The game shows these sliders
in the editor and on a craft that can be controlled, not in the window of a wheel lying alone: a player sets them before
the wheel is taken off its rover. Here, the setting was written straight into the save.

## What it shows

Over the 20 s read, the range of the three loads:

| | on stock, the game's springs | on stock, springs set by hand | with this mod, the first wheel | with this mod, the second wheel |
|---|---|---|---|---|
| spring, damper | 21 to 24 kN/m, 5 | 40 kN/m, 3 | 50 kN/m, 2.5 | 50 kN/m, 2.5 |
| top vertical speed | 40 to 51 mm/s | 215 to 223 mm/s | 1.8 to 3.9 mm/s | 4.3 to 8.7 mm/s |
| goes up and down by | 2.4 to 3.1 mm | 23 to 26 mm | 0.1 to 0.2 mm | 0.2 to 0.7 mm |
| times a second | 4 to 6 | 4 | | |
| tyre on the ground | 100 % of the time | 100 % of the time | never | never |
| compression of the suspension | 0.42 to 0.50 | 0.12 to 0.32 | none | none |

**On stock, on springs set by hand**, the wheel hops by 2 to 3 cm, four times a second, and is still at it 50 s after
the load: its suspension cycles, and nothing calms it.

**On stock, on the springs the game gives**, the wheel does not hop: its suspension settles half compressed, and it
trembles by 3 mm. The game's damper is enough to hide the culprit.

**With this mod**, both wheels lie still on their brackets, their tyres off the ground. The two wheels are on the same
springs: this mod hides the sliders, and [Fixed Tuning](../../fixed-tuning/README.md) sets the suspension of every
wheel. These springs are stiffer than those set by hand and damped no more, so they do not explain the calm: with the
bracket held still, nothing pushes the wheel up.

## Played by a script

In [`ksp-auto-tests/wheels/suspension-colliders/automation/`](../../../../ksp-auto-tests/wheels/suspension-colliders/automation/),
after `_setup/setup.py` (steps 1 and 2 make the save this test loads): `lone-wheel/setup.py --install stock` (or
`fix`), then `lone-wheel/run.py --install stock --log lone-wheel-stock.log.gz > lone-wheel-stock.txt`; `extract.py`
writes one row per load and per wheel from the raw log and the `KSP.log` of the session, and
`validate.py --install stock` (or `fix`) checks them, one PASS or FAIL per claim: on both installs, three loads read for
20 s, nothing exploded; on stock, the wheel on the springs set by hand going up and down by more than 10 mm, over
100 mm/s, the other by less than 10 mm, under 100 mm/s; with this mod, the brackets held still, both wheels going up and
down by less than 2.5 mm, under 20 mm/s.

The raw logs and the `KSP.log` of the runs, in
[`ksp-auto-tests/wheels/suspension-colliders/checking/lone-wheel/`](../../../../ksp-auto-tests/wheels/suspension-colliders/checking/lone-wheel/):
`lone-wheel-stock` and `lone-wheel-fix` (`.txt`, `.log.gz`).
