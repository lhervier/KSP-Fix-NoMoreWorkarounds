# Checking parts lying alone: a wheel dropped in EVA construction

Part of [No More Workarounds](../../../../README.md#stock-workarounds-squads-own-taken-out),
[Lone Part Mass](../README.md#checked): the measurements that check [its culprit](../the-culprit.md) where a player
meets it. On the Mun, Récas Kerman takes a wheel off a crane in EVA construction and sets it down on the ground,
five times on stock, then five times with this mod.

[KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel) takes the readings, on its target, the
wheel set down. *Highest* is how far above where it was set down the wheel went; *Moved*, where it came to rest,
from there: a wheel that only falls onto the ground reads 0 in *Highest*, and its fall in *Moved*. Its page has its
method.

The install is the one of [Loading the same save](loading.md): KSP 1.12.5 with Harmony, ModuleManager, KSP Community
Fixes 1.41.1, the instrument and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays
the protocol — and this mod, or not. The game is played in French.

## The save

[`lone-parts-wheel-drop.sfs.zip`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/wheel-drop/lone-parts-wheel-drop.sfs.zip),
a copy of the first save of [Loading the same save](loading.md#the-crane), saved on stock: Récas Kerman on EVA on the Mun,
next to a crane that carries two TR-2L rover wheels. Both installs load it.

## The protocol

Unzip the save into the folder of a sandbox game, then, by hand, five times:

1. load the save;
2. open the construction panel, pick the *Place* tool, click one of the wheels on the crane, always the same, and click the
   ground beside Récas: the wheel drops there;
3. wait until the wheel lies still, 15 seconds at least, set it as target and *Record*, and look whether it stands
   on its tyre.

Once on stock, without this mod, and once with this mod as installed.

## On stock

| drop | Highest (mm) | Moved (mm) | at rest |
|---|---|---|---|
| 1 | +2,290.0 | -449.6 | on its tyre |
| 2 | +1,972.1 | -569.1 | on its tyre |
| 3 | +388.9 | -270.7 | on its tyre |
| 4 | +1,307.8 | -630.6 | on its tyre |
| 5 | +1,277.6 | -479.4 | on its tyre |

The wheel lies still for about 3 seconds, then is thrown into the air at every drop, 0.4 to 2.3 m up, and comes
down on its tyre.

## This mod as installed

| drop | Highest (mm) | Moved (mm) | at rest |
|---|---|---|---|
| 1 | +0.0 | -546.1 | off its tyre |
| 2 | +0.0 | -546.2 | off its tyre |
| 3 | +0.0 | -546.3 | off its tyre |
| 4 | +0.0 | -546.1 | off its tyre |
| 5 | +0.0 | -546.2 | off its tyre |

The wheel is never thrown: it falls the same 546 mm at every drop and stays there, on its bracket, its tyre off the
ground, as a wheel lying alone does with this mod
([Suspension Colliders](../../../wheels/suspension-colliders/README.md)). Its `KSP.log` has `[NMW/Terrain] Terrain
fix installed` and `[NMW/LonePartMass] Lone part mass fix installed`.

## What the measurements say

- **On stock, a wheel set down alone is thrown at every drop.** For 3 seconds, stock makes the part weigh 20 t on the
  Mun; its suspension is set for that weight, and throws the wheel once the part's own mass comes back.
- **With this mod, it falls and stays where it fell**, at every drop.

## Played by a script

The protocol is played by scripts, as in [Loading the same save](loading.md#played-by-a-script), which tells what
they need and what they change. In
[`ksp-auto-tests/stock-workarounds/lone-parts/automation/`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `lone-parts` and its saves, the crane among them | `_setup` | `python setup.py` (`--step 1` is enough here) |
| The install, on stock or with this mod | `wheel-drop` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `wheel-drop` | `python run.py --install stock --log drops-stock.log.gz > drops-stock.txt` |

`run.py` prints a raw log: one section per drop, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables of this page, and `validate.py --install stock` (or `fix`) checks what this
page says of them, one PASS or FAIL per claim. Each script tells how to run it.

The raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/stock-workarounds/lone-parts/checking/wheel-drop/`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/wheel-drop/):

- on stock: [`drops-stock.txt`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/wheel-drop/drops-stock.txt),
  [`drops-stock.log.gz`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/wheel-drop/drops-stock.log.gz);
- this mod as installed: [`drops-fix.txt`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/wheel-drop/drops-fix.txt),
  [`drops-fix.log.gz`](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/wheel-drop/drops-fix.log.gz).
