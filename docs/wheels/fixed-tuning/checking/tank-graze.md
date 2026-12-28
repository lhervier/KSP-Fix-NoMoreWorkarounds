# Checking the culprit: a landing leg swung against a fuel tank

Part of [No More Workarounds](../../../../README.md#wheels), [Fixed Tuning](../README.md#checking-the-culprit):
[a damper too strong for a light vessel](../a-damper-too-strong-for-a-light-vessel.md), against the side of another
vessel: a light probe swings a landing leg on a rotation servo against a fuel tank, ten times in a row, on stock and
with this mod as installed.

<img src="../imgs/culprit3-modded.gif" alt="A landing leg swung against a fuel tank, with this mod" width="50%">

*With this mod (filmed with an earlier build): the same save as the GIF on stock in
[A damper too strong for a light vessel](../a-damper-too-strong-for-a-light-vessel.md).*

A part placed alone that rolls against a lander can be pushed off, but only by chance. This setup makes it every
time. It needs the rotation servos of Breaking Ground.

The probe and its leg are read at every other physics step through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): its speed over the ground, as the navball shows
it, its vertical speed, its parts, and whether the leg touches. `KSP.log` is read for the parts that explode.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with Breaking Ground, Harmony,
ModuleManager, KSP Community Fixes 1.41.1 and KSP-Util-MCPServer, which plays the protocol. Two installs: *on stock*,
without this mod; *with this mod*, as installed.

## The protocol

Two vessels on the runway, docked together by a pair of Clamp-O-Tron Jr. docking ports:

- `SuspensionBounceCulprit3`: an FL-T400 tank standing upright, with a probe core;
- `SuspensionBounceCulprit3 Probe`, about 400 kg, 7 parts: a probe core, batteries and an F-12 rotation servo, with
  an LT-2 landing leg fixed on the servo, lying horizontal, its foot a little away from the FL-T400.

The leg's suspension is left as it comes: with this mod, in automatic, which sets it as the save loads for the mass of
the probe alone, not of the tank docked to it ([Automatic or manual](../README.md#automatic-or-manual)); on stock, set by
the game.

1. Load the save.
2. Right-click the docking port that offers *Undock*, and undock; then switch to `SuspensionBounceCulprit3 Probe`
   (`]`).
3. Right-click the F-12 servo and set its target angle to 179 (not 180: the slider makes it -179.99, and the servo
   turns the other way): the servo swings the leg until its foot meets the side of the FL-T400, almost parallel to it.
4. Watch the probe for 8 s from the servo set.

The vessel is not thrown at every trial: the protocol is played ten times in a row, the save loaded before each.

The save made without this mod,
[`fixed-tuning-tank-graze.sfs.zip`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/tank-graze/fixed-tuning-tank-graze.sfs.zip),
is the save both installs load, as it is: the game docks the two vessels again as it loads, and a save made again
would hold one vessel where this one holds two. Unzip it into the folder of a sandbox game and load it from that game.

## The probe, ten trials

| | on stock | with this mod |
|---|---|---|
| broke apart | 7 of 10 | 0 of 10 |
| top speed over the ground: median | 10.4 m/s | 2.5 m/s |
| top speed over the ground: lowest to highest | 2.9 to 13.9 m/s | 2.4 to 3.3 m/s |
| `KSP.log`: `Exploded!!` | 15 | none |

## What the measurements say

**On stock, the light vessel is thrown sideways the moment the foot touches**, much harder than the swing of the leg
can explain, and breaks apart in seven trials out of ten.

**With this mod, it is pushed aside and comes to rest, undamaged**, in every trial. It is not perfect: the suspension
still takes the side of the tank for ground, and compresses against it where a real leg would just knock against the
tank. Its ray, nearly parallel to the curved side, can meet it already deep inside from one step to the next: the
suspension reads a very fast compression that the leg does not make, and its damper pushes back against it. The vessel
still gets a kick whenever the foot meets the tank, but no longer one that breaks it apart. The ground, broad and
smooth, does not do this.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/wheels/fixed-tuning/automation/`](../../../../ksp-auto-tests/wheels/fixed-tuning/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `fixed-tuning`, and the saves made without this mod put into it | `_setup` | `python setup.py --step 1` |
| The install: on stock, or with this mod | `tank-graze` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `tank-graze` | `python run.py --install stock --log tank-graze-stock.log.gz > tank-graze-stock.txt` |

`run.py` prints a raw log: a section per scene, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the table of this page, and `validate.py --install stock` (or `fix`) checks what this page
says of it, one PASS or FAIL per claim: on both installs, ten trials played, the save loaded before each, the probe
read for 8 s each time and moved by the swing in each; with this mod, this mod running and setting the suspension never
set, the probe never broken, never over 5 m/s. Nothing is claimed of how often it breaks on stock: not at every trial.
Each script tells how to run it.

The raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/wheels/fixed-tuning/checking/tank-graze/`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/tank-graze/):

- on stock: [`tank-graze-stock.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/tank-graze/tank-graze-stock.txt),
  [`tank-graze-stock.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/tank-graze/tank-graze-stock.log.gz);
- with this mod: [`tank-graze-fix.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/tank-graze/tank-graze-fix.txt),
  [`tank-graze-fix.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/tank-graze/tank-graze-fix.log.gz).
