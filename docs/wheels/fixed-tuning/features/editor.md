# Features: the default setting in the hangar

Part of [No More Workarounds](../../../../README.md#wheels), [Fixed Tuning](../README.md#features): a lander on four
tanks with a leg each, in the VAB: what each leg is set for, one tank said apart, one leg set by hand, the craft
saved, loaded again and launched.

A *Features* page checks what this mod adds to the game. Stock has nothing of it to compare with: it is played with
this mod only, as installed, in KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1 and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Its scripts guard what
it shows against a regression, a new version of KSP or of this mod.

## The protocol

The *Two-Stage Lander*, a craft that comes with the game: an ascent stage of 3.4 t halfway between empty and full, its
crew of two aboard, without a leg, and around it four tanks of 1.3 t, each on a radial decoupler, with one LT-2
landing leg each.

1. In the VAB, open *Two-Stage Lander*, and the *Suspensions* window.
2. On the first tank, say it is *apart* from what the decoupler holds.
3. Put the second in *Manual*: *Gravity of* the Mun, a damping ratio of 0.4, the spring at 77 kN/m.
4. Save the craft, and open it again.
5. Launch it onto the launch pad.

## What it shows

The mass each leg is set for, its spring, and how:

| | leg 1 | leg 2 | legs 3 and 4 |
|---|---|---|---|
| as it opens | 2.18 t, 95.5 kN/m, *Default* | 2.18 t, 95.5 kN/m, *Default* | 2.18 t, 95.5 kN/m, *Default* |
| leg 1 apart | 1.33 t, 47.8 kN/m, *Default* | 2.95 t, 132.9 kN/m, *Default* | 1.50 t and 2.93 t, 57.9 and 132.0 kN/m, *Default* |
| leg 2 set by hand | 1.33 t, *Default* | 77 kN/m, *Manual*, the Mun, 0.4 | as before |
| saved, opened again | the same | the same | the same |
| launched | the same | the same | the same |

**Each leg is set for its tank and a quarter of the ascent stage**, which has no leg and which the four tanks carry
together. Nobody had to do anything. **One tank said apart, the three others are set for the rest, balanced about its
centre of mass**: leg 3, facing the tank left out, has nothing opposite to balance, and is set for little more than its
own tank; legs 2 and 4, on either side, carry the ascent stage. The choice changes the setting, not the load: here it
is the player's mistake, for on the launch pad the ascent stage still bears on the four legs. The first sinks to 53 % of
its travel, deeper than the two others in *Default*, 44 and 37 %. A leg set by the player is left alone, and **what the player said and
set goes with the craft file**, and with the launch.

**In *Default*, the window says what each piece is set for**, under its choice of mode:

| | the line of *Default* |
|---|---|
| leg 1, as it opens | *Set for 2.2 t (halfway between empty and full), 2.9 t now, gravity of Kerbin* |
| leg 1, apart | *Set for 1.3 t (halfway between empty and full), 1.8 t now, gravity of Kerbin* |
| leg 2, set by hand | none: *Manual* shows the spring, the masses and the body instead |

Its tanks full, a leg bears 1.3 times the mass it is set for, and sinks to 40 % of its travel where the window's target
is 33 %: the line tells why.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/wheels/fixed-tuning/automation/`](../../../../ksp-auto-tests/wheels/fixed-tuning/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `fixed-tuning`, nothing else: the craft comes with the game | `_setup` | `python setup.py --step 1` |
| The install, with this mod | `editor` | `python setup.py --install fix` |
| The protocol | `editor` | `python run.py --install fix --log editor-fix.log.gz > editor-fix.txt` |

`run.py` prints a raw log: a section per scene, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables the figures above come from, and `validate.py --install fix` checks what this
page says of them, one PASS or FAIL per claim: this mod running, no part exploded; each leg set for a quarter of the
lander; leg 1 apart, set for its own tank, the others for the rest, balanced; leg 2 as the player set it; all of it
found again in the craft opened again, and launched; the line of *Default*, its masses and its body, and none in *Manual*. Each script tells how to run it.

The raw log and the `KSP.log` of the run on this page, in
[`ksp-auto-tests/wheels/fixed-tuning/features/editor/`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/editor/):
[`editor-fix.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/editor/editor-fix.txt),
[`editor-fix.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/editor/editor-fix.log.gz).
