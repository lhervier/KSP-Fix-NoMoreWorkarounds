# Features: who carries whom

Part of [No More Workarounds](../../../../README.md#wheels), [Fixed Tuning](../README.md#features): across a docking
port, each vessel is set for itself until the player says who carries whom: a probe docked to a tank, a crane and its
tanker.

A *Features* page checks what this mod adds to the game. Stock has nothing of it to compare with: it is played with
this mod only, as installed, in KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1 and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Its scripts guard what
it shows against a regression, a new version of KSP or of this mod.

## The protocol

Two saves of other pages. A probe of 0.4 t with one LT-2 leg, docked to a fuel tank of 1.5 t halfway between empty and
full, on the runway: the save of [a landing leg swung against a fuel tank](../../damper-bounce/checking/tank-graze.md),
[`wheels-tank-graze.sfs.zip`](../../../../ksp-auto-tests/wheels/common/tank-graze/wheels-tank-graze.sfs.zip).
A crane on six TR-2L wheels on the Mun, docked to the tanker it holds: the save of [Integration: a crane on the
Mun](../../../common/integration/mun-crane.md),
[`integration-mun-crane.sfs.zip`](../../../../ksp-auto-tests/common/integration/mun-crane/integration-mun-crane.sfs.zip).
Unzip them into the folder of a sandbox game and load them from that game.

1. Load the probe's save. In the Suspensions window, say that the probe *carries its parent*, the tank.
2. Save the game, and load it again.
3. Undock the probe.
4. Load the crane's save, and wait 20 s. Say that the crane *carries its parent*, the tanker, and wait 20 s.

## What it shows

| | set for | springs | compression |
|---|---|---|---|
| the probe, docked | 0.42 t | 14.9 kN/m | in the air |
| said to carry the tank | 1.89 t | 67.9 kN/m | in the air |
| saved, loaded again | 1.89 t | 67.9 kN/m | in the air |
| undocked | 0.42 t | 14.9 kN/m | in the air |
| the crane, loaded | 13.0 t | 115 to 129 kN/m | 54 to 81 % |
| said to carry the tanker | 70.7 t | 663 to 671 kN/m | 14 to 28 % |

**A docking port tells nothing of who stands on whom**: docked, the probe and the crane are set each for its own mass,
and a visitor that docks changes nobody's suspensions. **Once the player has said it, the default setting counts both**, and the
choice is found again in the save. **Undocking forgets it**: the probe is set for itself again.

The crane, set for itself, holds its tanker all the same, at 54 to 81 % of the travel, with no warning; said to
carry it, it stands higher, at 14 to 28 %: the default setting counts
the tanker halfway between empty and full, and it is nearly empty here.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/wheels/fixed-tuning/automation/`](../../../../ksp-auto-tests/wheels/fixed-tuning/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `fixed-tuning`, and the saves put into it | `_setup` | `python setup.py --step 1` |
| The install, with this mod | `links` | `python setup.py --install fix` |
| The protocol | `links` | `python run.py --install fix --log links-fix.log.gz > links-fix.txt` |

`run.py` prints a raw log: a section per scene, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables the figures above come from, and `validate.py --install fix` checks what this
page says of them, one PASS or FAIL per claim: this mod running, no part exploded; docked, the probe set for itself;
said to carry the tank, set for both, after a load too, and the port keeping it; undocked, set for itself again, both
ports keeping nothing; the crane set for itself, then for both, its springs over four times stiffer; its wheels
between 50 and 90 % of their travel, then between 10 and 33 %. Each script tells how to run it.

The raw log and the `KSP.log` of the run on this page, in
[`ksp-auto-tests/wheels/fixed-tuning/features/links/`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/links/):
[`links-fix.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/links/links-fix.txt),
[`links-fix.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/links/links-fix.log.gz).
