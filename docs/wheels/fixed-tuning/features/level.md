# Features: level on the ground

Part of [No More Workarounds](../../../../README.md#wheels), [Fixed Tuning](../README.md#features): a rover's springs set far off, then levelled on the ground from the Suspensions window.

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
2. In the Suspensions window (the button with a spring on the toolbar), move the rover's *Spring* slider to 180 kN/m:
   six times too stiff. Wait for the warning.
3. Press *Level on the ground*, and wait until it is over.

## What it shows

| | too stiff | levelled |
|---|---|---|
| springs | 180 kN/m | 28.8 to 30.1 kN/m |
| compression of the four wheels | 12.9 to 13.1 % | 32.9 to 33.0 % |
| warning: wheels too stiff | 4 | 0 |
| toolbar icon | marked | back to normal |
| buttons lit | none | *Level on the ground* |
| the window's spring | one value | *mixed*: each wheel has its own |

**The levelling brings every wheel back to a third of its travel in 3 passes**, each with a spring of its own for the
load it carries: the window then shows *mixed* springs, *Level* lit, *Full* and *Dry* out. The levelling aims at a
rover parallel to the ground, which slopes by 2.6° there: the foot of the window says so. This rover's wheels are all mounted at the
same height, so parallel to the ground means the same compression for all. **The warning goes** with what caused it,
and the toolbar icon comes back to normal.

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
| The install, with this mod | `level` | `python setup.py --install fix` |
| The protocol | `level` | `python run.py --install fix --log level-fix.log.gz > level-fix.txt` |

`run.py` prints a raw log: a section per scene, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables of this page, and `validate.py --install fix` checks what this page says of
them, one PASS or FAIL per claim: this mod running; too stiff, the warning naming the 4 wheels and the icon marked; the levelling over, levelled; every wheel at 33 % within 3, set by the levelling; *Level* lit, *Full* and *Dry* out; the warning gone and the icon back. Each script tells how to run it.

The raw log and the `KSP.log` of the run on this page, in
[`ksp-auto-tests/wheels/fixed-tuning/features/level/`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/level/):
[`level-fix.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/level/level-fix.txt),
[`level-fix.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/level/level-fix.log.gz).
