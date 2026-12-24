# Checking the culprit: a rocket on its legs, on grass

Part of [No More Workarounds](../../../../README.md#wheels), [Terrain Grip](../README.md#checked).

If every terrain is as slippery as ice for a landing leg, a rocket standing on its legs slides down a slope of grass,
brakes on. On stock, this one does. With this mod, the soil under the grass should hold it.

![A rocket on its landing legs sliding down a grassy slope of Kerbin past Valentina, on stock](../imgs/legs-slide.gif)

*KSP 1.12.5, KSP Community Fixes, without this mod: the save just loaded, nothing touched. One minute, sped up 10 times.
Valentina stands still.*

The rocket is read ten times a second through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): where its four legs are, whether each foot touches
the ground, and the load on it. Where the rocket stands is the middle of its four legs.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this page is played in an install that has it: KSP 1.12.5 with Harmony, ModuleManager, KSP Community
Fixes 1.41.1 and KSP-Util-MCPServer, which plays the protocol. Two installs: *on stock*, without this mod; *with this
mod*, as installed.

## The protocol

1. Load the save. Valentina is the active vessel, the rocket stands 15 m from her.
2. Touch nothing, and watch the rocket for a minute.

This is done twice.

Both installs load
[`terrain-grip-legs-on-grass-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/terrain-grip/checking/legs-on-grass/terrain-grip-legs-on-grass-save-again.sfs.zip):
on a grassy slope of Kerbin, 9.6° under the rocket, `TerrainGrip Rocket`, 6.5 t and 41 parts on four LT-2 landing legs,
brakes and SAS on. It has no engine under its tank: nothing but its four feet can touch the ground and hold it. It is
the save made without this mod
([`terrain-grip-legs-on-grass.sfs.zip`](../../../../ksp-auto-tests/wheels/terrain-grip/checking/legs-on-grass/terrain-grip-legs-on-grass.sfs.zip))
loaded once with this mod, its suspensions set, and saved again once at rest.

The suspensions are set in the *Suspensions* window of [Fixed Tuning](../../fixed-tuning/README.md), as a player does:
*Current*, for the mass they carry now. The save keeps that setting, which only this mod reads: on stock, the legs have
the spring set by hand in the save (*Spring/Damper: Manual*, spring 2). Everything else this mod wrote into the save is
taken out.

## What it shows

The two loads:

| | on stock | with this mod |
|---|---|---|
| the rocket slides in a minute by | 9.40, 8.87 m | 5, 5 mm |
| its speed at the end | 0.14, 0.12 m/s | 0 |
| weight carried by its legs | 99 % | 99 % |

The first load, step by step:

| after | on stock: slid by | with this mod: slid by |
|---|---|---|
| 10 s | 1.73 m | 5 mm |
| 20 s | 3.60 m | 5 mm |
| 30 s | 5.35 m | 5 mm |
| 40 s | 6.69 m | 5 mm |
| 50 s | 8.04 m | 5 mm |
| 60 s | 9.38 m | 5 mm |

**On stock**, the rocket sets off as soon as the save is loaded, and never stops: it still slides at 12 to 14 cm/s after a
minute.

**With this mod**, its feet settle by 5 mm in the first seconds, then it does not move any more. `KSP.log` tells what each
leg stands on: the terrain of Kerbin, soil, which gives the metal of its foot three times the grip of stock.

## Played by a script

In [`ksp-auto-tests/wheels/terrain-grip/automation/`](../../../../ksp-auto-tests/wheels/terrain-grip/automation/),
after `_setup/setup.py` (steps 1 and 2 make the save this test loads): `legs-on-grass/setup.py --install stock` (or
`fix`), then `legs-on-grass/run.py --install stock --log legs-on-grass-stock.log.gz > legs-on-grass-stock.txt`;
`extract.py` writes the tables above from the raw log and the `KSP.log` of the session, and `validate.py --install stock`
(or `fix`) checks them, one PASS or FAIL per claim, at each load: the rocket keeps its 41 parts, stands on its four feet,
which carry all its weight, and Valentina does not move; on stock, it slides by more than 5 m, and still slides at the
end; with this mod, it moves by less than 5 cm, and lies still at the end.

The raw logs and the `KSP.log` of the runs, in
[`ksp-auto-tests/wheels/terrain-grip/checking/legs-on-grass/`](../../../../ksp-auto-tests/wheels/terrain-grip/checking/legs-on-grass/):
`legs-on-grass-stock` and `legs-on-grass-fix` (`.txt`, `.log.gz`).
