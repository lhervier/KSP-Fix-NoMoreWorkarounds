# Checking the culprit: a heavy rover on Eve

Part of [No More Workarounds](../../../../README.md#wheels), [Damper Bounce](../README.md#checked):
[a damper too strong for what it moves in a step](../a-damper-too-strong-for-what-it-moves.md), here a heavy rover
whose wheels hang from light trusses, loaded on Eve, on stock and with this mod as installed.

<img src="../imgs/bulldozer-stock-eve.gif" width="640" alt="On stock: the bulldozer, loaded on Eve, hops on its wheels as soon as physics starts">

*The bulldozer of this page on stock: loaded on Eve, it hops on its wheels as soon as physics starts.*

The rover is read at every other physics step through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): its horizontal speed over the ground, its
altitude, whether it touches the ground, and its parts. Its rise, in the table below, is its highest altitude less its
altitude 0.1 s after physics starts.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with Harmony, ModuleManager, KSP Community
Fixes 1.41.1 and KSP-Util-MCPServer, which plays the protocol. The bulldozer's blade is a part of
[KSP-Mod-Bulldozer](https://github.com/lhervier/KSP-Mod-Bulldozer), which requires
[Parallax Continued](https://github.com/Gameslinx/Tessellation): it is played in the same install with Parallax, its
textures and what it requires, and Deferred. Two installs each: *on stock*, without this mod; *with this mod*, as
installed.

## The protocol

Two saves of the same rover at rest on Eve: a Mk2 lander can, six TR-2L wheels each at the end of a truss, 26 parts.

- *The heavy rover*, 14.05 t: 4.9 t of parts and 9 t of ore in three Small Holding Tanks.
- *The bulldozer*, 13.96 t: the same with a blade of 3.5 t in front in place of one of its ore tanks.

Its suspensions are left as they come: on stock, set by the game as the save loads; with this mod, on the default setting, for the
rover's mass halfway between empty and full tanks, shared equally among its wheels
([Default or manual](../../fixed-tuning/README.md#default-or-manual)).

1. Load the save.
2. Watch the rover for 30 s from the moment physics starts.

The saves made without this mod,
[`damper-bounce-heavy-rover.sfs.zip`](../../../../ksp-auto-tests/wheels/damper-bounce/checking/heavy-rover/damper-bounce-heavy-rover.sfs.zip)
and [`damper-bounce-bulldozer.sfs.zip`](../../../../ksp-auto-tests/wheels/damper-bounce/checking/heavy-rover/damper-bounce-bulldozer.sfs.zip),
are the starting point: each loaded once with this mod, the game saved again once the rover has come to rest, and what
this mod wrote into the save taken out,
[`damper-bounce-heavy-rover-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/damper-bounce/checking/heavy-rover/damper-bounce-heavy-rover-save-again.sfs.zip)
and [`damper-bounce-bulldozer-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/damper-bounce/checking/heavy-rover/damper-bounce-bulldozer-save-again.sfs.zip)
are the saves the installs load. Unzip one into the folder of a sandbox game and load it from that game.

## The rover, once loaded

| | on stock | with this mod |
|---|---|---|
| **The heavy rover**: top speed over the ground | 5.79 m/s | 39 mm/s |
| time with no wheel on the ground | 12 % | 0 |
| top speed over the last 10 s | 2.34 m/s | 0.23 mm/s |
| rise | 0.68 m | 0.05 m |
| `KSP.log` | `Hit Eve … and damaged wheel.` once | nothing |
| **The bulldozer**: top speed over the ground | 5.31 m/s | 0.10 m/s |
| time with no wheel on the ground | 14 % | 0 |
| top speed over the last 10 s | 2.63 m/s | 0.14 mm/s |
| rise | 1.05 m | 0.00 m |
| `KSP.log` | nothing | nothing |

## What the measurements say

**On stock, the rover hops off its wheels as soon as physics starts, and is still moving 30 s later.** It is let go at
rest on its wheels: nothing pushes it but its own suspensions. Within a physics step, the damper KSP sets for each wheel
moves the wheel and its truss, half a ton, and is far too strong for them: it sends them back faster than they came
([a damper too strong for what it moves in a step](../a-damper-too-strong-for-what-it-moves.md)). The heavy rover
leaves the ground 12 % of the time and breaks a wheel coming down; the bulldozer leaves it 14 % of the time, rises a
metre, and breaks none in this run.

**With this mod, the rover stays on its wheels.** Each wheel's damper is bounded for what it moves within a step, and
`KSP.log` says so once per wheel as the save loads (`Damper of wheelMed (…) limited to 23.4 for … t carried and
0.52 t moved`). The rover settles into its suspensions as physics starts, at a few centimetres per second, and lies
still after.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/wheels/damper-bounce/automation/`](../../../../ksp-auto-tests/wheels/damper-bounce/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `damper-bounce`, and the saves made without this mod put into it | `_setup` | `python setup.py --step 1` |
| The saves saved again with this mod | `_setup` | `python setup.py --step 2` and `--step 6` |
| The install: on stock, or with this mod | `heavy-rover` | `python setup.py --install stock` (or `fix`, `parallax-stock`, `parallax-fix`) |
| The protocol, on the same install | `heavy-rover` | `python run.py --install stock --log heavy-rover-stock.log.gz > heavy-rover-stock.txt` |

`stock` and `fix` play the heavy rover, `parallax-stock` and `parallax-fix` the bulldozer. KSP-Mod-Bulldozer has no
release yet: `setup.py` builds it from its clone next to the clone of this mod. With this mod, `setup.py` sets
`logLevel = Debug` in its `DamperBounce` node, for `KSP.log` to tell each damper it bounds. `run.py` prints a raw log: a
section per scene, one line per reading of the game. From it and the `KSP.log` of the session, `extract.py` writes the
table of this page, and `validate.py --install stock` (or another) checks what this page says of it, one PASS or FAIL
per claim: on every install, the save loaded once, the rover read for 30 s, every part kept; on stock, the rover over
1 m/s and off the ground 1 % of the time at least; with this mod, `KSP.log` saying six dampers were bounded, the rover
under 0.25 m/s, never off the ground, under 10 mm/s over the last 10 s, and no wheel damaged. Each script tells how
to run it.

Steps 2 and 6 of `_setup` make the saves this page loads: they install this mod (and, for the bulldozer, Parallax and
KSP-Mod-Bulldozer), load the save made without it, wait until the rover lies still, save the game and take out of the
save what this mod wrote, the `ModuleSuspensionTuning` of each wheel among it. They check what they made, one PASS or
FAIL per claim: this mod running, the rover at rest and loaded, the save holding it, landed, nothing of this mod left in
it, and every suspension still left to the game.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/wheels/damper-bounce/checking/heavy-rover/`](../../../../ksp-auto-tests/wheels/damper-bounce/checking/heavy-rover/):

- saving them again (steps 2 and 6 of `_setup`): `save-again-heavy-rover` and `save-again-bulldozer` (`.txt`,
  `.log.gz`);
- the heavy rover on stock: [`heavy-rover-stock.txt`](../../../../ksp-auto-tests/wheels/damper-bounce/checking/heavy-rover/heavy-rover-stock.txt),
  [`heavy-rover-stock.log.gz`](../../../../ksp-auto-tests/wheels/damper-bounce/checking/heavy-rover/heavy-rover-stock.log.gz);
- with this mod: [`heavy-rover-fix.txt`](../../../../ksp-auto-tests/wheels/damper-bounce/checking/heavy-rover/heavy-rover-fix.txt),
  [`heavy-rover-fix.log.gz`](../../../../ksp-auto-tests/wheels/damper-bounce/checking/heavy-rover/heavy-rover-fix.log.gz);
- the bulldozer on stock: [`heavy-rover-parallax-stock.txt`](../../../../ksp-auto-tests/wheels/damper-bounce/checking/heavy-rover/heavy-rover-parallax-stock.txt),
  [`heavy-rover-parallax-stock.log.gz`](../../../../ksp-auto-tests/wheels/damper-bounce/checking/heavy-rover/heavy-rover-parallax-stock.log.gz);
- with this mod: [`heavy-rover-parallax-fix.txt`](../../../../ksp-auto-tests/wheels/damper-bounce/checking/heavy-rover/heavy-rover-parallax-fix.txt),
  [`heavy-rover-parallax-fix.log.gz`](../../../../ksp-auto-tests/wheels/damper-bounce/checking/heavy-rover/heavy-rover-parallax-fix.log.gz).
