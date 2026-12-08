# Checking the statics: driving on while the world moves

Part of [No More Workarounds](../../../../README.md#ground), [Statics](../README.md#checked): the measurements that
check [its culprit](../the-culprit.md), under a rover driving along the runway of the KSC while the game moves its
whole world, on stock and with this fix.

Every 500 m the craft you fly travels, KSP moves the floating origin back onto it, and with it the terrain sphere,
which carries the runway of the KSC too: the game writes the position of the sphere anew, in float, and every static
hanging from it takes the new rounding. A craft on the deck of the runway then finds the deck a few millimetres higher
or lower than it was a frame before. Correcting the ground is not enough: the runway is a static, placed
apart from the terrain, and [the terrain fix](../../terrain/README.md) does not reach it; this fix places it in double
precision while a craft is near ([The fix: the statics](../the-fix.md)).

A rover launched onto the runway drives east along its deck, and [KSP Diag - Terrain
Height](https://github.com/lhervier/KSP-Diag-TerrainHeight) reads the deck under it on the same spot, just before a
move of the world and just after it, three moves a run; [KSP Diag - Floating
Origin](https://github.com/lhervier/KSP-Diag-FloatingOrigin) tells when the world moves. The protocol, step by step:
[The protocol: on the runway, while the world moves](driving-protocol.md).

This fix is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), so every run
on this page is played in an install that has it: KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1,
both instruments, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol,
and this fix, or not.

On Earth, in Real Solar System, the same moves would shake the runway by up to a float step of 500 mm. Real Solar
System works around it with a runway fix of its own, which keeps the floating origin from moving while a craft rolls
on the runway. With the statics fix, that workaround has nothing left to do, and this mod turns it off: see [Real
Solar System: the runway fix](../non-regression/real-solar-system/the-runway-fix.md).

## On stock

Across each move of the world, on the same spot of the deck, in millimetres: how much the deck under the rover moved
(*Ground under craft*, the first surface the ray meets), how much the height KSP computes for the ground at that spot
changed, and *Difference*, the first minus the second.

| shift | the deck | the height KSP computes | *Difference* |
|---|---|---|---|
| 1 | **+15.432** | +0.000 | +15.432 |
| 2 | **-8.597** | +0.000 | -8.597 |
| 3 | **+2.347** | +0.000 | +2.347 |

Over the series:

| what | value |
|---|---|
| distance to the centre | 600.1 km |
| float step there | 62.5 mm |
| the deck, across a shift, at most | 15.432 mm |
| the deck, across a shift, at least | 2.347 mm |
| the height KSP computes, across a shift, at most | 0.000 mm |
| line 2 from the spot of line 1, at most | 0.021 m |

The deck moves at every move of the world, by up to a quarter of the step of a float at that distance from the centre
of Kerbin, while the height KSP computes for the ground under it does not change: the rover, braked on the deck,
finds it 15.4 mm higher after the first move. On four lines of the six, the digits of the deck had not stopped moving
within half a thousandth of a millimetre after 30 seconds, where with this fix they stop within 17 seconds; the script
records then all the same. The rover stopped within 2.1 cm of the spot of line 1 at every move.

## This fix as installed

| shift | the deck | the height KSP computes | *Difference* |
|---|---|---|---|
| 1 | **-0.071** | +0.000 | -0.071 |
| 2 | **+0.051** | +0.000 | +0.051 |
| 3 | **+0.013** | -0.000 | +0.013 |

Over the series:

| what | value |
|---|---|
| distance to the centre | 600.1 km |
| float step there | 62.5 mm |
| the deck, across a shift, at most | 0.071 mm |
| the deck, across a shift, at least | 0.013 mm |
| the height KSP computes, across a shift, at most | 0.000 mm |
| line 2 from the spot of line 1, at most | 0.023 m |

The deck holds within 0.071 mm across every move, a thousandth of the float step, the rover back within 2.3 cm of its
spot.

## What the measurements say

**The runway moves when the world moves, and this fix holds it.** On stock, at every move of the floating origin,
the deck of the KSC takes a new rounding, by +15.4, −8.6 and +2.3 mm over three moves: under a craft on it, the deck rises or
sinks by as much, every 500 m it drives. The height the game computes for the ground at the same spot does not move: the deck moves on
its own. With this fix, the deck moves by 0.071 mm at most: the statics fix holds the runway through a move of the
origin as it does through a loading ([Checking the statics: loading the same save](loading.md)).

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/statics/automation/`](../../../../ksp-auto-tests/ground/statics/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `statics`, with no craft in it, and the rover put into its `Ships/VAB` | `_setup` | `python setup.py --step 1` |
| The install: on stock, or with this fix | `driving` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `driving` | `python run.py --install stock --log shifts-stock.log.gz > shifts-stock.txt` |

`run.py` launches the rover onto the runway and prints a raw log: one section per line, one line per reading of the
game. From it and the `KSP.log` of the session, `extract.py` writes the tables of this page, and `validate.py
--install stock` (or `fix`) checks what this page says of them, one PASS or FAIL per claim: every line taken on the
deck where the protocol puts it, line 2 within 10 cm of line 1, the rover landed and whole; on stock, that a move
shifts the deck by more than a tenth of a float step; with this fix, that no move shifts it by more than half a
millimetre. Each script tells how to run it. No save is loaded: the game `statics` starts from
[`statics-driving-kerbin.sfs.zip`](../../../../ksp-auto-tests/ground/statics/checking/driving/statics-driving-kerbin.sfs.zip), the sandbox game of the loading page with
its craft taken out, so that no other landed craft keeps KSP from moving the world.

The rover, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/statics/checking/driving/`](../../../../ksp-auto-tests/ground/statics/checking/driving/):

- the rover: [`Diag2-Rover.craft`](../../../../ksp-auto-tests/ground/statics/checking/driving/Diag2-Rover.craft);
- on stock: [`shifts-stock.txt`](../../../../ksp-auto-tests/ground/statics/checking/driving/shifts-stock.txt), [`shifts-stock.log.gz`](../../../../ksp-auto-tests/ground/statics/checking/driving/shifts-stock.log.gz);
- this fix as installed: [`shifts-fix.txt`](../../../../ksp-auto-tests/ground/statics/checking/driving/shifts-fix.txt), [`shifts-fix.log.gz`](../../../../ksp-auto-tests/ground/statics/checking/driving/shifts-fix.log.gz).
