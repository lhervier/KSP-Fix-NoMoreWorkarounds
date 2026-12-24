# Checking the culprit: a rocket on its legs, on ice

Part of [No More Workarounds](../../../../README.md#wheels), [Terrain Grip](../README.md#checked).

On stock, a rocket that slides down the [grass of Kerbin](legs-on-grass.md) holds on a slope of ice as steep: the ground
under it plays no part. With this mod, it is the other way round, as it should be: the grass holds it, the ice does not.

The rocket is read ten times a second through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): where its four legs are, whether each foot touches
the ground, and the load on it. The page is played in the two installs of
[A rocket on its legs, on grass](legs-on-grass.md): *on stock*, without this mod; *with this mod*, as installed; both
with KSP Community Fixes 1.41.1.

## The protocol

1. Load the save. Valentina is the active vessel, the rocket stands about 55 m from her.
2. Touch nothing, and watch the rocket for a minute.

This is done twice.

Both installs load
[`terrain-grip-legs-on-ice-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/terrain-grip/checking/legs-on-ice/terrain-grip-legs-on-ice-save-again.sfs.zip):
the rocket of the page on the grass, 6.5 t on four LT-2 landing legs, brakes and SAS on, on a slope of Vall, 9.6° under
the rocket, the same as on Kerbin. It is the save made without this mod
([`terrain-grip-legs-on-ice.sfs.zip`](../../../../ksp-auto-tests/wheels/terrain-grip/checking/legs-on-ice/terrain-grip-legs-on-ice.sfs.zip))
loaded once with this mod, its suspensions set for the mass they carry now (*Current*), and saved again once Valentina
lies still, the rocket sliding: with this mod, it does not stop. What this mod wrote into it is taken out, but that
setting.

## What it shows

| | on stock | with this mod |
|---|---|---|
| the rocket slides in a minute by | 0.10, 0.12 m | 21.5, 21.5 m |
| its speed at the end | under 1 mm/s | 0.36 m/s |
| weight carried by its legs | 99 % | 99 % |

**On stock**, the rocket moves by 10 cm in the first ten seconds, then holds. It is not the ice that holds it, but its
weight: it is light there. At rest, a leg holds a tenth of its load, whatever it stands on, and the game counts 10 kN on
a leg that carries less (`minimumDownforce`, set to 10 for every landing leg in `ModuleWheelBase`):

| | on Kerbin, stock | on Vall, stock | on Vall, with this mod |
|---|---|---|---|
| each leg carries | 9.5 to 22.6 kN | 1.3 to 5.9 kN | 1.5 to 5.7 kN |
| the slope pulls the rocket with | about 10.6 kN | about 2.4 kN | about 2.4 kN |
| its four legs can hold | about 6.3 kN | 4 kN | 1.3 kN |

(The loads are read, the other two rows worked out from them.)

**With this mod**, the rocket slides at a steady speed and does not stop. `KSP.log` tells that each leg stands on the
terrain of Vall, ice, which gives the metal of its foot a third of the grip of stock. A vessel parked on such a slope in
an older game slides once this mod is installed ([Limits](../README.md#limits)).

## Played by a script

In [`ksp-auto-tests/wheels/terrain-grip/automation/`](../../../../ksp-auto-tests/wheels/terrain-grip/automation/), after
`_setup/setup.py` (steps 1 and 3 make the save this test loads): `legs-on-ice/setup.py --install stock` (or `fix`), then
`legs-on-ice/run.py --install stock --log legs-on-ice-stock.log.gz > legs-on-ice-stock.txt`; `extract.py` writes the
first table above from the raw log and the `KSP.log` of the session, and `validate.py --install stock` (or `fix`) checks
it, one PASS or FAIL per claim, at each load: the rocket keeps its 41 parts, stands on its four feet, which carry all
its weight, and Valentina does not move; on stock, it moves by less than 50 cm, and lies still at the end; with this
mod, it slides by more than 5 m, and still slides at the end.

The raw logs and the `KSP.log` of the runs, in
[`ksp-auto-tests/wheels/terrain-grip/checking/legs-on-ice/`](../../../../ksp-auto-tests/wheels/terrain-grip/checking/legs-on-ice/):
`legs-on-ice-stock` and `legs-on-ice-fix` (`.txt`, `.log.gz`).
