# A lone wheel resting on the Mun

Part of [No More Workarounds](../../../../README.md#wheels), [Lifted Wheel Contact](../README.md#checking-the-culprit):
[a lifted wheel keeps its last contact](../a-lifted-wheel-keeps-its-last-contact.md).

If a wheel kept its last contact, a wheel lying alone on the ground, resting on its bracket with its tyre in the air,
would lose its landed state at every physics step, and be saved on a sub-orbital trajectory. Parts lying alone on
the Mun are loaded and left to run, then the tracking station saves the game and lists them, each with its situation.

## The save

Unzip [lone-parts-mun.sfs.zip](../../../../ksp-auto-tests/wheels/lifted-wheel-contact/checked/lone-wheel-mun/lone-parts-mun.sfs.zip)
into the folder of a sandbox game, under `saves`, and load it from the quickload menu (Alt+F9 by default): Récas
Kerman on EVA on the Mun, next to a crane and a truck, and around them six parts lying alone, each a craft of a
single part: two TR-2L rover wheels, two Z-400 batteries, SP-W 3x2 solar panels and a cubic octagonal strut. The
save is the one of [Checking parts lying alone: loading the same save](../../../stock-workarounds/lone-parts/checking/loading.md),
which tells how it was made. It was made without this fix: the wheels were saved where stock's bracket held them.

## By hand

1. Load the save, and let the game run for 30 seconds.
2. Go to the tracking station: *Tracking Station* in the pause menu (Esc). Leaving the flight saves the game, as it
   always does.
3. Show the *Unknown* objects (the button with a question mark, among the filters at the top): the parts lying alone
   are listed, under the kerbal, each with its situation.

The save holds the same, which a text editor shows: in `persistent.sfs`, each `VESSEL` node has `sit`, the situation,
and `landed` beside it, the game's landed flag at the moment of the save.

Play it on stock, then with this mod and this fix alone turned off (`enabled = false` in the `LiftedWheelContact`
node of the mod's `settings.cfg`, in `GameData/KSPFixNoMoreWorkarounds/PluginData`, KSP started again), then with
this fix and its default settings.

## The script

[run-lone-wheel-situation.py](../../../../ksp-auto-tests/wheels/lifted-wheel-contact/automation/run-lone-wheel-situation.py)
plays it through [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), and needs nothing but Python
3. Start KSP with KSP-Util-MCPServer installed, unzip the save into a sandbox game, wait for the main menu, then run:

    python run-lone-wheel-situation.py --ksp <your KSP folder> --folder <your sandbox game> --save lone-parts-mun
        --skip "Base Mu Grue" "Camion Mu"

It opens the game, loads the save, lets it run for 30 seconds, goes to the tracking station, and reads, for each part
lying alone, the `sit` and `landed` of the save the tracking station lists. It never quits KSP.

## What it shows

Played three times in each install, in a single session of KSP each: KSP 1.12.5 played in French, Harmony,
ModuleManager, KSP Community Fixes 1.41.1, KSP-Util-MCPServer, and this fix or not. The batteries, the solar panels
and the strut are `LANDED` every time, in every install; the two wheels:

| Install | Wheels saved `SUB_ORBITAL` | of which with `landed = True` |
|---|---|---|
| **on stock**: without this fix | 5 out of 6 | 4 |
| **this mod, `enabled = false` in the `LiftedWheelContact` node** | 6 out of 6 | 6 |
| **this fix as installed** | 0 out of 6 | |

<table>
<tr>
<td width="33%"><img src="../imgs/tracking-station-stock.jpg" alt="The tracking station on stock: both wheels on a sub-orbital trajectory"></td>
<td width="33%"><img src="../imgs/tracking-station-no-fix.jpg" alt="The tracking station with this fix, this fix turned off: both wheels on a sub-orbital trajectory"></td>
<td width="33%"><img src="../imgs/tracking-station-fix.jpg" alt="The tracking station with this fix: both wheels landed on the Mun"></td>
</tr>
<tr>
<td valign="top"><em>On stock: <em>Sur une trajectoire suborbitale</em> (On sub-orbital trajectory) for both wheels.</em></td>
<td valign="top"><em>This fix, this fix turned off: the same.</em></td>
<td valign="top"><em>This fix as installed: <em>posé à La Mune</em> (Landed at the Mun) for both wheels.</em></td>
</tr>
</table>

*The tracking station's list after the save is played by hand once in each install, as above.*

**On stock**, a wheel saved `SUB_ORBITAL` with `landed = True` lies on the ground: the game holds it landed, its
situation says otherwise. The wheels are thrown up on stock as the save loads, by the extra mass the game gives a part
lying alone for its first seconds ([Lone Part Mass](../../../stock-workarounds/lone-parts/README.md)), bounce, and land
on their brackets with their tyres lifted between bounces: once out of six, the save caught a wheel in the air
(`landed = False`), and once a wheel saved `LANDED`.

**With this fix turned off**, this fix does not throw the wheels, and holds their brackets still in their parts
([Suspension Colliders](../../suspension-colliders/README.md)): both wheels settle onto their brackets, their tyres a
few centimetres off the ground, and stay there. They are saved `SUB_ORBITAL` every time, landed every time.

**With this fix**, they lie in the same place, and are saved landed on the Mun every time.

The script's output and the `KSP.log` of each session (filtered: the loading of the game's assets taken out):

- on stock: [stock-script.txt](../../../../ksp-auto-tests/wheels/lifted-wheel-contact/checked/lone-wheel-mun/stock-script.txt),
  [stock.log.gz](../../../../ksp-auto-tests/wheels/lifted-wheel-contact/checked/lone-wheel-mun/stock.log.gz);
- with `enabled = false` in the `LiftedWheelContact` node:
  [no-lifted-wheel-contact-script.txt](../../../../ksp-auto-tests/wheels/lifted-wheel-contact/checked/lone-wheel-mun/no-lifted-wheel-contact-script.txt),
  [no-lifted-wheel-contact.log.gz](../../../../ksp-auto-tests/wheels/lifted-wheel-contact/checked/lone-wheel-mun/no-lifted-wheel-contact.log.gz);
- as installed: [fix-script.txt](../../../../ksp-auto-tests/wheels/lifted-wheel-contact/checked/lone-wheel-mun/fix-script.txt),
  [fix.log.gz](../../../../ksp-auto-tests/wheels/lifted-wheel-contact/checked/lone-wheel-mun/fix.log.gz).
