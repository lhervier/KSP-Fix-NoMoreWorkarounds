# Checking the ROCs: loading the same save

Part of [No More Workarounds](../../../../README.md#ground), [Rocs](../README.md#checked): the measurements that
check [their culprit](../the-culprit.md), on a kerbal standing on a surface feature, handed back by a save, on stock
and with this mod as installed.

The features cannot be read directly by any instrument, so a kerbal is stood on one: since the feature
carries a collider, wherever it is placed at load is where the kerbal comes to rest, and the ray of
[KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight) cast down from the kerbal hits the
top of the feature. Two instruments, each page carrying its method:
[KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel) measures the kerbal, its distance to
the centre of the body as the save hands it back (*On rails*) and once it has settled (*Settled*), and the difference
(*Moved*); KSP Diag - Terrain Height measures the collision surface under the kerbal, here the top of the feature, and
the height KSP computes for that spot, the ground: their difference (*Difference*) is how far the top of the feature
stands above the ground.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes),
the base most players run, so this campaign is run in an install that has it: KSP 1.12.5 with the
Breaking Ground expansion, Harmony, ModuleManager, KSP Community Fixes 1.41.1, the two instruments, and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Two installs: *on
stock*, without this mod; *with this mod*, as installed, with its fix of the surface features
([The fix: the ROCs](../the-fix.md)).

## The protocol

The protocol of the ground, with a kerbal on a surface feature instead of a capsule on bare ground: the
same save loaded six times, nothing touched in between, a *Record* in both instruments once their live lines stop
moving, never a save during the series.

**→ Full chapter: [The protocol: loading the same save](../../terrain/checking/loading.md#the-protocol)**

The save made by hand, [`rocs-loading.sfs.zip`](../../../../ksp-auto-tests/ground/rocs/checking/loading/rocs-loading.sfs.zip):
Jebediah Kerman standing on a small Mun stone, on the Mun (latitude −12.4400°, longitude 91.7898°), the pod Jebediah
stepped out of standing 6 m away. The stone carries one convex collider. That save was made with this mod's terrain
fix but not its fix of the surface features: with this mod as installed, the stone stands 9.5 mm lower, and the kerbal
would settle that much lower at every load. It is the starting point: loaded once with this mod, the game saved again
once the kerbal and the pod have come to rest, and what this mod wrote into the save taken out,
[`rocs-loading-save-again.sfs.zip`](../../../../ksp-auto-tests/ground/rocs/checking/loading/rocs-loading-save-again.sfs.zip)
is the save both installs load. Unzip it into the folder of a sandbox game and load it from that game.

A kerbal is a craft of a single part, and KSP sets such a craft back onto the ground itself at load when it
finds it more than 10 cm off, with a line `ground contact! - error. Moving Vessel` in `KSP.log`. No such
line appears in either session: every load below is the stone's alone.

## The kerbal and the stone, over six loads

*On rails* reads 202,138,096.650 mm on every load of both installs: the save hands the kerbal back at the same place.

| load | on stock, *Moved* | *Difference* | with this mod, *Moved* | *Difference* |
|---|---|---|---|---|
| 1 | −11.625 mm | +613.298 mm | −0.027 mm | +624.944 mm |
| 2 | −0.592 mm | +624.394 mm | −0.029 mm | +624.945 mm |
| 3 | +16.086 mm | +641.015 mm | −0.029 mm | +624.936 mm |
| 4 | −12.431 mm | +608.989 mm | −0.032 mm | +624.938 mm |
| 5 | −11.794 mm | +609.651 mm | −0.030 mm | +624.943 mm |
| 6 | −3.065 mm | +621.942 mm | −0.037 mm | +624.937 mm |
| **range** | **28.517 mm** | **32.026 mm** | **0.010 mm** | **0.009 mm** |

The ranges are those of *Settled* and of *Difference*. A float steps by 15.6 mm at 202 km from the centre of the
Mun: on stock, the kerbal spreads over 1.8 steps. The height KSP computes for the spot under the kerbal stays within
0.096 mm on stock and 0.002 mm with this mod: what moves is the stone.

## What the measurements say

**On stock, the stone comes back at another height at every load, and the kerbal standing on it with it; with this
mod as installed, it no longer does.** On stock, the top of the stone comes back over 32 mm, and the kerbal settles
over 28.5 mm: the stone comes back where the rounding of its holder puts it, and whatever rests on it is moved with
it. With this mod, the holder hangs from the quad of the ground, and the top of the stone comes back within
0.009 mm, the kerbal within 0.010 mm, load after load.

*Moved* is a few hundredths of a millimetre with this mod: the save loaded was saved again with it, the kerbal where
it came to rest on the stone.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/rocs/automation/`](../../../../ksp-auto-tests/ground/rocs/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `rocs`, and the save made by hand put into it | `_setup` | `python setup.py --step 1` |
| The save saved again with this mod | `_setup` | `python setup.py --step 2` |
| The install: on stock, or with this mod | `loading` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `loading` | `python run.py --install stock --log loads-stock.log.gz > loads-stock.txt` |

`run.py` prints a raw log: a section per load, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables of this page, and `validate.py --install stock` (or `fix`) checks what this
page says of them, one PASS or FAIL per claim: on both, that the kerbal is handed back at the same place, landed and
at rest at every load, never moved by KSP itself; on stock, that the top of the stone and the kerbal spread over more
than a tenth of a float step; with this mod, that both stay within 0.1 mm, and that `KSP.log` tells the fix of the
surface features installed and the features of the Mun drawn from their quads. Each script tells how to run it.

Step 2 of `_setup` makes the save this page loads: it installs this mod, loads the save made by hand, waits until the
kerbal and the pod lie still, records both instruments, saves the game and takes out of the save what this mod wrote.
It checks what it made, one PASS or FAIL per claim: this mod's fixes installed, both craft at rest, the kerbal moved by
less than 50 mm, the save holding both craft landed, and nothing of this mod left in it. The save it makes differs
from the one published by a fraction of a millimetre: where a craft comes to rest varies a little from one load to
the next.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/rocs/checking/loading/`](../../../../ksp-auto-tests/ground/rocs/checking/loading/):

- the save made by hand: [`rocs-loading.sfs.zip`](../../../../ksp-auto-tests/ground/rocs/checking/loading/rocs-loading.sfs.zip);
- the save made again with this mod, which every run loads:
  [`rocs-loading-save-again.sfs.zip`](../../../../ksp-auto-tests/ground/rocs/checking/loading/rocs-loading-save-again.sfs.zip);
- saving it again (step 2 of `_setup`):
  [`save-again.txt`](../../../../ksp-auto-tests/ground/rocs/checking/loading/save-again.txt),
  [`save-again.log.gz`](../../../../ksp-auto-tests/ground/rocs/checking/loading/save-again.log.gz);
- on stock: [`loads-stock.txt`](../../../../ksp-auto-tests/ground/rocs/checking/loading/loads-stock.txt),
  [`loads-stock.log.gz`](../../../../ksp-auto-tests/ground/rocs/checking/loading/loads-stock.log.gz);
- this mod as installed: [`loads-fix.txt`](../../../../ksp-auto-tests/ground/rocs/checking/loading/loads-fix.txt),
  [`loads-fix.log.gz`](../../../../ksp-auto-tests/ground/rocs/checking/loading/loads-fix.log.gz).
