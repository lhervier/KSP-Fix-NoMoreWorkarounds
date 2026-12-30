# Features: default and manual

Part of [No More Workarounds](../../../../README.md#wheels), [Fixed Tuning](../README.md#features): a rover put in
manual and back, in its part's window and by the levelling, and the body of a rover in manual.

A *Features* page checks what this mod adds to the game. Stock has nothing of it to compare with: it is played with
this mod only, as installed, in KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1 and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Its scripts guard what
it shows against a regression, a new version of KSP or of this mod.

## The protocol

`SuspensionBounce Light Rover`, a rover of a quarter of a ton on four RoveMax S2 wheels at rest on Eve, its wheels in
two symmetry pairs. It is the save of [Checking the culprit: a light rover on Eve](../../damper-bounce/checking/light-rover.md), made
again with this mod,
[`fixed-tuning-light-rover-eve-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/fixed-tuning/saved-again/fixed-tuning-light-rover-eve-save-again.sfs.zip):
unzip it into the folder of a sandbox game and load it from that game.

1. Load the save. In the window of a wheel, click *Suspension: Default*, then *Suspension: Manual*.
2. In the Suspensions window, press *Manual*, then *Level on the ground*, which only *Manual* shows, and wait until it
   is over; then *Default*.
3. Press *Manual*, and put the rover in orbit of the Mun (*Set Orbit*, in the debug menu).
4. Choose *Gravity of* Duna, and put the rover in orbit of Kerbin; then press *Default*.

## What it shows

| | mode | *Gravity of* | springs |
|---|---|---|---|
| on Eve, as it loads | *Default* | Eve | 29.5 kN/m |
| a wheel put in manual | two wheels in manual, two on the default setting | Eve | 29.5 kN/m |
| and back on the default setting | *Default* | Eve | 29.5 kN/m |
| levelled | *Manual* | Eve | 29.5 kN/m, in one pass |
| back to *Default* | *Default* | Eve | 29.5 kN/m |
| *Manual*, then around the Mun | *Manual* | the Mun | 29.5 kN/m |
| Duna chosen, then around Kerbin | *Manual* | Duna | 29.5 kN/m |
| back to *Default*, around Kerbin | *Default* | Kerbin | 17.3 kN/m |

**Going manual changes no spring**: the player starts from what the default setting gave. The part's window then shows *Spring*
and *Damping ratio*, which the default setting hides, and its button sets the wheel and its symmetry counterpart, not the other
pair. **The levelling leaves the piece in manual**, so that the default setting does not undo it, and *Default* gives the default
springs back.

**In manual, the body follows the vessel, the springs do not**: at the Mun, the window predicts for the Mun, with the
springs the player left. **A body chosen ahead stays**: Duna is still chosen at Kerbin. Back on the default setting, the rover
is set for where it is.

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
| The install, with this mod | `modes` | `python setup.py --install fix` |
| The protocol | `modes` | `python run.py --install fix --log modes-fix.log.gz > modes-fix.txt` |

`run.py` prints a raw log: a section per scene, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables the figures above come from, and `validate.py --install fix` checks what this
page says of them, one PASS or FAIL per claim: this mod running, no part exploded; the two sliders shown in the part's
window in manual only; one pair in manual, the other on the default setting, no spring changed; levelled, in
manual, its wheels between 28 and 38 % of their travel; the default springs back; in manual, the body following
to the Mun, Duna staying, the springs unchanged; on the default setting, set for Kerbin at Kerbin. Each script tells how to run
it.

The raw log and the `KSP.log` of the run on this page, in
[`ksp-auto-tests/wheels/fixed-tuning/features/modes/`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/modes/):
[`modes-fix.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/modes/modes-fix.txt),
[`modes-fix.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/modes/modes-fix.log.gz).
