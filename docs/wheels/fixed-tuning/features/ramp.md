# Features: a change of spring spread over time

Part of [No More Workarounds](../../../../README.md#wheels), [Fixed Tuning](../README.md#features): a rover's springs raised twentyfold at once: the wheel takes the new spring step by step.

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
2. In the Suspensions window, move the rover's *Spring* slider from 29.5 to 600 kN/m at once.
3. Read each wheel's spring as the wheel holds it, at every physics step, from half a second before.

## What it shows

| | each of the four wheels |
|---|---|
| spring at the start, at the end | 29.5 kN/m, 600 kN/m |
| physics steps in between | 43 |
| time the change took | 0.83 s |
| largest change in one step | ×1.071 |
| broken | no |

The rover keeps its 8 parts; it jitters on springs far too stiff for it (up to 1.5 m/s), which the
[warnings](warnings.md) report.

**The spring takes over gradually**: the wheel goes from the old spring to the new one over 0.83 s, three natural
periods of its suspension (2π √(m / k), 64 kg on 29.5 kN/m), by the same factor at each step. Set at once, as before
this ramp, the same change put 600 kN/m on the wheels in one step: the rover jumped, and three of its four wheels broke.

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
| The install, with this mod | `ramp` | `python setup.py --install fix` |
| The protocol | `ramp` | `python run.py --install fix --log ramp-fix.log.gz > ramp-fix.txt` |

`run.py` prints a raw log: a section per scene, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables of this page, and `validate.py --install fix` checks what this page says of
them, one PASS or FAIL per claim: this mod running; each of the 4 wheels from 29.5 to 600 kN/m, over 20 physics steps and 0.5 s at least, never more than ×1.5 in a step, not broken; the rover's 8 parts kept. Each script tells how to run it.

The raw log and the `KSP.log` of the run on this page, in
[`ksp-auto-tests/wheels/fixed-tuning/features/ramp/`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/ramp/):
[`ramp-fix.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/ramp/ramp-fix.txt),
[`ramp-fix.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/ramp/ramp-fix.log.gz).
