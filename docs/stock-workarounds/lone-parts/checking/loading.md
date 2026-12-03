# Checking parts lying alone: loading the same save

Part of [No More Workarounds](../../../../README.md#stock-workarounds-squads-own-taken-out),
[Lone Part Mass](../README.md#checked): the measurements that check [its culprit](../the-culprit.md). Six parts lie
alone around a crane on the Mun, and the same save is loaded ten times on stock, then ten times with this mod.

[KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel) takes the readings, on its target.
*Highest* is how far above where the load put it the part went once physics started; *Moved*, where it came to rest,
from there. A part that pops out of the ground reads its pop in *Highest*; a part that only drops onto the ground
reads 0. The instrument keeps both for every craft loaded around, so each part can be set as target once they have
all come to rest. Its page has its method.

This fix is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so every run on this page is played in an install that has it: KSP 1.12.5 with Harmony, ModuleManager,
KSP Community Fixes 1.41.1, the instrument, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer),
which plays the protocols — and this mod, or not. The game is played in French: the parts are named in French in the
window.

![Récas on the Mun next to the crane, the parts lying alone around them](../imgs/checking/loading/scene.jpg)

*The second save below, on stock, once every part has come to rest: the crane on the left, Récas Kerman in the
middle, the batteries, the solar panels and the strut on the right; the wheels came to rest further off, one at the
top right.*

## The saves

Three saves, each made from the one before, which this chapter tells how to make again.

### The crane

[`lone-parts-loading.sfs.zip`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/loading/lone-parts-loading.sfs.zip),
saved on stock: Récas Kerman on EVA on the Mun, next to a crane. On the crane, two TR-2L rover wheels, two Z-400
batteries and SP-W 3x2 solar panels; in Récas's inventory, a cubic octagonal strut.

### The parts set down, on stock

From the first save, on stock, Récas sets the six parts down around him in EVA construction, each a craft of a
single part: the strut out of the inventory, then the batteries, the solar panels and the wheels, taken off the
crane. Each wheel lies still for about 3 seconds, then is thrown into the air: that is the culprit, which
[a wheel dropped in EVA construction](wheel-drop.md) measures. Once every part lies still, the game is saved:
[`lone-parts-loading-set-down.sfs.zip`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/loading/lone-parts-loading-set-down.sfs.zip).
How high each part went above where it was set down, and how each wheel came to rest:

|  | wheel 1 | wheel 2 | battery 1 | battery 2 | solar panels | strut |
|---|---|---|---|---|---|---|
| Highest (mm) | +2,396.8 | +5,193.8 | +0.0 | +0.0 | +0.0 | +0.0 |
| at rest | on its tyre | on its tyre | — | — | — | — |

The wheels came down 27 and 32 m from Récas, standing on their tyre.

### Saved again with this mod

The second save loaded with this mod as installed, every part left to come to rest, then saved again:
[`lone-parts-loading-save-again.sfs.zip`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/loading/lone-parts-loading-save-again.sfs.zip).
The ground of this mod comes back at another height than stock's, and the parts settle on it:

|  | wheel 1 | wheel 2 | battery 1 | battery 2 | solar panels | strut |
|---|---|---|---|---|---|---|
| Highest (mm) | +0.0 | +0.0 | +0.9 | +1.2 | +0.0 | +0.0 |
| Moved (mm) | -91.2 | -88.8 | -0.8 | -1.0 | -1.8 | -1.7 |
| at rest | off its tyre | off its tyre | — | — | — | — |

No wheel is thrown. Each ends about 90 mm lower, on its bracket, its tyre off the ground: with this mod, the
colliders a wheel's suspension carries stay where the suspension is at its highest
([Suspension Colliders](../../../wheels/suspension-colliders/README.md)), and the bracket no longer holds the wheel
up. A wheel lying alone in a save made without this mod drops that way once, at the first load.

## The protocol

Unzip the save of the install into the folder of a sandbox game and load it, then, by hand, ten times:

1. load the save, and wait until every part lying alone lies still, 15 seconds at least;
2. set each part as target in turn and *Record*, and look whether each wheel stands on its tyre;
3. clear the table before the next load.

| Install | The save |
|---|---|
| **on stock**: without this mod | `lone-parts-loading-set-down`, made on stock |
| **this mod as installed** | `lone-parts-loading-save-again`, made with it |

The two installs do not load the same save: their numbers are not to be compared with each other.

## On stock

*Highest*, in millimetres:

| load | wheel 1 | wheel 2 | battery 1 | battery 2 | solar panels | strut |
|---|---|---|---|---|---|---|
| 1 | +1,369.1 | +2,770.5 | +30.8 | +102.1 | +43.6 | +58.6 |
| 2 | +4,509.3 | +2,541.9 | +0.0 | +1.4 | +0.0 | +0.0 |
| 3 | +3,764.4 | +1,293.8 | +25.7 | +47.5 | +36.6 | +52.0 |
| 4 | +2,342.9 | +1,567.7 | +15.7 | +36.2 | +28.6 | +39.1 |
| 5 | +1,190.1 | +1,905.9 | +1.3 | +17.5 | +15.6 | +16.2 |
| 6 | +1,319.7 | +1,315.2 | +11.6 | +31.3 | +23.6 | +29.9 |
| 7 | +1,887.7 | +1,619.6 | +0.0 | +0.0 | +0.0 | +0.0 |
| 8 | +1,875.5 | +1,753.8 | +21.0 | +41.5 | +31.2 | +44.0 |
| 9 | +1,612.6 | +2,193.1 | +8.6 | +30.7 | +26.5 | +29.5 |
| 10 | +3,343.4 | +5,903.0 | +0.3 | +9.4 | +8.5 | +9.7 |

*Moved*, in millimetres:

| load | wheel 1 | wheel 2 | battery 1 | battery 2 | solar panels | strut |
|---|---|---|---|---|---|---|
| 1 | -95.9 | -989.0 | +25.7 | +42.3 | +43.6 | +43.5 |
| 2 | +51.3 | -1,343.6 | -17.1 | -1.7 | -2.3 | -0.9 |
| 3 | +137.8 | -57.1 | +22.0 | +36.9 | +36.6 | +39.4 |
| 4 | +112.4 | -34.8 | +14.3 | +29.3 | +28.6 | +31.1 |
| 5 | -33.4 | -19.7 | -0.9 | +15.6 | +15.6 | +14.6 |
| 6 | -48.4 | +22.4 | +10.9 | +25.9 | +23.6 | +24.9 |
| 7 | -93.8 | -87.2 | -27.6 | -11.9 | -12.7 | -12.3 |
| 8 | -34.9 | -26.6 | +18.5 | +33.0 | +31.2 | +34.4 |
| 9 | -554.9 | +32.2 | +8.4 | +25.5 | +26.5 | +24.5 |
| 10 | -324.5 | -1,011.9 | -6.3 | +8.9 | +7.9 | +9.2 |

The wheels are thrown at every load, by 1.2 to 5.9 m, and come down on their tyre. The ground comes back at another
height at every load, and the other parts start inside it: they pop out of it at every load but one, by up to
102 mm. The crane sways on its own wheels too, long after the parts lie
still; this protocol does not measure it.

## This mod as installed

*Highest*, in millimetres:

| load | wheel 1 | wheel 2 | battery 1 | battery 2 | solar panels | strut |
|---|---|---|---|---|---|---|
| 1 | +0.1 | +0.4 | +1.6 | +2.1 | +0.0 | +0.0 |
| 2 | +0.1 | +0.1 | +1.6 | +2.1 | +0.0 | +0.0 |
| 3 | +0.0 | +0.0 | +1.2 | +1.8 | +0.0 | +0.0 |
| 4 | +0.1 | +0.0 | +1.2 | +1.8 | +0.0 | +0.0 |
| 5 | +0.1 | +0.2 | +1.6 | +2.1 | +0.0 | +0.0 |
| 6 | +0.0 | +0.0 | +1.6 | +2.1 | +0.0 | +0.0 |
| 7 | +0.1 | +0.1 | +1.2 | +1.8 | +0.1 | +0.0 |
| 8 | +0.2 | +0.0 | +1.2 | +1.8 | +0.0 | +0.0 |
| 9 | +0.0 | +0.0 | +1.2 | +1.8 | +0.0 | +0.1 |
| 10 | +0.1 | +0.8 | +1.6 | +2.1 | +0.0 | +0.0 |

*Moved*, in millimetres:

| load | wheel 1 | wheel 2 | battery 1 | battery 2 | solar panels | strut |
|---|---|---|---|---|---|---|
| 1 | +0.1 | +0.4 | +0.6 | -0.0 | +0.0 | -0.0 |
| 2 | +0.1 | +0.1 | -0.0 | +0.5 | +0.0 | -0.0 |
| 3 | +0.0 | -0.0 | +0.6 | -0.0 | -0.0 | -0.1 |
| 4 | +0.0 | +0.0 | -0.0 | +0.5 | -0.0 | -0.1 |
| 5 | +0.0 | +0.2 | +0.6 | -0.0 | -0.0 | -0.0 |
| 6 | +0.0 | +0.0 | -0.0 | +0.5 | +0.0 | -0.1 |
| 7 | +0.1 | +0.1 | +1.0 | +0.5 | +0.0 | -0.1 |
| 8 | +0.1 | -0.0 | +1.0 | +0.5 | +0.0 | -0.0 |
| 9 | -0.0 | -0.0 | +1.0 | +0.5 | -0.0 | +0.0 |
| 10 | +0.1 | +0.8 | +0.6 | +0.0 | +0.0 | -0.0 |

No part is thrown, and every part reads about the same at every load: the wheels go up 0.8 mm at most, the batteries
1.2 to 2.1 mm, the solar panels and the strut 0.1 mm at most, and each part ends within a millimetre of where it
starts. Its `KSP.log` has `[NMW/Terrain] Terrain fix installed` and `[NMW/LonePartMass] Lone part mass fix
installed`.

## What the measurements say

- **On stock, a wheel lying alone is thrown at every load.** For 3 seconds, stock makes the part weigh 20 t on the Mun;
  its suspension is set for that weight, and throws the wheel once the part's own mass comes back.
- **With this mod, nothing moves.** The ground comes back where it was, so the parts start where they were; the
  wheels keep their own mass, so nothing presses their suspension.
- **A wheel saved without this mod drops once, onto its bracket.** Saved again, it stays where it is.

## Played by a script

The saves and the protocol are played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the
command line of [CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the
environment variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean
stock install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/stock-workarounds/lone-parts/automation/`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `lone-parts`, the crane, and the two saves made from it, each checked before the next | `_setup` | `python setup.py` |
| The install, on stock or with this mod | `loading` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `loading` | `python run.py --install stock --log loads-stock.log.gz > loads-stock.txt` |

`run.py` prints a raw log: one section per load, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables of this page, and `validate.py --install stock` (or `fix`) checks what this
page says of them, one PASS or FAIL per claim. The saves `setup.py` makes are not those of this page: where each part
lands is drawn anew at each run, and the checks allow for it. Each script tells how to run it.

The raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/stock-workarounds/lone-parts/checking/loading/`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/loading/):

- the parts set down: [`set-down.txt`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/loading/set-down.txt),
  [`set-down.log.gz`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/loading/set-down.log.gz);
- saved again: [`save-again.txt`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/loading/save-again.txt),
  [`save-again.log.gz`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/loading/save-again.log.gz);
- on stock: [`loads-stock.txt`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/loading/loads-stock.txt),
  [`loads-stock.log.gz`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/loading/loads-stock.log.gz);
- this mod as installed: [`loads-fix.txt`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/loading/loads-fix.txt),
  [`loads-fix.log.gz`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/loading/loads-fix.log.gz).
