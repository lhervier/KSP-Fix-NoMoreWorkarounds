# Features: a truck whose load is moved

Part of [No More Workarounds](../../../../README.md#wheels), [Fixed Tuning](../README.md#features): a load
moved to one end of a truck, which tilts though it weighs no more than before: *Current* puts it right, and *Level on the
ground*, which measures instead of working out, finds the same springs.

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
| as launched, on the default setting | 1.5 t, 1.5 t | 0.1° | 33 % | 33 % | 317 kN/m | 312 kN/m |
| the ore at the rear | 0, 3 t | 1.7°, nose up | 20 % | 46 % | 317 kN/m | 312 kN/m |
| set with *Current* | 0, 3 t | 0.0° | 33 % | 33 % | 156 kN/m | 475 kN/m |
| levelled | 0, 3 t | 0.0° | 33 % | 33 % | 156 kN/m | 475 kN/m |
| the ore at the front | 3 t, 0 | 4.8°, nose down | 86 % | 15 % | 156 kN/m | 475 kN/m |
| levelled again | 3 t, 0 | 0.2° | 32 to 33 % | 30 to 31 % | 485 to 503 kN/m | 161 to 167 kN/m |

The wheels' columns are the compression, in % of their travel. The three panels of the deck read the same tilt, and the
navball too.

**The default setting does not see the ore move**: it sets the truck once, each tank counted half full, and changes nothing after.
**One click on *Current* levels the deck**: it shares the mass the truck has now by its centre of mass, and gives the
rear wheels springs three times as stiff as the front ones. **Level on the ground finds nothing to change**: it measures
what each wheel carries, and that is what *Current* had worked out.

**A setting holds for the load it was made for, no other**: with the ore moved to the front, the springs left for a load
at the rear tilt the truck nearly three times more than the default ones did, and its front wheels are close to
their end-stops. After moving the load, press *Current* or *Level on the ground* again, or go back to *Default*.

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
the ore shared, tilted nose up once it is at the rear, no spring changed; level with *Current*, every wheel near the
target; level once levelled; tilted nose down once the ore is at the front; level once levelled again; every wheel then between 20 and 60 % of its
travel. Each script tells how to run it.

The raw log and the `KSP.log` of the run on this page, in
[`ksp-auto-tests/wheels/fixed-tuning/features/moved-load/`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/moved-load/):
[`moved-load-fix.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/moved-load/moved-load-fix.txt),
[`moved-load-fix.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/moved-load/moved-load-fix.log.gz).
