# Checking the culprit: a light rover on Eve

Part of [No More Workarounds](../../../../README.md#wheels), [Fixed Tuning](../README.md#checking-the-culprit):
[a damper too strong for a light vessel](../a-damper-too-strong-for-a-light-vessel.md), on a heavy world: a rover of a
quarter of a ton loaded on Eve, on stock and with this mod as installed.

<table>
<tr>
<td width="50%"><img src="../imgs/minirover-stock-eve.gif" alt="The light rover loaded on Eve, on stock"></td>
<td width="50%"><img src="../imgs/minirover-modded.gif" alt="The light rover loaded on Eve, with this mod"></td>
</tr>
<tr>
<td valign="top"><em>On stock.</em></td>
<td valign="top"><em>With this mod.</em></td>
</tr>
</table>

The rover and each of its wheels are read at every other physics step through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): its speed over the ground, as the navball shows
it, its vertical speed, its parts, and which wheels touch the ground.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with Harmony, ModuleManager, KSP Community
Fixes 1.41.1 and KSP-Util-MCPServer, which plays the protocol. Two installs: *on stock*, without this mod; *with this
mod*, as installed.

## The protocol

`SuspensionBounce Light Rover`, a rover of a quarter of a ton on four RoveMax S2 wheels, 8 parts, at rest on Eve. It
stands still on Kerbin; it was set down on Eve and saved there. Its suspensions are left as they come: with this
mod, in automatic, which sets them as the save loads for the rover's mass shared equally among its wheels
([Automatic or manual](../README.md#automatic-or-manual)); on stock, set by the game.

1. Load the save.
2. Watch the rover for 30 s from the moment physics runs.

The save made without this mod,
[`fixed-tuning-rover-eve.sfs.zip`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/rover-eve/fixed-tuning-rover-eve.sfs.zip),
is the starting point: loaded once with this mod, the game saved again once the rover stands still, and what this mod
wrote into the save taken out,
[`fixed-tuning-rover-eve-save-again.sfs.zip`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/rover-eve/fixed-tuning-rover-eve-save-again.sfs.zip)
is the save both installs load. Unzip it into the folder of a sandbox game and load it from that game.

## The rover, loaded

| | on stock | with this mod |
|---|---|---|
| time with no wheel on the ground | 64 % | 0 |
| top speed over the ground | 19.6 m/s | 4.0 mm/s |
| top speed over the last 10 s | 8.6 m/s | 0.84 mm/s |
| parts at the end | 8 of 8 | 8 of 8 |

## What the measurements say

**On stock, the rover bounces on its wheels as soon as physics starts, and does not come to rest**: off the ground
nearly two thirds of the time, and still moving at over 8 m/s at the end. It is let go at rest on its wheels: the
game's damper, sized for a far heavier vessel, sets it bouncing.

**With this mod, it stays on its wheels**, at 4 mm/s at most.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/wheels/fixed-tuning/automation/`](../../../../ksp-auto-tests/wheels/fixed-tuning/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `fixed-tuning`, and the saves made without this mod put into it | `_setup` | `python setup.py --step 1` |
| The rover's save saved again with this mod | `_setup` | `python setup.py --step 2` |
| The install: on stock, or with this mod | `rover-eve` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `rover-eve` | `python run.py --install stock --log rover-eve-stock.log.gz > rover-eve-stock.txt` |

`run.py` prints a raw log: a section per scene, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the table of this page, and `validate.py --install stock` (or `fix`) checks what this page
says of it, one PASS or FAIL per claim: on both installs, the save loaded once, the rover read for 30 s, its 8 parts
kept; on stock, the rover over 0.5 m/s, no wheel on the ground 10 % of the time at least; with this mod, this mod
running and setting the suspensions in automatic, the rover never off the ground, under 0.2 m/s, under 5 mm/s over the
last 10 s. Each script tells how to run it.

Step 2 of `_setup` makes the save this page loads: it installs this mod, loads the save made without it, waits until
the rover stands still, saves the game and takes out of the save what this mod wrote, the `ModuleSuspensionTuning` of
each wheel. It checks what it made, one PASS or FAIL per claim: this mod running, the rover at rest and loaded, the save
holding it, nothing of this mod left in it, and every suspension keeping its setting.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/wheels/fixed-tuning/checking/rover-eve/`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/rover-eve/):

- saving it again (step 2 of `_setup`): `save-again` (`.txt`, `.log.gz`);
- on stock: [`rover-eve-stock.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/rover-eve/rover-eve-stock.txt),
  [`rover-eve-stock.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/rover-eve/rover-eve-stock.log.gz);
- with this mod: [`rover-eve-fix.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/rover-eve/rover-eve-fix.txt),
  [`rover-eve-fix.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/rover-eve/rover-eve-fix.log.gz).
