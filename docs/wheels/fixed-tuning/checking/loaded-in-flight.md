# Checking the culprit: a plane loaded in the air

Part of [No More Workarounds](../../../../README.md#wheels), [Fixed Tuning](../README.md#checking-the-culprit):
[no spring until the wheel touches](../README.md#no-spring-until-the-wheel-touches), on a plane of 5.5 t: saved on its
approach, loaded, and landed on the runway by an autopilot, on stock and with this mod as installed.

<table>
<tr>
<td width="50%"><img src="../imgs/loaded-in-flight-stock.gif" alt="On stock: the Aeris 3A touches the runway with no spring in its gears, and bounces back into the air"></td>
<td width="50%"><img src="../imgs/loaded-in-flight-modded.gif" alt="With this mod: the Aeris 3A touches the runway and stays on it"></td>
</tr>
<tr>
<td valign="top"><em>On stock (filmed by hand): its gears touch with no spring, sink to their end-stops, and throw the
plane back into the air for nearly five seconds.</em></td>
<td valign="top"><em>With this mod (filmed by hand): the same approach; its gears have their springs as they touch, and
the plane stays on the runway.</em></td>
</tr>
</table>

An autopilot, [MechJeb](https://github.com/MuMech/MechJeb2), flies the same approach every time, so that the two
landings can be compared.

The plane and its three landing gears are read at every physics step through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): its speeds and its parts; whether each gear
touches, how far it is pushed in, and its spring. `KSP.log` is read for the parts that explode.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5, Harmony, ModuleManager, KSP Community Fixes
1.41.1, MechJeb 2.14.3.0 and KSP-Util-MCPServer, which plays the protocol. Two installs: *on stock*, without this mod;
*with this mod*, as installed.

## The protocol

The Aeris 3A, a plane that comes with the game, 5.5 t on three LY-10 landing gears, full of fuel, a pilot aboard: in the
air 13 km west of the runway of the space centre, 850 m up, gears out, SAS on. Its suspensions are left as they come:
with this mod, on the default setting, which sets them at the first physics step for the plane with its tanks half full
([Default or manual](../README.md#default-or-manual)); on stock, set by the game once the wheels are on the ground.

1. Load the save, and pause (Escape).
2. In MechJeb's window *Aircraft Approach & Autoland*, choose `KSC Runway 09`: the window opens on a runway of the desert.
3. In the same window, set the approach speed to 80 m/s, the touchdown speed to 60 m/s, and untick "Brake as soon as
   landed": MechJeb brings back what was typed last.
4. Click "Autoland", resume the game, and turn SAS off (T).
5. Touch nothing, and watch the plane as its wheels touch, about three minutes later.

The save, made without this mod,
[`fixed-tuning-loaded-in-flight.sfs.zip`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/loaded-in-flight/fixed-tuning-loaded-in-flight.sfs.zip),
is the one both installs load, as it is: a save made again would hold the plane further along its approach. Unzip it into
the folder of a sandbox game and load it from that game.

## At the touch

A physics step lasts a fiftieth of a second.

| | on stock | with this mod |
|---|---|---|
| spring of each main gear, just before the touch | 0 | 708 kN/m |
| spring of the nose gear, just before the touch | 0 | 333 kN/m |
| sinking, just before the touch | 1.50 m/s | 1.50 m/s |
| at the first step | 1.50 m/s | 1.43 m/s |
| at the second | 1.50 m/s | 1.18 m/s |
| at the third | 1.50 m/s | 0.85 m/s |
| at the fourth | 1.22 m/s | 0.51 m/s |
| main gears pushed in, at most | 104 % | 69 % |
| back in the air | 5.4 s | never |
| parts, of 18 | 18 | 18 |

## What the measurements say

**On stock, the gears have no spring when they touch.** The game does not save it, and works a new one out only once the
wheel is on the ground. For the first steps, the plane goes on sinking at the same speed, as if nothing were under its
wheels. When the spring comes, the main gears are close to the end of their travel: it pushes from there, at full
strength, and throws the plane back up for about five seconds.

**With this mod, the spring is there before the touch.** The plane slows down from the first step, the main gears
stop short of their end, and the wheels stay on the runway.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. The autoland has no key: they write MechJeb's
settings file anew and click the button, so leave the mouse and the window of KSP alone meanwhile. In
[`ksp-auto-tests/wheels/fixed-tuning/automation/`](../../../../ksp-auto-tests/wheels/fixed-tuning/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `fixed-tuning`, and the saves made without this mod put into it | `_setup` | `python setup.py --step 1` |
| The install: on stock, or with this mod | `loaded-in-flight` | `python setup.py --install mechjeb-stock` (or `mechjeb-fix`) |
| The protocol, on the same install | `loaded-in-flight` | `python run.py --install mechjeb-stock --log loaded-in-flight-mechjeb-stock.log.gz > loaded-in-flight-mechjeb-stock.txt` |

`run.py` prints a raw log: a section per scene, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the figures of this page, and `validate.py --install mechjeb-stock` (or `mechjeb-fix`) checks
what this page says of them, one PASS or FAIL per claim: on both installs, the save loaded once, the plane read for 45 s,
touching at 58 to 62 m/s and sinking at less than 2 m/s, its 18 parts kept; on stock, no gear with a spring before the
touch, less than 5 % of the vertical speed lost at the third step, the plane back in the air for more than a second; with
this mod, this mod running and setting the suspensions by default, a spring on every gear before the touch, at least 20 %
of the vertical speed lost at the third step, the plane back in the air for less than a second, its main gears pushed in
by less than 90 %. Each script tells how to run it.

The raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/wheels/fixed-tuning/checking/loaded-in-flight/`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/loaded-in-flight/):

- on stock: [`loaded-in-flight-mechjeb-stock.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/loaded-in-flight/loaded-in-flight-mechjeb-stock.txt),
  [`loaded-in-flight-mechjeb-stock.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/loaded-in-flight/loaded-in-flight-mechjeb-stock.log.gz);
- with this mod: [`loaded-in-flight-mechjeb-fix.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/loaded-in-flight/loaded-in-flight-mechjeb-fix.txt),
  [`loaded-in-flight-mechjeb-fix.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/checking/loaded-in-flight/loaded-in-flight-mechjeb-fix.log.gz).
