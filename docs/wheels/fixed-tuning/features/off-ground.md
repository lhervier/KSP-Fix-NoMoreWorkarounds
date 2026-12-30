# Features: legs off the ground

Part of [No More Workarounds](../../../../README.md#wheels), [Fixed Tuning](../README.md#features): a lander that stands
on four of its eight legs, on the default setting, then set by the player for the four that carry it.

A *Features* page checks what this mod adds to the game. Stock has nothing of it to compare with: it is played with
this mod only, as installed, in KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1 and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Its scripts guard what
it shows against a regression, a new version of KSP or of this mod.

## The protocol

`SuspensionBounce Lander`, a lander of 3.9 t on eight LT-1 legs, on the ground west of the space centre, Bill beside it;
four of its legs touch the ground, the four others do not. It is the save of
[a landing leg placed alone](../../damper-bounce/non-regression/stock/landing-leg.md), a page of Damper Bounce, made again with this mod,
[`fixed-tuning-landing-leg-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/fixed-tuning/saved-again/fixed-tuning-landing-leg-save-again.sfs.zip):
unzip it into the folder of a sandbox game and load it from that game.

1. Load the save, switch to the lander, and open the Suspensions window: the lander is in *Default*.
2. Press *Manual*, untick the four legs off the ground, and press *Current*.
3. Save the game, and load it again.

## What it shows

| | the four legs on the ground | the four off it |
|---|---|---|
| in *Default* | set for 0.36 t, 17.6 kN/m, 62 % | set for 0.36 t, 17.6 kN/m |
| *Manual*, the four off it unticked, *Current* | set for 0.97 t, 47.8 kN/m, 33 % | unticked, left as they were |
| saved, loaded again | the same | the same |

**The default setting shares the lander among all its legs**: an eighth of it each, halfway between empty and full. It cannot
tell a leg off the ground from one that carries: the four on the ground carry a quarter of the lander each, full, 2.7
times what they are set for, and sink to 62 % of their travel. The line of *Default* says so: set for 2.9 t, 3.9 t now.

**The player tells it with the ticks**: in *Manual*, an unticked leg carries nothing. *Current* shares the lander of
now among the four ticked legs, a quarter each, and they come back to the target, 33 %. The unticked legs are left as
they were. **The save keeps the ticks**, with the settings.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/wheels/fixed-tuning/automation/`](../../../../ksp-auto-tests/wheels/fixed-tuning/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `fixed-tuning`, and the saves made without this mod put into it | `_setup` | `python setup.py --step 1` |
| The lander's save saved again with this mod | `_setup` | `python setup.py --step 3` |
| The install, with this mod | `off-ground` | `python setup.py --install fix` |
| The protocol | `off-ground` | `python run.py --install fix --log off-ground-fix.log.gz > off-ground-fix.txt` |

`run.py` prints a raw log: a section per scene, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables the figures above come from, and `validate.py --install fix` checks what this
page says of them, one PASS or FAIL per claim: this mod running, no part exploded; on the default setting, every leg set for an
eighth of the lander's mean mass, four on the ground between 50 and 75 % of their travel, four off it; in manual, the
four off the ground unticked and left as the default setting set them, the four others set for a quarter of its mass of now,
between 30 and 36 %; the same once loaded again. Each script tells how to run it.

The raw log and the `KSP.log` of the run on this page, in
[`ksp-auto-tests/wheels/fixed-tuning/features/off-ground/`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/off-ground/):
[`off-ground-fix.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/off-ground/off-ground-fix.txt),
[`off-ground-fix.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/off-ground/off-ground-fix.log.gz).
