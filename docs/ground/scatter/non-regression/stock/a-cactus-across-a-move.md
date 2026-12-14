# A cactus across a move of the world

Part of [No More Workarounds](../../../../../README.md#ground), [Scatter](../../README.md#non-regression-tests): one
non-regression test, on stock.

**Status: checked with this mod as installed, no problem — across a move of the world, a cactus stays where it stands
against the sand, as on stock.** Every 500 m a rover drives, KSP moves the whole world back under it. On stock, the
ground and the scatter on it then jump together, by the same few centimetres: the cactus is no better placed than
before, but it does not move against the sand. This mod places the ground in double precision, so the ground no
longer jumps; left as stock hangs them, the rocks, the grass and the trees would go on jumping, now against a ground
that holds. This page checks that they do not: the gap between a cactus and the sand under it does not change across
a move, with this mod as on stock.

The test is played on stock and with this mod as installed, in an install with
[KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most players run: KSP 1.12.5 with
Harmony, ModuleManager, KSP Community Fixes 1.41.1, [KSP Diag - Scatter](https://github.com/lhervier/KSP-Diag-Scatter),
the instrument, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol.
*On stock* means that install without this mod.

## Why it could go wrong

The objects of a terrain quad are built from the quad's own vertices, in the quad's own coordinates, and drawn by a
*holder* that hangs under the terrain sphere, like the quad, at the same vector hundreds of kilometres long, stored
in a float ([The culprit: the scatter](../../the-culprit.md)). When the world moves, Unity draws both again through
the new matrix of the sphere: on stock, the quad and its holder hold the same vector and round it the same way, so
the ground and the scatter on it move by the same amount.

This mod places the quads in double precision, and the ground stops moving at a move of the world. The holders are
not quads: left where stock hangs them, they would still be drawn from their 600 km float, draw a new rounding at
every move, and the scatter would jump against a ground that no longer does, by up to a few centimetres
([With the terrain fix](../../the-culprit.md#with-the-terrain-fix)). The scatter fix of this mod, on by default,
hangs each holder from its own quad, so that the scatter is drawn with the very matrix of its ground
([The fix: the scatter](../../the-fix.md)). This page checks that it does: the scatter fix turned off
(`enabled = false` in the `Scatter` node), it would fail.

## The protocol

The protocol of [Checking the scatter: driving on while the world moves](../../checking/driving-protocol.md), with
another save: a rover stops just before a move of the world, the object of scatter nearest to it is pinned in the
window of KSP Diag - Scatter and recorded, then recorded again just after the move, and once more as far on again,
with no move. The instrument reads the object at its *root point*, where the origin of its model is drawn, against
the ground right under it
([its page](https://github.com/lhervier/KSP-Diag-Scatter/blob/main/docs/what-it-measures.md#the-root-point-of-an-object)).

The save `scatter-a-cactus-across-a-move`: a rover in a desert of Kerbin, facing south, the origin of the world on the
rover as the save loads, and a cactus about 500 m ahead, a few degrees off due south. The save was made with the
scatter at full density, and that cactus grows at no other: at half of it, the density of the other pages, the nearest
cactus is 637 m away. In a sandbox game, *Settings → Graphics → Terrain Scatters* on, density at 100 %, the window of
Diag Scatter open (`Alt+F6`), load the save, drive due south and stop 496 m from where the rover started, some 30 m
from the cactus, the nearest object of scatter; pin it and record it, creep on until the world moves, record it
again, then drive on as far again and record it once more. One move per load, six loads per install.

Across each move, in millimetres: how the root point of the cactus, the ground under it and the gap between them
changed; in the last column, the largest change of the three between the record just after the move and the one as
far on again, with no move.

## On stock

| load | the nearest object, pinned | from the rover (m) | root point (mm) | ground under it (mm) | root point above the ground (mm) | with no move, largest change (mm) |
|---|---|---|---|---|---|---|
| 1 | `Kerbin Zn2101001033 / cactus #3` | 31.86 | -6.455 | -6.451 | -0.004 | 0.000 |
| 2 | `Kerbin Zn2101001033 / cactus #3` | 36.57 | -56.560 | -56.560 | 0.000 | 0.000 |
| 3 | `Kerbin Zn2101001033 / cactus #3` | 31.88 | +14.736 | +14.724 | +0.012 | 0.000 |
| 4 | `Kerbin Zn2101001033 / cactus #3` | 40.50 | -24.674 | -24.690 | +0.016 | 0.000 |
| 5 | `Kerbin Zn2101001033 / cactus #3` | 31.88 | -15.724 | -15.724 | 0.000 | 0.000 |
| 6 | `Kerbin Zn2101001033 / cactus #3` | 32.73 | -37.821 | -37.825 | +0.004 | 0.000 |

**The ground jumps at the move, and the cactus with it**: by up to 56.6 mm, the root point and the ground under it by
the same amount, within 0.016 mm. The cactus is no better placed after the move than before, but it has not moved
against the sand.

## This mod as installed

| load | the nearest object, pinned | from the rover (m) | root point (mm) | ground under it (mm) | root point above the ground (mm) | with no move, largest change (mm) |
|---|---|---|---|---|---|---|
| 1 | `Kerbin Zn2101001033 / cactus #3` | 31.03 | +0.002 | +0.020 | -0.018 | 0.000 |
| 2 | `Kerbin Zn2101001033 / cactus #3` | 31.13 | -0.004 | -0.004 | 0.000 | 0.000 |
| 3 | `Kerbin Zn2101001033 / cactus #3` | 31.72 | 0.000 | +0.002 | -0.002 | 0.000 |
| 4 | `Kerbin Zn2101001033 / cactus #3` | 31.70 | -0.001 | +0.007 | -0.007 | 0.000 |
| 5 | `Kerbin Zn2101001033 / cactus #3` | 31.10 | +0.003 | +0.003 | 0.000 | 0.000 |
| 6 | `Kerbin Zn2101001033 / cactus #3` | 31.55 | -0.002 | -0.006 | +0.004 | 0.000 |

**Nothing jumps**: the root point and the ground under it stay where they are, within 0.020 mm, and the gap between
them within 0.018 mm.

## What the measurements say

**Across a move of the world, the cactus stays where it stands against the sand, with this mod as on stock**: the gap
between them changes by 0.018 mm at most with this mod, 0.016 mm on stock, where the ground itself jumps by tens of
millimetres. The holders of the scatter, hung from their quads, move with the ground this mod places, and the jump
that a holder left under the sphere would draw does not happen.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/scatter/automation/`](../../../../../ksp-auto-tests/ground/scatter/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `scatter`, and the saves made by hand put into it | `_setup` | `python setup.py` |
| The install: on stock, or with this mod; the scatter at full density | `a-cactus-across-a-move` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `a-cactus-across-a-move` | `python run.py --install stock --log cactus-stock.log.gz > cactus-stock.txt` |

`run.py` drives the rover as the protocol says, pins the cactus before the move and records it at the three stops; it
prints a raw log, one section per stop, with the distance to the origin and the position of the rover. From it and
the `KSP.log` of the session, `extract.py` writes the tables of this page, and `validate.py --install stock` (or
`fix`) checks what this page says of them, one PASS or FAIL per claim: each stop where the protocol puts it, the same
object at the three stops of a load, a cactus within 5 m of the rover, nothing changing with no move, and the cactus
staying where it is against the ground within 0.1 mm across each move; on stock, also that a move moves the ground by
more than 1 mm, without which the run would show nothing. Each script tells how to run it. A run takes about ten minutes per install.

The save, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/scatter/non-regression/stock/a-cactus-across-a-move/`](../../../../../ksp-auto-tests/ground/scatter/non-regression/stock/a-cactus-across-a-move/):

- the save: [`scatter-a-cactus-across-a-move.sfs.zip`](../../../../../ksp-auto-tests/ground/scatter/non-regression/stock/a-cactus-across-a-move/scatter-a-cactus-across-a-move.sfs.zip);
- on stock: [`cactus-stock.txt`](../../../../../ksp-auto-tests/ground/scatter/non-regression/stock/a-cactus-across-a-move/cactus-stock.txt), [`cactus-stock.log.gz`](../../../../../ksp-auto-tests/ground/scatter/non-regression/stock/a-cactus-across-a-move/cactus-stock.log.gz);
- this mod as installed: [`cactus-fix.txt`](../../../../../ksp-auto-tests/ground/scatter/non-regression/stock/a-cactus-across-a-move/cactus-fix.txt), [`cactus-fix.log.gz`](../../../../../ksp-auto-tests/ground/scatter/non-regression/stock/a-cactus-across-a-move/cactus-fix.log.gz).
