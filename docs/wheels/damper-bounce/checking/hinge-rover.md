# Checking the culprit: a rover lowered onto its wheels on Eve

Part of [No More Workarounds](../../../../README.md#wheels), [Damper Bounce](../README.md#checked):
[a damper too strong for what it moves in a step](../a-damper-too-strong-for-what-it-moves.md), here a heavy base on
light wheel mounts, lowered onto its wheels by its hinges on Eve, on stock and with this mod as installed. It needs the
hinges and the KAL-1000 controller of Breaking Ground.

The rover is read at every other physics step through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): its horizontal speed over the ground, its
altitude, whether it touches the ground, and its parts. Its rise, in the table below, is its highest altitude less its
altitude as the sequence starts, its wheels off the ground.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with Harmony, ModuleManager, KSP Community
Fixes 1.41.1 and KSP-Util-MCPServer, which plays the protocol. Two installs: *on stock*, without this mod; *with this
mod*, as installed.

## The protocol

*The hinge rover*: a base of 5 t on six TR-2L wheels at the end of trusses, 63 parts, on Eve, held up on its hinges with
its wheels off the ground, its suspensions left as they come: on stock, set by the game; with this mod, on the default setting, for
the rover's mass halfway between empty and full tanks, shared equally among its wheels
([Default or manual](../../fixed-tuning/README.md#default-or-manual)). A KAL-1000 controller holds the sequence
that raised it; played backwards, it lowers the rover onto its wheels.

On stock, a witness: the same rover, its springs set by hand the way a player found to keep it on its wheels: springs
at their stiffest (3), dampers at their softest (0.05), on the game's sliders, which this mod replaces.

1. Load the save, wait until the rover lies still on its hinges.
2. Open the window of the KAL-1000: play speed 100 %, direction backwards, play.
3. Watch the rover for 45 s from that click.

The saves made without this mod,
[`damper-bounce-hinge-rover.sfs.zip`](../../../../ksp-auto-tests/wheels/damper-bounce/checking/hinge-rover/damper-bounce-hinge-rover.sfs.zip)
and [`damper-bounce-hinge-rover-springs-by-hand.sfs.zip`](../../../../ksp-auto-tests/wheels/damper-bounce/checking/hinge-rover/damper-bounce-hinge-rover-springs-by-hand.sfs.zip),
are the starting point: each loaded once with this mod, the game saved again once the rover has come to rest, and what
this mod wrote into the save taken out,
[`damper-bounce-hinge-rover-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/damper-bounce/checking/hinge-rover/damper-bounce-hinge-rover-save-again.sfs.zip)
and [`damper-bounce-hinge-rover-springs-by-hand-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/damper-bounce/checking/hinge-rover/damper-bounce-hinge-rover-springs-by-hand-save-again.sfs.zip)
are the saves the installs load; the springs set by hand are kept as they were. Unzip one into the folder of a sandbox
game and load it from that game.

## The rover, once lowered

| | on stock, springs left to the game | on stock, springs set by hand | with this mod |
|---|---|---|---|
| top speed over the ground | 6.92 m/s | 1.22 m/s | 0.26 m/s |
| time with no wheel on the ground | 9 % | 0 | 0 |
| top speed over the last 15 s | 6.92 m/s | 1.07 mm/s | 0.41 mm/s |
| rise | 0.43 m | 0.00 m | 0.02 m |
| parts | 63 of 63 | 63 of 63 | 63 of 63 |

## What the measurements say

**On stock, the wheels kick the rover up as they touch, and it is still bouncing 45 s later.** Within a physics step,
the damper KSP sets for each wheel moves the wheel and its truss, and is far too strong for them
([a damper too strong for what it moves in a step](../a-damper-too-strong-for-what-it-moves.md)): the rover rises
0.43 m above where it hung on its hinges, and at the end of the run it still moves at 6.92 m/s.

**On stock, the springs set by hand keep it on its wheels**: with the damper at its softest, the wheels never leave the
ground, and the rover lies still at the end. That is how players live with this bug; this mod makes it unneeded.

**With this mod, the rover settles, its springs left to the game.** Each wheel's damper is bounded for what it moves
within a step, and `KSP.log` says so once per wheel. The rover slides 0.26 m/s at most as its wheels take its weight,
and lies still after.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves, and move the mouse pointer to open the
controller's window: nobody may use the mouse meanwhile. In
[`ksp-auto-tests/wheels/damper-bounce/automation/`](../../../../ksp-auto-tests/wheels/damper-bounce/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `damper-bounce`, and the saves made without this mod put into it | `_setup` | `python setup.py --step 1` |
| The saves saved again with this mod | `_setup` | `python setup.py --step 3` and `--step 4` |
| The install: on stock, or with this mod | `hinge-rover` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `hinge-rover` | `python run.py --install stock --log hinge-rover-stock.log.gz > hinge-rover-stock.txt` |

On stock, `run.py` plays the rover with its springs left to the game, then the witness; with this mod, the first only.
With this mod, `setup.py` sets `logLevel = Debug` in its `DamperBounce` node. `run.py` prints a raw log: a section per
scene, one line per reading of the game. From it and the `KSP.log` of the session, `extract.py` writes the table of
this page, and `validate.py --install stock` (or `fix`) checks what this page says of it, one PASS or FAIL per claim: on
both, each save loaded once, the controller played backwards at full speed, the rover read for 45 s, every part kept;
on stock, the rover over 2.5 m/s, and the witness under 1.5 m/s and under 10 mm/s over the last 15 s; with this mod,
`KSP.log` saying six dampers were bounded, the rover under 1 m/s and under 10 mm/s over the last 15 s. Each script
tells how to run it.

Steps 3 and 4 of `_setup` make the saves this page loads, as for
[a heavy rover on Eve](heavy-rover.md#played-by-a-script); they check besides that the springs set by hand are still
there, at the same values.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/wheels/damper-bounce/checking/hinge-rover/`](../../../../ksp-auto-tests/wheels/damper-bounce/checking/hinge-rover/):

- saving them again (steps 3 and 4 of `_setup`): `save-again-hinge-rover` and
  `save-again-hinge-rover-springs-by-hand` (`.txt`, `.log.gz`);
- on stock, both saves: [`hinge-rover-stock.txt`](../../../../ksp-auto-tests/wheels/damper-bounce/checking/hinge-rover/hinge-rover-stock.txt),
  [`hinge-rover-stock.log.gz`](../../../../ksp-auto-tests/wheels/damper-bounce/checking/hinge-rover/hinge-rover-stock.log.gz);
- with this mod: [`hinge-rover-fix.txt`](../../../../ksp-auto-tests/wheels/damper-bounce/checking/hinge-rover/hinge-rover-fix.txt),
  [`hinge-rover-fix.log.gz`](../../../../ksp-auto-tests/wheels/damper-bounce/checking/hinge-rover/hinge-rover-fix.log.gz).
