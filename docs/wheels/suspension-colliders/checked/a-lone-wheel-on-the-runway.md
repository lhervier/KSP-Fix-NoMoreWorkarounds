# A lone wheel on the runway

Part of [No More Workarounds](../../../../README.md#wheels), [Suspension Colliders](../README.md#checking-the-culprit):
[a suspension carries colliders with it](../a-suspension-carries-colliders-with-it.md).

If a suspension carried a collider into the ground at every extension, a wheel lying alone on its side, resting on
its tyre and its bracket at once, would never come to rest: its suspension would cycle, and the wheel would go up a
little at each cycle. Two TR-2L wheels lying alone on the runway are loaded, each in turn is made the active vessel,
and its suspension and its height are read.

## The save

Unzip [lone-parts-runway.sfs.zip](../../../../ksp-auto-tests/stock-workarounds/lone-parts/checking/runway/lone-parts-runway.sfs.zip)
into the folder of a sandbox game, under `saves`, and load it from the quickload menu (Alt+F9 by default): Bill
Kerman on EVA on the runway of the KSC, next to a rover, and around them six parts lying alone, each a craft of a
single part, two of them TR-2L rover wheels. The save is the one of
[Checking parts lying alone: on the runway](../../../stock-workarounds/lone-parts/checking/runway.md), which tells
how it was made. It was made without this fix: the wheels were saved where the moving bracket held them.

## By hand

With [KSP Diag - Suspension](https://github.com/lhervier/KSP-Diag-Suspension) and
[KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel) installed:

1. Load the save, and make a TR-2L the active vessel (`]`, or *Switch To* in its menu).
2. Open the graph of KSP Diag - Suspension (Mod+F6, then its *Graph* button), set to 10 s: the compression of the
   wheel's suspension at each physics step, 0 fully extended, 1 on its end-stop.
3. Let the game run for 45 seconds, and read the window of KSP Diag - Landed Vessel: how far the wheel ended from
   where the save put it (*Moved*), and the highest it went above that (*Highest*).

Play it with this mod and this fix alone turned off (`enabled = false` in the `SuspensionColliders` node of the mod's
`settings.cfg`, in `GameData/KSPFixNoMoreWorkarounds/PluginData`, KSP started again), then with this fix and its
default settings. The stock suspension is read twice more, for comparison: on stock, and with this fix with every
fix turned off but Lone Part Mass, the fix of the parts lying alone (below).

## The script

[run-lone-wheel-rest.py](../../../../ksp-auto-tests/wheels/suspension-colliders/automation/run-lone-wheel-rest.py)
plays it through [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), and needs nothing but Python
3. Start KSP with KSP-Util-MCPServer and both Diags installed, unzip the save into a sandbox game, wait for the main
menu, then run:

    python run-lone-wheel-rest.py --folder <your sandbox game> --save lone-parts-runway --out <a folder>

For each wheel, three times, it loads the save, makes the wheel the active vessel, lets the game run for 15 seconds,
then records KSP Diag - Suspension (its button *Record CSV*) for 30 seconds, one line per physics step, takes a
screenshot and reads KSP Diag - Landed Vessel. From the recording, it prints the wheel's top speed over the ground
and its top vertical speed, the range of its suspension's compression while the tyre touches the ground, and the
share of the steps the tyre touches it. It never saves the game, and never quits KSP.

## What it shows

Played six times in each install, three for each wheel, in a single session of KSP each: KSP 1.12.5 played in
French, Harmony, ModuleManager, KSP Community Fixes 1.41.1, KSP-Util-MCPServer, KSP Diag - Suspension, KSP Diag -
Landed Vessel, and this fix or not. Over the 30 seconds recorded:

| Install | Top vertical speed | Tyre on the ground | Compression | *Highest* | *Moved* |
|---|---|---|---|---|---|
| **on stock**: without this fix | 48 to 158 mm/s | all the steps | 0.33 to 0.48 | 13.5 to 16.1 m | −95 to −8 mm |
| **this fix, every fix off but Lone Part Mass** | 43 to 53 mm/s | all the steps | 0.41 to 0.52 | 10 to 47 mm | −46 to +31 mm |
| **this mod, `enabled = false` in the `SuspensionColliders` node** | 342 to 345 mm/s | 86 to 87 % | −0.04 to 0.29 | 52 to 54 mm | +18 to +52 mm |
| **this fix as installed** | 1.8 to 3.2 mm/s | none | | 0 | −42 to −41 mm |

<table>
<tr>
<td width="50%"><img src="../imgs/runway-no-suspension-colliders.jpg" alt="The wheel with this fix turned off: its compression cycles, it went 52 mm up"></td>
<td width="50%"><img src="../imgs/runway-fix.jpg" alt="The wheel with this fix: no compression, it went no higher than where it was loaded"></td>
</tr>
<tr>
<td valign="top"><em>This fix, <code>enabled = false</code> in the <code>SuspensionColliders</code> node.</em></td>
<td valign="top"><em>This fix as installed.</em></td>
</tr>
<tr>
<td width="50%"><img src="../imgs/runway-stock.jpg" alt="The wheel on stock: thrown at the load, it rests on its tyre"></td>
<td width="50%"><img src="../imgs/runway-lone-part-mass-only.jpg" alt="The wheel with this fix, every fix off but Lone Part Mass: it rests on its tyre"></td>
</tr>
<tr>
<td valign="top"><em>On stock.</em></td>
<td valign="top"><em>This fix, every fix off but Lone Part Mass.</em></td>
</tr>
</table>

*The first wheel, at the end of its first trial in each install: the graph of KSP Diag - Suspension over the last
10 seconds, and KSP Diag - Landed Vessel.*

**With this fix turned off**, the wheel never comes to rest. Its suspension cycles between three and four times a
second, from fully extended to a third of its travel, and the wheel hops: its tyre leaves the ground at about every
other cycle, and the wheel goes up to 52 to 54 mm above where it was loaded. The other fixes of the wheels are on, among them
[Fixed Tuning](../../fixed-tuning/README.md), whose spring for a wheel lying alone is stiffer than the game's.

**With this fix**, the wheel settles at once onto its bracket, its tyre off the ground: the suspension never
compresses. It ends 41 to 42 mm lower than the save put it, and stays there: the save was written before this fix,
with the bracket held lower by the suspension.

**With the stock suspension**, the wheel does not hop: with every fix off but Lone Part Mass, it lies on its tyre for
the whole recording, its suspension compressed by half. The game's spring is softer, and its suspension does not
cycle. On stock, the wheel is first thrown 13 to 16 m up at the load, by the extra mass the game gives a part lying
alone ([Lone Part Mass](../../../stock-workarounds/lone-parts/README.md)), and comes down on its tyre.

The script's output and the `KSP.log` of each session (filtered: the loading of the game's assets taken out):

- on stock: [stock-script.txt](../../../../ksp-auto-tests/wheels/suspension-colliders/checked/lone-wheel-runway/stock-script.txt),
  [stock.log.gz](../../../../ksp-auto-tests/wheels/suspension-colliders/checked/lone-wheel-runway/stock.log.gz);
- with every fix off but Lone Part Mass:
  [lone-part-mass-only-script.txt](../../../../ksp-auto-tests/wheels/suspension-colliders/checked/lone-wheel-runway/lone-part-mass-only-script.txt),
  [lone-part-mass-only.log.gz](../../../../ksp-auto-tests/wheels/suspension-colliders/checked/lone-wheel-runway/lone-part-mass-only.log.gz);
- with `enabled = false` in the `SuspensionColliders` node:
  [no-suspension-colliders-script.txt](../../../../ksp-auto-tests/wheels/suspension-colliders/checked/lone-wheel-runway/no-suspension-colliders-script.txt),
  [no-suspension-colliders.log.gz](../../../../ksp-auto-tests/wheels/suspension-colliders/checked/lone-wheel-runway/no-suspension-colliders.log.gz);
- as installed: [fix-script.txt](../../../../ksp-auto-tests/wheels/suspension-colliders/checked/lone-wheel-runway/fix-script.txt),
  [fix.log.gz](../../../../ksp-auto-tests/wheels/suspension-colliders/checked/lone-wheel-runway/fix.log.gz).

## On the Mun

The same script on the save of parts lying alone on the Mun,
[lone-parts-mun.sfs.zip](../../../../ksp-auto-tests/wheels/lifted-wheel-contact/checked/lone-wheel-mun/lone-parts-mun.sfs.zip)
(`--save lone-parts-mun`), in the same sessions:

| Install | Top vertical speed | Tyre on the ground | *Moved* |
|---|---|---|---|
| **on stock** | 0.47 to 1.68 m/s | 7 to 44 % | −740 to +821 mm |
| **this mod, `enabled = false` in the `SuspensionColliders` node** | 8 to 10 mm/s | all the steps | −9 to −8 mm |
| **this fix as installed** | 0.6 to 0.8 mm/s | none | −82 to −79 mm |

At a sixth of Kerbin's gravity, the wheel's suspension does not cycle with this fix turned off: the wheel rests on
its tyre. On stock, the wheels are thrown at the load by the extra mass of a part lying alone, and still tumble 15
to 45 seconds later. With this fix, they settle onto their brackets, 79 to 82 mm lower than the save put them.

The script's output: [on stock](../../../../ksp-auto-tests/wheels/suspension-colliders/checked/lone-wheel-mun/stock-script.txt),
[with this fix turned off](../../../../ksp-auto-tests/wheels/suspension-colliders/checked/lone-wheel-mun/no-suspension-colliders-script.txt),
[as installed](../../../../ksp-auto-tests/wheels/suspension-colliders/checked/lone-wheel-mun/fix-script.txt); the
`KSP.log` of each session is the one above.
