# Features: a truck whose load is moved

Part of [No More Workarounds](../../../../README.md#wheels), [Fixed Tuning](../README.md#features): what only *Level on
the ground* puts right: a load off centre, which tilts a truck that weighs no more than before.

A *Features* page checks what this mod adds to the game. Stock has nothing of it to compare with: it is played with
this mod only, as installed, in KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1 and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Its scripts guard what
it shows against a regression, a new version of KSP or of this mod.

## The protocol

`Ore Truck`, made for this page: a truck of 7.4 t on four RoveMax M1 wheels, a cabin at the front, and on its deck two
Small Holding Tanks, one behind the cabin, one at the rear, each half full of ore, 1.5 t.
[`fixed-tuning-moved-load.craft`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/moved-load/fixed-tuning-moved-load.craft):
copy it into `Ships/VAB` of a sandbox game.

1. Launch it, set its brakes, and put it down on the grass south of the runway, at 0.2° S, 74.62° W (*Set Position*, in
   the debug menu): the ground is flat there, its slope reads 0.
2. Move all the ore to the rear tank (right click on both, *In* on the rear one).
3. In the Suspensions window, press *Manual*, then *Current*.
4. Press *Level on the ground*, and wait until it is over.
5. Move all the ore to the front tank.
6. Press *Level on the ground* again.

At each step, once the truck is still, read its navball and how far the three panels of its deck are from the
horizontal.

## What it shows

| | ore, front and rear | the deck tilts by | front wheels | rear wheels | front springs | rear springs |
|---|---|---|---|---|---|---|
| as launched, in automatic | 1.5 t, 1.5 t | 0.1° | 33 % | 32 to 33 % | 314 kN/m | 314 kN/m |
| the ore at the rear | 0, 3 t | 1.7°, nose up | 20 % | 46 % | 314 kN/m | 314 kN/m |
| set with *Current* | 0, 3 t | 1.7°, nose up | 20 % | 45 % | 316 kN/m | 316 kN/m |
| levelled | 0, 3 t | 0.2° | 35 to 36 % | 32 to 33 % | 141 to 144 kN/m | 480 to 491 kN/m |
| the ore at the front | 3 t, 0 | 5.4°, nose down | 94 to 95 % | 15 % | 141 to 144 kN/m | 480 to 491 kN/m |
| levelled again | 3 t, 0 | 0.0° | 33 % | 33 to 34 % | 475 to 492 kN/m | 142 to 146 kN/m |

The wheels' columns are the compression, in % of their travel. The three panels of the deck read the same tilt, and the
navball too.

**Automatic and *Current* cannot see where the load is**: they share the mass equally among the wheels. Moving the ore
does not change the mass, so *Current* gives the springs automatic gave, and the deck stays tilted. **Level on the ground
measures what each wheel carries**: it gives the rear wheels springs more than three times as stiff as the front ones,
and the deck is level again.

**It holds for the load it measured, no other**: with the ore moved to the front, the springs left for a load at the
rear tilt the truck three times more than those of automatic did, and its front wheels are nearly on their end-stops.
Level a truck whose load stays where it is; after moving the load, level it again, or go back to *Auto*.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/wheels/fixed-tuning/automation/`](../../../../ksp-auto-tests/wheels/fixed-tuning/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `fixed-tuning`, the craft put into its `Ships/VAB` | `_setup` | `python setup.py --step 1` |
| The install, with this mod | `moved-load` | `python setup.py --install fix` |
| The protocol | `moved-load` | `python run.py --install fix --log moved-load-fix.log.gz > moved-load-fix.txt` |

`run.py` prints a raw log: a section per scene, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables the figures above come from, and `validate.py --install fix` checks what this
page says of them, one PASS or FAIL per claim: this mod running, no part exploded; the ground flat; the deck level with
the ore shared, tilted nose up once it is at the rear, no spring changed, and still with *Current*; level once levelled;
tilted nose down once the ore is at the front; level once levelled again; every wheel then between 20 and 60 % of its
travel. Each script tells how to run it.

The raw log and the `KSP.log` of the run on this page, in
[`ksp-auto-tests/wheels/fixed-tuning/features/moved-load/`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/moved-load/):
[`moved-load-fix.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/moved-load/moved-load-fix.txt),
[`moved-load-fix.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/moved-load/moved-load-fix.log.gz).
