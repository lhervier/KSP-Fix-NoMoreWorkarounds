# Features: a tall lander with its tanks full

Part of [No More Workarounds](../../../../README.md#wheels), [Fixed Tuning](../README.md#features): what a setting
that no longer follows the load costs: a tall and narrow lander, its tanks full, leans; *Full* stands it up again.

A *Features* page checks what this mod adds to the game. Stock has nothing of it to compare with: it is played with
this mod only, as installed, in KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1 and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Its scripts guard what
it shows against a regression, a new version of KSP or of this mod.

## The protocol

`Tall Lander`, made for this page: a Mk2 lander can and a small tank, on a decoupler, over a long tank on four LT-2
legs close to each other. Its long tank full or nearly empty, it stands on open ground west of the space centre,
nearly flat.
[`fixed-tuning-tall-lander.craft`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/tall-lander/fixed-tuning-tall-lander.craft):
copy it into `Ships/VAB` of a sandbox game.

1. Launch it, and put it down upright on the ground at 0.2027° S, 75.4473° W (*Set Position*, in the debug menu).
2. Read how far it leans from the vertical once it stands: its tanks full, on the default setting; its tanks full, set with
   *Full*; its tanks full, with the game's springs (this mod's Fixed Tuning switched off by the script); then, its
   long tank down to 5 % of its fuel, on the default setting, and with the game's springs.

## What it shows

| | mass | set for | it leans by |
|---|---|---|---|
| tanks full, on the default setting | 7.6 t | 5.0 t | 12.0° |
| tanks full, set with *Full* | 7.6 t | 7.6 t | 4.4° |
| tanks full, the game's springs | 7.6 t | | 3.1° |
| 5 % of its fuel, on the default setting | 3.8 t | 5.0 t | 4.0° |
| 5 % of its fuel, the game's springs | 3.8 t | | 3.7° |

**With its tanks full, on the default setting, this lander leans**: its legs are set for the mass halfway between empty
and full, the legs on the low side sink deeper, and the higher the vessel, the more its weight goes over to them. The
game's springs, which follow the load, hold it closer to the vertical. **Nearly empty, as it lands, it stands as with
the game's springs.**

That is what this fix chose: a spring that does not follow the load. An ordinary vessel sinks a little lower when
full, no more; a tall and narrow one that stands with its tanks full is worth a click, **and *Full* stands it up
again**.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/wheels/fixed-tuning/automation/`](../../../../ksp-auto-tests/wheels/fixed-tuning/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `fixed-tuning`, the craft put into its `Ships/VAB` | `_setup` | `python setup.py --step 1` |
| The install, with this mod | `tall-lander` | `python setup.py --install fix` |
| The protocol | `tall-lander` | `python run.py --install fix --log tall-lander-fix.log.gz > tall-lander-fix.txt` |

`run.py` prints a raw log: a section per scene, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables the figures above come from, and `validate.py --install fix` checks what this
page says of them, one PASS or FAIL per claim: this mod running, no part exploded; standing in the five states; full,
on the default setting, leaning more than with the game's springs; set for *Full*, or nearly empty, within 3° of the game's
springs; set for the mean mass on the default setting, for the full mass with *Full*. Each script tells how to run it.

The raw log and the `KSP.log` of the run on this page, in
[`ksp-auto-tests/wheels/fixed-tuning/features/tall-lander/`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/tall-lander/):
[`tall-lander-fix.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/tall-lander/tall-lander-fix.txt),
[`tall-lander-fix.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/tall-lander/tall-lander-fix.log.gz).
