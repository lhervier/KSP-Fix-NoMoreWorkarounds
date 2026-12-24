# Checking the culprit: a braked rover on ice

Part of [No More Workarounds](../../../../README.md#wheels), [Terrain Grip](../README.md#checked).

On stock, the ice of Vall holds a braked rover, and on a steeper slope than the regolith of [the Mun](rover-on-the-mun.md)
does: the ground plays no part, only gravity. With this mod, ice is slippery.

The rover is read ten times a second through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): where its six wheels are, whether each touches the
ground, and the load on it. Where the rover stands is the middle of its six wheels. The page is played in the two
installs of [A rocket on its legs, on grass](legs-on-grass.md): *on stock*, without this mod; *with this mod*, as
installed; both with KSP Community Fixes 1.41.1.

## The protocol

1. Load the save. Valentina is the active vessel, the rover stands 57 m from her.
2. Touch nothing, and watch the rover for a minute.

This is done twice.

Both installs load
[`terrain-grip-rover-on-ice-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/terrain-grip/checking/rover-on-ice/terrain-grip-rover-on-ice-save-again.sfs.zip):
the rover of the page on the Mun, 14 t on six TR-2L wheels, brakes on, friction left to the game, on the slope of Vall
where [the rocket](legs-on-ice.md) stands, 9.4° under the rover.
It is the save made without this mod
([`terrain-grip-rover-on-ice.sfs.zip`](../../../../ksp-auto-tests/wheels/terrain-grip/checking/rover-on-ice/terrain-grip-rover-on-ice.sfs.zip))
loaded once with this mod, its suspensions set for the mass they carry now (*Current*, in the *Suspensions* window of
[Fixed Tuning](../../fixed-tuning/README.md)), and saved again once Valentina lies still, the rover sliding: with this mod, it does not stop. What this mod wrote into it is
taken out, but that setting, which only this mod reads: on stock, the springs are those set by hand in the save
(*Spring/Damper: Manual*, spring 3).

## What it shows

| | on stock | with this mod |
|---|---|---|
| the rover slides in a minute by | 4, 4 cm | 80.5, 80.5 m |
| its speed at the end | under 1 mm/s | 1.37, 1.37 m/s |
| weight carried by its wheels | 99 % | 99 % |

**On stock**, the rover settles by 3 cm in the first ten seconds, then holds. At rest, this tyre holds 0.3 times its
load (`frictionAdherent`), times the automatic friction of the game, times the grip of the terrain:

| | on the Mun, stock | on Vall, stock | on Vall, with this mod |
|---|---|---|---|
| automatic friction | 0.67 | 0.78 | 2, as on Kerbin |
| grip of the terrain | 1, everywhere | 1, everywhere | 0.11, ice |
| holds the rover up to a slope of | about 11° | about 13° | about 4° |

(Worked out, not measured.)

**With this mod**, the rover sets off as soon as the save is loaded, reaches 1.5 m/s in 20 s, and does not stop.
`KSP.log` tells that each tyre stands on the terrain of Vall, ice. A rover parked on such a slope in
an older game slides once this mod is installed ([Limits](../README.md#limits)).

## Played by a script

In [`ksp-auto-tests/wheels/terrain-grip/automation/`](../../../../ksp-auto-tests/wheels/terrain-grip/automation/), after
`_setup/setup.py` (steps 1 and 5 make the save this test loads): `rover-on-ice/setup.py --install stock` (or `fix`),
then `rover-on-ice/run.py --install stock --log rover-on-ice-stock.log.gz > rover-on-ice-stock.txt`; `extract.py` writes
the first table above from the raw log and the `KSP.log` of the session, and `validate.py --install stock` (or `fix`)
checks it, one PASS or FAIL per claim, at each load: the rover keeps its 26 parts, stands on its six wheels, which carry
all its weight, and Valentina does not move; on stock, it moves by less than 50 cm, and lies still at the end; with this
mod, it slides by more than 5 m, and still slides at the end.

The raw logs and the `KSP.log` of the runs, in
[`ksp-auto-tests/wheels/terrain-grip/checking/rover-on-ice/`](../../../../ksp-auto-tests/wheels/terrain-grip/checking/rover-on-ice/):
`rover-on-ice-stock` and `rover-on-ice-fix` (`.txt`, `.log.gz`).
