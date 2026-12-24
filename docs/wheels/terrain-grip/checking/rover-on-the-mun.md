# Checking the culprit: a braked rover on the Mun

Part of [No More Workarounds](../../../../README.md#wheels), [Terrain Grip](../README.md#checked).

On stock, the grip of a tyre drops with gravity, on top of the weight it carries: a rover left on a slope of the Mun,
brakes on, slides down. With this mod, the tyre keeps the grip it has on Kerbin, and the regolith should hold it.

![A braked rover sliding down a slope of the Mun past Valentina, on stock](../imgs/rover-slide.gif)

*KSP 1.12.5, KSP Community Fixes, without this mod: the save just loaded, nothing touched, brakes on. One minute, sped
up 10 times. Valentina stands still.*

The rover is read ten times a second through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): where its six wheels are, whether each touches the
ground, and the load on it. Where the rover stands is the middle of its six wheels. The page is played in the two
installs of [A rocket on its legs, on grass](legs-on-grass.md): *on stock*, without this mod; *with this mod*, as
installed; both with KSP Community Fixes 1.41.1.

## The protocol

1. Load the save. Valentina is the active vessel, the rover stands 16 m from her.
2. Touch nothing, and watch the rover for a minute.

This is done twice.

Both installs load
[`terrain-grip-rover-on-the-mun-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/terrain-grip/checking/rover-on-the-mun/terrain-grip-rover-on-the-mun-save-again.sfs.zip):
on a slope of the Mun, 14.8° under the rover, `TerrainGrip Rover`, 14 t and 26 parts on six TR-2L wheels, brakes on, the
friction of its wheels left to the game (*Friction Control: Auto*).
It is the save made without this mod
([`terrain-grip-rover-on-the-mun.sfs.zip`](../../../../ksp-auto-tests/wheels/terrain-grip/checking/rover-on-the-mun/terrain-grip-rover-on-the-mun.sfs.zip))
loaded once with this mod, its suspensions set for the mass they carry now (*Current*, in the *Suspensions* window of
[Fixed Tuning](../../fixed-tuning/README.md)), and saved again once at rest. What this mod wrote into it is
taken out, but that setting, which only this mod reads: on stock, the springs are those set by hand in the save
(*Spring/Damper: Manual*, spring 3).

## What it shows

| | on stock | with this mod |
|---|---|---|
| the rover slides in a minute by | 48.5, 48.5 m | 0, 0 m |
| its speed at the end | 0.83, 0.83 m/s | 0 |
| weight carried by its wheels | 97 % | 97 % |

**On stock**, the rover sets off as soon as the save is loaded, reaches nearly 1 m/s in 20 s, and never stops: its
brakes lock the wheels, the tyres slide. At rest, this tyre holds 0.3 times its load (`frictionAdherent`), times the
automatic friction of the game, times the grip of the terrain:

| | on the Mun, stock | on the Mun, with this mod |
|---|---|---|
| automatic friction | 0.67 | 2, as on Kerbin |
| grip of the terrain | 1, everywhere | 0.78, regolith |
| holds the rover up to a slope of | about 11° | about 25° |

(Worked out, not measured.)

**With this mod**, it does not move. `KSP.log` tells that each tyre stands on the terrain of the Mun, regolith.

## Played by a script

In [`ksp-auto-tests/wheels/terrain-grip/automation/`](../../../../ksp-auto-tests/wheels/terrain-grip/automation/), after
`_setup/setup.py` (steps 1 and 4 make the save this test loads): `rover-on-the-mun/setup.py --install stock` (or `fix`),
then `rover-on-the-mun/run.py --install stock --log rover-on-the-mun-stock.log.gz > rover-on-the-mun-stock.txt`;
`extract.py` writes the first table above from the raw log and the `KSP.log` of the session, and `validate.py --install
stock` (or `fix`) checks it, one PASS or FAIL per claim, at each load: the rover keeps its 26 parts, stands on its six
wheels, which carry all its weight, and Valentina does not move; on stock, it slides by more than 5 m, and still slides
at the end; with this mod, it moves by less than 5 cm, and lies still at the end.

The raw logs and the `KSP.log` of the runs, in
[`ksp-auto-tests/wheels/terrain-grip/checking/rover-on-the-mun/`](../../../../ksp-auto-tests/wheels/terrain-grip/checking/rover-on-the-mun/):
`rover-on-the-mun-stock` and `rover-on-the-mun-fix` (`.txt`, `.log.gz`).
