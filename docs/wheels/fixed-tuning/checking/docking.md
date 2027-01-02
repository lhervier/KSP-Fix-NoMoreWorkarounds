# Checking the culprit: a rover docking to a base standing on girders

Part of [No More Workarounds](../../../../README.md#wheels), [Fixed Tuning](../README.md#checking-the-culprit):
[the whole vessel's weight on the wheels on the ground](../README.md#the-whole-vessels-weight-on-the-wheels-on-the-ground),
on a rover of 1.17 t that docks to a base of about 45 t standing on four girders, on stock and with this mod as
installed.

<table>
<tr>
<td width="50%"><img src="../imgs/docking-stock.gif" alt="The rover docking to the base, on stock: its rear jumps up and its rear wheels break"></td>
<td width="50%"><img src="../imgs/docking-modded.gif" alt="The same docking with this mod: the spring of the rover's wheels reads 49.9 kN/m before and after, and the rover does not move"></td>
</tr>
<tr>
<td valign="top"><em>On stock (filmed by hand).</em></td>
<td valign="top"><em>With this mod (filmed by hand, an earlier setting of its springs).</em></td>
</tr>
</table>

The rover and each of its wheels are read at every other physics step through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): its speed over the ground, its vertical speed,
its parts (the base's join them once docked), and of each wheel whether it touches the ground, its spring, and whether
it is broken.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with Harmony, ModuleManager, KSP Community
Fixes 1.41.1 and KSP-Util-MCPServer, which plays the protocol. Two installs: *on stock*, without this mod; *with this
mod*, as installed.

## The protocol

Two vessels on the runway, 11 m apart, their Clamp-O-Tron Jr. docking ports facing each other:

- `Dock-Rover`, 1.17 t, 7 parts: a probe core, an FL-T400 tank a quarter full, a docking port at its front, on four
  RoveMax M1 wheels, its brakes on;
- `Dock-Base`, about 45 t, 8 parts: a Kerbodyne S3-7200 tank full of fuel, a crew cabin and a probe core, standing on
  four XL girders, its docking port at the rover's height.

The rover's suspensions are left as they come: with this mod, on the default setting, which sets them as the save loads for the
rover with its tank half full ([Default or manual](../README.md#default-or-manual)); on stock, set by the game.

1. Load the save.
2. Let the brakes go and drive the rover straight ahead at 0.8 m/s, until its port docks to the base's.
3. Watch the rover for 40 s from the start of the drive.

The save made without this mod,
[`fixed-tuning-docking.sfs.zip`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/docking/fixed-tuning-docking.sfs.zip),
is the starting point: loaded once with this mod, the game saved again once both vessels stand still, and what this mod
wrote into the save taken out,
[`fixed-tuning-docking-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/docking/fixed-tuning-docking-save-again.sfs.zip)
is the save both installs load. Unzip it into the folder of a sandbox game and load it from that game.

## The docking

| | on stock | with this mod |
|---|---|---|
| docked | yes, 1 craft of 15 parts | yes, 1 craft of 15 parts |
| spring of the rover's wheels, before | 25 and 40 kN/m | 66.6 and 75.9 kN/m |
| spring of the rover's wheels, once docked | 1250 to 3847 kN/m | 66.6 and 75.9 kN/m |
| wheels broken | 2 of 4 | none |
| wheels on the ground at the end | 1 of 4 | 4 of 4 |
| top vertical speed after the docking | 0.45 m/s | 14.2 mm/s |
| top speed over the last 10 s | 0.36 m/s | 3.2 mm/s |

## What the measurements say

**On stock, the docking throws the rover up.** Docked, the rover and the base are one vessel, and the game shares
the whole of its 45 t among the rover's wheels, the only ones it counts on the ground: their springs stiffen 30 to 150
times over at once, though the base still stands on its girders. They push the rover up off the ground, its two rear
wheels break, three wheels leave the ground, and the whole is still moving at the end of the 40 s.

**With this mod, nothing moves.** Each wheel keeps the spring it had, 66.6 or 75.9 kN/m, before the docking and after it, and
goes on carrying what it carried: the rover stays on its four wheels, still.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/wheels/fixed-tuning/automation/`](../../../../ksp-auto-tests/wheels/fixed-tuning/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `fixed-tuning`, and the saves made without this mod put into it | `_setup` | `python setup.py --step 1` |
| The docking's save saved again with this mod | `_setup` | `python setup.py --step 4` |
| The install: on stock, or with this mod | `docking` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `docking` | `python run.py --install stock --log docking-stock.log.gz > docking-stock.txt` |

`run.py` prints a raw log: a section per scene, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables of this page, and `validate.py --install stock` (or `fix`) checks what this
page says of them, one PASS or FAIL per claim: on both installs, the save loaded once, the rover read for 40 s, docked,
one craft at the end; on stock, the rover thrown: a wheel broken or off the ground, or over 0.3 m/s up or down; with
this mod, this mod running and setting the suspensions by default, all 15 parts kept, no wheel broken, every wheel on
the ground at the end, under 0.1 m/s up or down, under 10 mm/s over the last 10 s, every spring kept across the docking.
Each script tells how to run it.

Step 4 of `_setup` makes the save this page loads: it installs this mod, loads the save made without it, waits until
both vessels stand still, saves the game and takes out of the save what this mod wrote, the `ModuleSuspensionTuning` of
each wheel and the `ModuleSuspensionLink` of each port. It checks what it made, one PASS or FAIL per claim: this mod
running, both vessels at rest and loaded, the save holding them, nothing of this mod left in it, and every suspension
keeping its setting.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/wheels/fixed-tuning/checking/docking/`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/docking/):

- saving it again (step 4 of `_setup`): `save-again` (`.txt`, `.log.gz`);
- on stock: [`docking-stock.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/docking/docking-stock.txt),
  [`docking-stock.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/docking/docking-stock.log.gz);
- with this mod: [`docking-fix.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/docking/docking-fix.txt),
  [`docking-fix.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/docking/docking-fix.log.gz).
