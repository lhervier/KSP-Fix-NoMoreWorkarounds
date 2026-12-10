# Checking the scatter: driving on while the world moves

Part of [No More Workarounds](../../../../README.md#ground), [Scatter](../README.md#checked): the measurements that
check [its culprit](../the-culprit.md), around a rover that keeps driving while the game moves its whole world, on
stock and with this mod.

[KSP Diag - Scatter](https://github.com/lhervier/KSP-Diag-Scatter) lists the objects of scatter nearest to a craft,
and reads each at its *root point*, where the origin of its model is drawn: its distance to the centre of the body,
the distance to the ground right under it, and the difference
([its page](https://github.com/lhervier/KSP-Diag-Scatter/blob/main/docs/what-it-measures.md#the-root-point-of-an-object)).
After a load, it is read in [Checking the scatter: loading the same save](loading.md). The protocol, step by step:
[The protocol: the scatter, while the world moves](driving-protocol.md).

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so every run on this page is played in an install that has it: KSP 1.12.5 with Harmony, ModuleManager,
KSP Community Fixes 1.41.1, the instrument, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer),
which drives the rover — and this mod as installed, or not.

Every 500 m the craft you fly travels, KSP moves the floating origin back onto it, and with it the terrain sphere,
which carries the ground and the holders of the scatter alike. A rover alone on the grass south of the runway of the
KSC, the save `scatter-driving-kerbin`, stops just before a move of the origin; there, the object of scatter nearest
to it is pinned and recorded; then once more just after the move, and once more as far on again, with no move. One
move per load, six loads per install. The grass around the runway is mown: the nearest object of scatter is a tuft
of grass 4.9 km away, the same at every load. Terrain scatter is on, at the density of the settings of the tests,
50%.

Across each move, in millimetres: how the root point of the object, the ground under it and the gap between them
changed; in the last column, the largest change of the three between the record just after the move and the one as
far on again, with no move.

## On stock

| load | the nearest object, pinned | from the rover (m) | root point (mm) | ground under it (mm) | root point above the ground (mm) | with no move, largest change (mm) |
|---|---|---|---|---|---|---|
| 1 | `Kerbin Zn3010001020 / Grass00 #8` | 4944.58 | -33.659 | -33.697 | +0.038 | 0.000 |
| 2 | `Kerbin Zn3010001020 / Grass00 #8` | 4944.73 | +11.831 | +11.861 | -0.030 | 0.000 |
| 3 | `Kerbin Zn3010001020 / Grass00 #8` | 4944.77 | -20.378 | -20.371 | -0.007 | 0.000 |
| 4 | `Kerbin Zn3010001020 / Grass00 #8` | 4944.66 | +23.269 | +23.309 | -0.039 | 0.000 |
| 5 | `Kerbin Zn3010001020 / Grass00 #8` | 4944.67 | -34.257 | -34.243 | -0.015 | 0.000 |
| 6 | `Kerbin Zn3010001020 / Grass00 #8` | 4944.62 | -18.523 | -18.503 | -0.020 | 0.000 |

**The ground jumps at the move, and the object with it**: by 11.831 to 34.257 mm, the root point and the ground under
it by the same amount, within 0.039 mm. The ground and the holders of the scatter hang from the same sphere, through
the same frame, and round the same way when it moves.

## This mod as installed

| load | the nearest object, pinned | from the rover (m) | root point (mm) | ground under it (mm) | root point above the ground (mm) | with no move, largest change (mm) |
|---|---|---|---|---|---|---|
| 1 | `Kerbin Zn3010001020 / Grass00 #8` | 4944.67 | +0.033 | +0.004 | +0.029 | 0.000 |
| 2 | `Kerbin Zn3010001020 / Grass00 #8` | 4944.66 | +0.018 | +0.048 | -0.030 | 0.000 |
| 3 | `Kerbin Zn3010001020 / Grass00 #8` | 4944.76 | +0.023 | +0.023 | 0.000 | 0.000 |
| 4 | `Kerbin Zn3010001020 / Grass00 #8` | 4944.68 | -0.013 | +0.001 | -0.015 | 0.000 |
| 5 | `Kerbin Zn3010001020 / Grass00 #8` | 4944.70 | -0.011 | -0.011 | 0.000 | 0.000 |
| 6 | `Kerbin Zn3010001020 / Grass00 #8` | 4944.61 | -0.002 | -0.010 | +0.008 | 0.000 |

**Nothing jumps**: the root point and the ground under it stay where they are, within 0.048 mm, and the gap between
them within 0.030 mm. The object is 4.9 km from the rover, where single precision steps by half a millimetre: what is
left is that, and nothing more.

## What the measurements say

**While you drive, the scatter stays on its ground, on stock and with this mod.** On stock, the ground jumps at every
move of the world, and the scatter with it. With this mod, neither moves. This mod with its scatter fix turned off
would leave the scatter jumping against a ground that holds: [The scatter](../limits/stock/the-scatter.md), a limit of
its terrain fix alone, which the scatter fix, on by default, closes.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/scatter/automation/`](../../../../ksp-auto-tests/ground/scatter/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `scatter`, and the saves made by hand put into it | `_setup` | `python setup.py` |
| The install: on stock, or with this mod | `driving` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `driving` | `python run.py --install stock --log moves-stock.log.gz > moves-stock.txt` |

`run.py` drives the rover as the protocol says, pins the nearest object before the move and records it at the three
stops; it prints a raw log, one section per stop, with the distance to the origin and the position of the rover. From
it and the `KSP.log` of the session, `extract.py` writes the table of this page, and `validate.py --install stock` (or
`fix`) checks what this page says of it, one PASS or FAIL per claim: each stop where the protocol puts it, the same
object at the three stops of a load, nothing changing with no move, the object staying against its ground within
0.5 mm across a move; on stock, that a move moves the ground by more than 1 mm; with this mod, that it moves neither
the ground nor the object by more than 0.1 mm. Each script tells how to run it. A run takes about nine minutes.

The save, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/scatter/checking/driving/`](../../../../ksp-auto-tests/ground/scatter/checking/driving/):

- the save: [`scatter-driving-kerbin.sfs.zip`](../../../../ksp-auto-tests/ground/scatter/checking/driving/scatter-driving-kerbin.sfs.zip),
  the rover of [Checking the ground: driving on while the world moves](../../terrain/checking/driving.md#the-saves);
- on stock: [`moves-stock.txt`](../../../../ksp-auto-tests/ground/scatter/checking/driving/moves-stock.txt), [`moves-stock.log.gz`](../../../../ksp-auto-tests/ground/scatter/checking/driving/moves-stock.log.gz);
- this mod as installed: [`moves-fix.txt`](../../../../ksp-auto-tests/ground/scatter/checking/driving/moves-fix.txt), [`moves-fix.log.gz`](../../../../ksp-auto-tests/ground/scatter/checking/driving/moves-fix.log.gz).
