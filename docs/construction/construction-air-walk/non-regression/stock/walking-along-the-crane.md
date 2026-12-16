# Walking along the crane

Part of [No More Workarounds](../../../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Air Walk Fix](../../README.md#non-regression-tests): one non-regression test, on stock.

**Status: unchanged.** Nothing held, Harraud walks in short steps from the solar panel he stands on to the one on the
other side of the docking port: on both installs, over the same parts, standing at every step, and this mod counts no
contact once.

*Why.* This fix acts on every contact of a kerbal, not only in EVA construction mode: whenever the game counts a
contact of a kerbal more than once, it brings that count back to one. A kerbal walking along a vessel steps from one
part to the next, and from one collider to the next; this checks that such a walk goes as on stock.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this test is played in an install that has it: KSP 1.12.5 with the Breaking Ground expansion,
Harmony, ModuleManager, KSP Community Fixes 1.41.1, and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Two installs: *on
stock*, without this mod; *with this mod*, as installed.

## The protocol

The crane of [Checked](../../checking/walk-off.md), on the Mun: Harraud stands on an OX-STAT solar panel on top of
its tank, 8.6 m above the ground; a second OX-STAT lies east of him, on the other side of the Chop-O-Tron Jr docking
port.

1. Load the save, wait until every craft lies still, read Harraud.
2. Turn him east, read him.
3. Press the forward key for 0.1 s, release it, wait 1 second, read him; again, until he stands on the other solar
   panel alone, 12 times at most.

Short presses, as a player does on the Mun: with the key held down, Harraud bounds in the low gravity, and where he
lands varies from one run to the next, onto the hinge at the end of the tank, down onto an arm of the crane, or to the
ground. Each reading tells the parts he touches with the count the game keeps of each contact
(`Part.currentCollisions` of his part, read by `get_member`), his height above the ground, whether he counts as
landed, and his state.

The save is the one of [Checked](../../checking/walk-off.md#the-protocol), made again with this mod.

## Harraud at each step

On stock:

| step | touching (count) | height | landed | state |
|---|---|---|---|---|
| 0 | OX-STAT 2245439623 (1) | 8.601 m | True | Idle (Grounded) |
| 1 | OX-STAT 2245439623 (1) | 8.600 m | True | Idle (Grounded) |
| 2 | docking port 116200897 (1) | 8.658 m | True | Idle (Grounded) |
| 3 | docking port 116200897 (1) | 8.674 m | True | Idle (Grounded) |
| 4 | docking port 116200897 (1) | 8.674 m | True | Idle (Grounded) |
| 5 | docking port 116200897 (1) | 8.673 m | True | Idle (Grounded) |
| 6 | OX-STAT 1124444600 (1) | 8.597 m | True | Idle (Grounded) |

With this mod:

| step | touching (count) | height | landed | state |
|---|---|---|---|---|
| 0 | OX-STAT 2245439623 (1) | 8.664 m | True | Idle (Grounded) |
| 1 | OX-STAT 2245439623 (1), docking port 116200897 (1) | 8.664 m | True | Idle (Grounded) |
| 2 | docking port 116200897 (1) | 8.739 m | True | Idle (Grounded) |
| 3 | docking port 116200897 (1) | 8.738 m | True | Idle (Grounded) |
| 4 | docking port 116200897 (1) | 8.738 m | True | Idle (Grounded) |
| 5 | docking port 116200897 (1) | 8.737 m | True | Idle (Grounded) |
| 6 | OX-STAT 1124444600 (1) | 8.661 m | True | Idle (Grounded) |

## What the measurements say

**The walk is the same on both installs: six steps, from one solar panel over the docking port to the other, standing
and landed at every step.** Every contact counts 1 on stock along this walk, so this mod has nothing to correct
there, and `KSP.log` tells no contact counted once during it. With this mod, Harraud touches the port one step
earlier, still on his panel: a short press does not cover the same distance twice, give or take a few centimetres.

Harraud reads 6 to 7 cm higher in the runs with this mod (8.66 m against 8.60 m on the panel), from the same save:
most likely the ground under him, which the [Terrain](../../../../ground/terrain/README.md) fix of this mod builds at
another height; not checked here.

What this walk does not check: a kerbal touching a part with several of its colliders at once, the count of that
contact then going to 2 or 3 on stock, which this mod brings back to 1. Seen when Harraud bounds onto the hinge with
the key held down, too much at random for a test.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/construction/construction-air-walk/automation/`](../../../../../ksp-auto-tests/construction/construction-air-walk/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `construction-air-walk`, the save made without this mod, and that save made again with it | `_setup` | `python setup.py` |
| The install: on stock, or with this mod | `walking-along-the-crane` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `walking-along-the-crane` | `python run.py --install stock --log walking-along-the-crane-stock.log.gz > walking-along-the-crane-stock.txt` |

With this mod, `setup.py` sets `logLevel = Debug` in its `ConstructionAirWalk` node, for `KSP.log` to tell each
contact it counts once. `run.py` presses the forward key with `set_eva_controls`. It prints a raw log: a section per
step, one line per reading of the game. From it and the `KSP.log` of the session, `extract.py` writes the tables of
this page, and `validate.py --install stock` (or `fix`) checks the same claims on both installs, one PASS or FAIL per
claim: this mod running or not, one load, the crane with its 46 parts, Harraud read before the walk and after each
step, more than 5 m above the ground and never fallen over, starting on the first solar panel and ending on the other
alone, still and landed, and no contact counted once by this mod. Each script tells how to run it.

The raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/construction/construction-air-walk/non-regression/stock/walking-along-the-crane/`](../../../../../ksp-auto-tests/construction/construction-air-walk/non-regression/stock/walking-along-the-crane/):

- on stock: [`walking-along-the-crane-stock.txt`](../../../../../ksp-auto-tests/construction/construction-air-walk/non-regression/stock/walking-along-the-crane/walking-along-the-crane-stock.txt),
  [`walking-along-the-crane-stock.log.gz`](../../../../../ksp-auto-tests/construction/construction-air-walk/non-regression/stock/walking-along-the-crane/walking-along-the-crane-stock.log.gz);
- this mod as installed: [`walking-along-the-crane-fix.txt`](../../../../../ksp-auto-tests/construction/construction-air-walk/non-regression/stock/walking-along-the-crane/walking-along-the-crane-fix.txt),
  [`walking-along-the-crane-fix.log.gz`](../../../../../ksp-auto-tests/construction/construction-air-walk/non-regression/stock/walking-along-the-crane/walking-along-the-crane-fix.log.gz).

The save, the one of Checked, is in
[`checking/walk-off/`](../../../../../ksp-auto-tests/construction/construction-air-walk/checking/walk-off/).
