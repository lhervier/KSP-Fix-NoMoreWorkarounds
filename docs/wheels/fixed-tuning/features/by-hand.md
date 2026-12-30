# Features: a spring set in the part's window

Part of [No More Workarounds](../../../../README.md#wheels), [Fixed Tuning](../README.md#features): one wheel's spring typed in its part's window: the window marks it set by hand.

A *Features* page checks what this mod adds to the game. Stock has nothing of it to compare with: it is played with
this mod only, as installed, in KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1 and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Its scripts guard what
it shows against a regression, a new version of KSP or of this mod.

## The protocol

`SuspensionBounce Light Rover`, a rover of a quarter of a ton on four RoveMax S2 wheels at rest on Eve, its wheels in
two symmetry pairs; its springs at 29.5 kN/m, which sink it to a third of their travel there. It is the save of
[Checking the culprit: a light rover on Eve](../../damper-bounce/checking/light-rover.md), made again with this mod,
[`fixed-tuning-light-rover-eve-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/fixed-tuning/saved-again/fixed-tuning-light-rover-eve-save-again.sfs.zip):
unzip it into the folder of a sandbox game and load it from that game.

1. Load the save.
2. Open the part's window of one wheel (right click, or the gear of its cell in the Suspensions window), click
   *Suspension: Default* to put it in manual, and type 40 in its *Spring*.

## What it shows

| wheel | spring | set |
|---|---|---|
| the wheel set | 39.9 kN/m (the slider's step) | by hand |
| its symmetry counterpart | 39.9 kN/m | by hand |
| the two wheels of the other pair | 29.5 kN/m | on the default setting |

**The part's window sets the wheel and its symmetry counterpart, as the game's windows do, and the Suspensions window
marks both set by hand**: its piece shows *BY HAND*. The other pair is left as it was.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/wheels/fixed-tuning/automation/`](../../../../ksp-auto-tests/wheels/fixed-tuning/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `fixed-tuning`, and the saves made without this mod put into it | `_setup` | `python setup.py --step 1` |
| The rover's save saved again with this mod | `_setup` | `python setup.py --step 2` |
| The install, with this mod | `by-hand` | `python setup.py --install fix` |
| The protocol | `by-hand` | `python run.py --install fix --log by-hand-fix.log.gz > by-hand-fix.txt` |

`run.py` prints a raw log: a section per scene, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables of this page, and `validate.py --install fix` checks what this page says of
them, one PASS or FAIL per claim: this mod running; as saved, not by hand; the wheel set and its counterpart at 40 kN/m (within 0.5) and set by hand; the other pair left at 29.5 kN/m, not by hand; *BY HAND* shown. Each script tells how to run it.

The raw log and the `KSP.log` of the run on this page, in
[`ksp-auto-tests/wheels/fixed-tuning/features/by-hand/`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/by-hand/):
[`by-hand-fix.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/by-hand/by-hand-fix.txt),
[`by-hand-fix.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/by-hand/by-hand-fix.log.gz).
