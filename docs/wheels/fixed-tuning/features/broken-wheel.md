# Features: a broken wheel

Part of [No More Workarounds](../../../../README.md#wheels), [Fixed Tuning](../README.md#features): a rover on the default setting
with a broken wheel.

A *Features* page checks what this mod adds to the game. Stock has nothing of it to compare with: it is played with
this mod only, as installed, in KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1 and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Its scripts guard what
it shows against a regression, a new version of KSP or of this mod.

## The protocol

`SuspensionBounce Light Rover`, a rover of a quarter of a ton on four RoveMax S2 wheels at rest on Eve, on the default setting,
one of its wheels broken: the save of [Checking the culprit: a light rover on Eve](../../damper-bounce/checking/light-rover.md), made again
with this mod, its first wheel then broken as a crash breaks it (the game's own damage) and the game saved,
[`fixed-tuning-broken-wheel.sfs.zip`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/broken-wheel/fixed-tuning-broken-wheel.sfs.zip):
unzip it into the folder of a sandbox game and load it from that game.

1. Load the save, and open the Suspensions window.

## What it shows

| | wheel 1 | wheels 2, 3 and 4 | the line of *Default* |
|---|---|---|---|
| as it loads | *BROKEN*, 29.5 kN/m | 29.5 kN/m, 11 to 51 % | 0.3 t, 0.3 t now, Eve |

**A broken wheel is shown broken**: its bar full and red, the leg stretched out, no spring left, *BROKEN* above it.
**Nothing is worked out again for it**: the wheel keeps the default setting of the rover, a quarter of it on Eve,
and so do the three others, which now carry the whole of it and sink deeper on one side.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/wheels/fixed-tuning/automation/`](../../../../ksp-auto-tests/wheels/fixed-tuning/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `fixed-tuning`, and its saves put into it, this one among them | `_setup` | `python setup.py --step 1` |
| The install, with this mod | `broken-wheel` | `python setup.py --install fix` |
| The protocol | `broken-wheel` | `python run.py --install fix --log broken-wheel-fix.log.gz > broken-wheel-fix.txt` |

`run.py` prints a raw log: a section per scene, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables the figures above come from, and `validate.py --install fix` checks what this
page says of them, one PASS or FAIL per claim: this mod running, no part exploded; the wheel broken shown broken, on
the default setting, worked out as for the whole rover; the three others measured, with the same spring; the line of *Default*, the
broken wheel still counted. Each script tells how to run it.

The raw log and the `KSP.log` of the run on this page, in
[`ksp-auto-tests/wheels/fixed-tuning/features/broken-wheel/`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/broken-wheel/):
[`broken-wheel-fix.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/broken-wheel/broken-wheel-fix.txt),
[`broken-wheel-fix.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/broken-wheel/broken-wheel-fix.log.gz).
