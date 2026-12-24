# Checking the culprit: a lone wheel on the Mun

Part of [No More Workarounds](../../../../README.md#wheels), [Lifted Wheel Contact](../README.md#checked):
[a lifted wheel keeps its last contact](../a-lifted-wheel-keeps-its-last-contact.md).

If a wheel keeps its last contact, a wheel lying alone on the ground, resting on its bracket with its tyre in the air,
should lose its landed state at every physics step, and be saved on a sub-orbital trajectory. On stock, this one does.
With this mod, it should be landed, and saved so.

<table>
<tr>
<td width="50%"><img src="../imgs/tracking-station-stock.jpg" alt="The tracking station on stock: both wheels on a sub-orbital trajectory"></td>
<td width="50%"><img src="../imgs/tracking-station-fix.jpg" alt="The tracking station with this mod: both wheels landed on the Mun"></td>
</tr>
<tr>
<td valign="top"><em>On stock: "Sur une trajectoire suborbitale" (On sub-orbital trajectory) for both wheels.</em></td>
<td valign="top"><em>With this mod: "posé à La Mune" (Landed at the Mun) for both wheels.</em></td>
</tr>
</table>

*The list of the tracking station at the end of the protocol, KSP played in French.*

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this page is played in an install that has it: KSP 1.12.5 with Harmony, ModuleManager, KSP Community
Fixes 1.41.1 and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Two
installs: *on stock*, without this mod; *with this mod*, as installed.

## The protocol

1. Load the save, and touch nothing for 30 s.
2. Go to the tracking station (*Tracking Station* in the pause menu). Leaving the flight saves the game, as it always
   does.
3. Show the *Unknown* objects (the button with a question mark, among the filters at the top): the parts lying alone
   are listed under the kerbal, each with its situation.

Five times in a row, the save loaded before each.

Both installs load
[`lifted-wheel-contact-lone-wheel.sfs.zip`](../../../../ksp-auto-tests/wheels/lifted-wheel-contact/checking/lone-wheel/lifted-wheel-contact-lone-wheel.sfs.zip):
a kerbal on the Mun, next to a crane and a truck, and around them six parts lying alone, each a craft of a single part:
two TR-2L rover wheels, two Z-400 batteries, SP-W 3x2 solar panels and a cubic octagonal strut. Unzip it into the folder
of a sandbox game and load it from that game.

The save was made without this mod, and is loaded as it is. Saved again with this mod, its wheels would lie on their
brackets from the start: their tyres would never touch the ground, and there would be no contact to keep.

Both wheels are read at every physics step of the 30 s: the situation of the vessel, whether the game holds it landed,
whether its tyre touches the ground. The situation the tracking station lists is read in the save it is drawn from,
`persistent.sfs`: in each `VESSEL` node, `sit`, and beside it `landed`, the game's landed flag at the moment of the save.

## What it shows

The two wheels over the five loads:

| | on stock | with this mod |
|---|---|---|
| the tyre leaves the ground | 7 to 11 times | twice |
| physics steps the wheel is landed with its tyre in the air, out of about 1500 | 643 to 1032 | 1454 to 1456 |
| of which its situation is `SUB_ORBITAL` | all of them | 4 or 5 |
| wheels saved `SUB_ORBITAL` | 7 out of 10 | none |
| of which with `landed = True` | 6 | |

The batteries, the solar panels and the strut are saved `LANDED` every time, in both installs.

**On stock**, whenever a wheel lies on its bracket with its tyre in the air, the game holds it landed, and its situation
says it is not. The wheels are thrown up as the save loads, by the extra mass the game gives a part lying alone for its
first seconds ([Lone Part Mass](../../../stock-workarounds/lone-parts/README.md)), and still bounce 30 s later. What the
save says of them depends on where the last bounce left them: `SUB_ORBITAL` with `landed = True` on their bracket,
`LANDED` on their tyre, and once `SUB_ORBITAL` with `landed = False`, off the ground.

**With this mod**, the wheels are not thrown. They come down on their brackets, their tyres touching the ground twice on
the way, and stay there. Their situation is `SUB_ORBITAL` for two or three physics steps each time their tyre leaves the
ground ([Limits](../README.md#limits)), then `LANDED` for good, and they are saved so.

## Played by a script

In [`ksp-auto-tests/wheels/lifted-wheel-contact/automation/`](../../../../ksp-auto-tests/wheels/lifted-wheel-contact/automation/),
after `_setup/setup.py` (which puts the save into its game): `lone-wheel/setup.py --install stock` (or `fix`), then
`lone-wheel/run.py --install stock --log lone-wheel-stock.log.gz > lone-wheel-stock.txt`; `extract.py` writes one row per
load and per wheel from the raw log and the `KSP.log` of the session, and `validate.py --install stock` (or `fix`) checks
them, one PASS or FAIL per claim: on both installs, five loads read for 30 s, the tyre of each wheel touching the ground
then leaving it, the four other parts saved landed; on stock, at each load, a wheel on its bracket alone for a second at
least and `SUB_ORBITAL` for 99 % of those steps at least, and over the five loads, a wheel at least saved `SUB_ORBITAL`
with `landed = True`; with this mod, each wheel on its bracket alone for 1000 steps at least, 20 of them `SUB_ORBITAL` at
most, and saved landed at every load.

The raw logs and the `KSP.log` of the runs, in
[`ksp-auto-tests/wheels/lifted-wheel-contact/checking/lone-wheel/`](../../../../ksp-auto-tests/wheels/lifted-wheel-contact/checking/lone-wheel/):
`lone-wheel-stock` and `lone-wheel-fix` (`.txt`, `.log.gz`).
