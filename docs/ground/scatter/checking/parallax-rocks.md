# Checking the scatter: a rock of Parallax

Part of [No More Workarounds](../../../../README.md#ground), [Scatter](../README.md#parallax): the measurements that
check its fix under Parallax Continued, around a craft resting on one of its rocks, on stock and with this mod.

**Status: checked with this mod as installed, no problem — a craft resting on a rock of Parallax stays on it, load
after load, an hour of time warp before each, and after a restart of KSP. This mod also corrects a bug of Parallax
here: without it, the rock comes back at another height at every load, and once in 24 loads it threw the capsule
off.** The top of the rock under the capsule came back 54 mm apart over twelve loads without this mod, 3.6 mm with
it.

The test is played without this mod and with it as installed, in an install with
[KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most players run: KSP 1.12.5 with
Harmony, ModuleManager, KSP Community Fixes 1.41.1,
[Parallax Continued](https://github.com/Gameslinx/Parallax-Continued) 1.1.2 with its stock textures (terrain 1.1.1,
scatter 1.1.1, planets 1.0.3) and what it requires, Kopernicus (assembly 1.0.257), ModularFlightIntegrator 1.3.0.0,
KSPTextureLoader 1.0.47, Shabby 0.4.2 and KSPBurst 1.7.4.15, Deferred 1.3.5.0, which nobody plays Parallax without,
both instruments, [KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel) and
[KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight), and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. *On stock* means that
install without this mod.

## The bug of Parallax

Parallax does not place its objects in double precision. Read in its source (`TerrainScatters.compute`,
`Distribute`; `CollisionManager.CreateGameObject`), in 1.0.5 as in 1.1.2: each object is a point of a triangle of the
mesh of a stock terrain quad, taken in the frame of the quad, and its collider is made a child of the quad, at that
point. The object, drawn and hit, sits on the mesh stock builds for the quad. Stock builds that mesh in single
precision, a little differently at every load ([the culprit of the ground](../../terrain/the-culprit.md)), and
the rock moves with it: on stock, the top of the rock under the capsule came back 54 mm apart over twelve loads,
while the ground KSP computes there, in double precision, stayed within 3.8 mm. A craft resting on the rock settles
on it again at each load; when the rock comes back higher than where the craft was saved, KSP takes the craft off
rails inside it, and the physics engine throws it out: at the seventh load after the restart, the capsule went up by
923 mm and came down beside the rock, 1.9 m lower and some 4.5 m away.

This mod builds the terrain quad at the same place at every load, and Parallax places its rocks on that quad: with it,
the top of the rock comes back within 3.6 mm, and the capsule moves by 3.7 mm at most. Nothing in this mod is aimed
at Parallax; it corrects the rocks of Parallax by correcting the ground they stand on.

## The protocol

**The save**, `scatter-parallax-rocks`: a Mk1 command pod on an empty FL-T100 fuel tank, landed on top of
a rock of the Mun (latitude −12.3989°, longitude 91.7332°), the top of the rock some 2.94 m above the ground KSP
computes there. A craft of two parts on purpose: KSP puts a craft of a single part back down on whatever is under it
at every load (`Vessel.CheckGroundCollision`), which would hide where the rock came back. Made with Parallax 1.1.2 and
this mod: Parallax 1.1.0 placed its objects anew (the grid of `Distribute`), and a rock of an older save no longer
grows where the craft was left.

In a sandbox game, both instruments open: load the save twelve times, with an hour of game time of time warp before
each load; after each load, once the craft lies still and the digits of both instruments stop moving, record in both.
Then start KSP again, and the same twelve loads. The hour of time warp makes KSP turn the body in the scene by the
time played before each load
([A frame that moves: the floating origin](../../how-ksp-builds-the-ground/README.md#a-frame-that-moves-the-floating-origin)):
the rock and the ground under it are placed again from another orientation of the body.

*Moved* (KSP Diag - Landed Vessel) is how far the craft settled from where the save put it, along the vertical,
negative downwards. *Difference* (KSP Diag - Terrain Height) is the surface the craft touches, the top of the rock,
minus the ground KSP computes there.

## Without this mod

### Moved (mm)

| load | first session | after a restart |
|---|---|---|
| 1 | -14.619 | -10.137 |
| 2 | +12.182 | +11.833 |
| 3 | +12.447 | +9.214 |
| 4 | +0.182 | +21.664 |
| 5 | +1.137 | -3.883 |
| 6 | +19.614 | +7.141 |
| 7 | +3.032 | -1,921.597 |
| 8 | +6.920 | -19.692 |
| 9 | +3.847 | -8.389 |
| 10 | +10.577 | -1.158 |
| 11 | +0.436 | -5.291 |
| 12 | +4.959 | +1.151 |

### Settled

| series | loads | distance to the centre | float step there | spread of *On rails* | spread of *Settled* | in steps |
|---|---|---|---|---|---|---|
| first session | 12 | 202.1 km | 15.6 mm | 0.000 mm | 34.233 mm | 2.19 |
| after a restart | 12 | 202.1 km | 15.6 mm | 0.000 mm | 1943.261 mm | 124.37 |

### Difference (mm)

| load | first session | after a restart |
|---|---|---|
| 1 | +2,922.570 | +2,927.641 |
| 2 | +2,948.132 | +2,953.015 |
| 3 | +2,955.288 | +2,951.243 |
| 4 | +2,937.239 | +2,970.166 |
| 5 | +2,938.776 | +2,933.479 |
| 6 | +2,976.353 | +2,949.321 |
| 7 | +2,940.816 | +758.853 |
| 8 | +2,947.109 | +2,917.611 |
| 9 | +2,945.671 | +2,927.917 |
| 10 | +2,953.501 | +2,937.776 |
| 11 | +2,939.518 | +2,931.507 |
| 12 | +2,940.929 | +2,938.159 |
| **lowest to highest** | **53.783** | **2211.312** |
| *the same, for the height KSP computes* | *3.786* | *163.629* |

**The rock comes back at another height at every load**, 54 mm apart in the first session, and the capsule settles
on it, *Moved* from −14.6 to +19.6 mm. After the restart, the same, but at the seventh load: the capsule was thrown
off the rock, and lay 1.9 m lower beside it; its *Difference* and the height KSP computes under it are read where it
fell. The next load puts it back on the rock: load 7 aside, the top of the rock came back 52.6 mm apart.

## This mod as installed

### Moved (mm)

| load | first session | after a restart |
|---|---|---|
| 1 | +0.017 | -0.002 |
| 2 | +0.019 | +0.009 |
| 3 | +0.016 | +0.007 |
| 4 | +0.027 | +0.024 |
| 5 | +0.024 | -3.747 |
| 6 | -3.726 | +0.004 |
| 7 | +0.041 | +0.027 |
| 8 | +0.020 | +0.017 |
| 9 | +0.020 | +0.017 |
| 10 | +0.021 | +0.032 |
| 11 | +0.015 | +0.033 |
| 12 | -3.713 | -3.733 |

### Settled

| series | loads | distance to the centre | float step there | spread of *On rails* | spread of *Settled* | in steps |
|---|---|---|---|---|---|---|
| first session | 12 | 202.1 km | 15.6 mm | 0.000 mm | 3.767 mm | 0.24 |
| after a restart | 12 | 202.1 km | 15.6 mm | 0.000 mm | 3.781 mm | 0.24 |

### Difference (mm)

| load | first session | after a restart |
|---|---|---|
| 1 | +2,937.516 | +2,937.507 |
| 2 | +2,937.530 | +2,937.519 |
| 3 | +2,937.498 | +2,937.515 |
| 4 | +2,937.511 | +2,937.507 |
| 5 | +2,937.510 | +2,933.894 |
| 6 | +2,933.904 | +2,937.516 |
| 7 | +2,937.526 | +2,937.515 |
| 8 | +2,937.510 | +2,937.507 |
| 9 | +2,937.508 | +2,937.500 |
| 10 | +2,937.510 | +2,937.516 |
| 11 | +2,937.520 | +2,937.524 |
| 12 | +2,933.912 | +2,933.900 |
| **lowest to highest** | **3.626** | **3.630** |
| *the same, for the height KSP computes* | *0.009* | *0.009* |

**The capsule stays on its rock at every load**, and the ground KSP computes under it is the same within 0.009 mm.
The top of the rock comes back at one of two heights, 3.6 mm apart, the same two in both sessions: at three loads
out of 24 the lower one, and the capsule settles 3.7 mm lower with it. Why the rock comes back at two heights is not
known; it is no worse than that.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/scatter/automation/`](../../../../ksp-auto-tests/ground/scatter/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `scatter-kopernicus`, and the save put into it | `_setup` | `python setup.py` |
| The install: Parallax and what it requires, without this mod or with it | `parallax-rocks` | `python setup.py --install parallax-stock` (or `parallax-fix`) |
| The protocol, on the same install | `parallax-rocks` | `python run.py --install parallax-stock --log rocks-parallax-stock.log.gz > rocks-parallax-stock.txt` |

Parallax, its textures and what it requires are installed at their latest version on CKAN; the versions of a run are
read from its `KSP.log`. `run.py` plays the two sessions of twelve loads, waits each time for the craft to lie still
and for the digits of both instruments to stop moving, then records in both; it prints a raw log, one section per
load. From it and the `KSP.log` of both sessions, `extract.py` writes the tables of this page, and
`validate.py --install parallax-stock` (or `parallax-fix`) checks what this page says of them, one PASS or FAIL per
claim: Parallax and Kopernicus loaded, twelve loads in each of two sessions, the craft landed and both instruments
recorded at each; on stock, that the top of the rock comes back more than a tenth of a float step apart in each
session; with this mod, that the craft stays on its rock (*Moved* within 100 mm at every load), that the top of the
rock comes back and the craft comes to rest within 5 mm in each session, and that the ground KSP computes stays within
0.1 mm. Each script tells how to run it. A run takes about twelve minutes per install.

The save, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/scatter/checking/parallax-rocks/`](../../../../ksp-auto-tests/ground/scatter/checking/parallax-rocks/):

- the save: [`scatter-parallax-rocks.sfs.zip`](../../../../ksp-auto-tests/ground/scatter/checking/parallax-rocks/scatter-parallax-rocks.sfs.zip);
- on stock: [`rocks-parallax-stock.txt`](../../../../ksp-auto-tests/ground/scatter/checking/parallax-rocks/rocks-parallax-stock.txt), [`rocks-parallax-stock.log.gz`](../../../../ksp-auto-tests/ground/scatter/checking/parallax-rocks/rocks-parallax-stock.log.gz);
- this mod as installed: [`rocks-parallax-fix.txt`](../../../../ksp-auto-tests/ground/scatter/checking/parallax-rocks/rocks-parallax-fix.txt), [`rocks-parallax-fix.log.gz`](../../../../ksp-auto-tests/ground/scatter/checking/parallax-rocks/rocks-parallax-fix.log.gz).
