# Features: a leg put back in EVA construction

Part of [No More Workarounds](../../../../README.md#wheels), [Fixed Tuning](../README.md#features): a landing leg
taken off a lander and put back on its tank by a kerbal: on the default setting, it is set for its share, as the others are; set by the player,
it keeps its setting.

A *Features* page checks what this mod adds to the game. Stock has nothing of it to compare with: it is played with
this mod only, as installed, in KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1 and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Its scripts guard what
it shows against a regression, a new version of KSP or of this mod.

## The protocol

A lander on eight landing legs on the ground of Kerbin, Bill beside it: the save of [Damper Bounce, a landing leg put
on the ground](../../damper-bounce/non-regression/stock/landing-leg.md), made again with this mod,
[`fixed-tuning-landing-leg-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/fixed-tuning/saved-again/fixed-tuning-landing-leg-save-again.sfs.zip):
unzip it into the folder of a sandbox game and load it from that game. Three times, the save loaded before each:

1. Set the legs: all on the default setting; or the seven others at 30 kN/m, set by the player; or that one alone.
2. With Bill, open the construction panel, take the leg off with the *Place* tool, and put it back on the tank,
   between two others.
3. The third time, save the game and load it again.

## What it shows

| | the leg put back | the seven others |
|---|---|---|
| every leg on the default setting | default, 16.8 kN/m | default, 17.6 kN/m |
| the seven others set by the player | manual, 16.8 kN/m | 30 kN/m, as set |
| that leg alone set by the player | 30 kN/m, as set | default, 17.6 kN/m |
| the same, saved and loaded again | 30 kN/m, as set | default, 17.6 kN/m |

**Among legs on the default setting, the leg keeps it**, set as they are for its share of the lander: not put back
exactly where it was, it carries a little less by the centre of mass, and gets a spring a little softer. **Among legs the player set, it
becomes manual**, set for its share of the lander halfway between empty and full: the default setting would leave one leg
following its own rule beside seven that do not. **A leg the player set keeps its spring**, on the lander and in the
save. The legs nobody touched are left alone each time.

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
| The install, with this mod | `eva-leg` | `python setup.py --install fix` |
| The protocol | `eva-leg` | `python run.py --install fix --log eva-leg-fix.log.gz > eva-leg-fix.txt` |

`run.py` prints a raw log: a section per scene, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables the figures above come from, and `validate.py --install fix` checks what this
page says of them, one PASS or FAIL per claim: this mod running; the leg put back on the default setting with the spring of its
share, the seven others untouched; among legs set by the player, manual with the spring of its share; set by the
player, its spring kept, after a load too. Each script tells how to run it.

The raw log and the `KSP.log` of the run on this page, in
[`ksp-auto-tests/wheels/fixed-tuning/features/eva-leg/`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/eva-leg/):
[`eva-leg-fix.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/eva-leg/eva-leg-fix.txt),
[`eva-leg-fix.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/eva-leg/eva-leg-fix.log.gz).
