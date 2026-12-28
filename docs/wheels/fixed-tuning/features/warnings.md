# Features: the warnings in flight

Part of [No More Workarounds](../../../../README.md#wheels), [Fixed Tuning](../README.md#features): a rover standing still, its springs too stiff, then too soft, then set for its mass: the warning on screen and on the toolbar icon.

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

1. Load the save, and wait.
2. In the Suspensions window, move the rover's *Spring* slider to 180 kN/m (too stiff), and wait 16 s.
3. Move it to 5 kN/m (too soft), and wait.
4. Press *Full*: the springs are set for the rover's mass.

## What it shows

| | wheels too stiff | wheels too soft | toolbar icon | warnings on screen |
|---|---|---|---|---|
| as saved | 0 | 0 | normal | 0 |
| too stiff | 4 | 0 | marked | 1 |
| too stiff, 8 s later | 4 | 0 | marked | 1 |
| too soft (on their end-stops) | 0 | 4 | marked | 2 |
| set for its mass | 0 | 0 | normal | 2 |

The warnings on screen, in a game in French:
*Suspensions : 4 trop raides pour ce qu'elles portent. Ouvrez la fenêtre Suspensions pour les niveler.*, then
*Suspensions : 4 trop molles pour ce qu'elles portent, près ou en butée. Ouvrez la fenêtre Suspensions pour les
niveler.*

**No warning on the rover as saved. Too stiff, one warning, naming the four wheels, and the icon marked; not repeated
while nothing changes.** A new spring arms it again: too soft, a second warning. **Set for its mass, the warning goes**
and the icon comes back to normal.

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
| The install, with this mod | `warnings` | `python setup.py --install fix` |
| The protocol | `warnings` | `python run.py --install fix --log warnings-fix.log.gz > warnings-fix.txt` |

`run.py` prints a raw log: a section per scene, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables of this page, and `validate.py --install fix` checks what this page says of
them, one PASS or FAIL per claim: this mod running; as saved, no warning; too stiff, 4 wheels, one warning naming them, the icon marked; not repeated 8 s later; too soft, a second warning, the icon still marked; set for its mass, the warning gone and the icon back. Each script tells how to run it.

The raw log and the `KSP.log` of the run on this page, in
[`ksp-auto-tests/wheels/fixed-tuning/features/warnings/`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/warnings/):
[`warnings-fix.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/warnings/warnings-fix.txt),
[`warnings-fix.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/warnings/warnings-fix.log.gz).
