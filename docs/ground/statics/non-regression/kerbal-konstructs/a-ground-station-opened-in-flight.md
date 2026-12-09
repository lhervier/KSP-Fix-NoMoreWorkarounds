# Kerbal Konstructs: a ground station opened in flight

Part of [No More Workarounds](../../../../../README.md#ground), [Statics](../../README.md#non-regression-tests): one
non-regression test, on Kerbal Konstructs.

**Status: checked, no problem — a CommNet ground station of Kerbal Konstructs, opened in flight 31 m from a craft
while this fix has its static out of its sphere, finds its body: this fix lends the static back to its sphere for the
time the station starts, and CommNet links the craft to the station, as it does without this mod.** On the way from
the space centre into flight, the KSC is never lent back: its own ground station starts before this fix takes it out.

## Why

A CommNet ground station is a stock component, `CommNetHome`. It finds its body once, in its `Start`, as
the `CelestialBody` among its parents, and places itself in the network from it (`CommNetHome.CreateNode`). A
static out of its sphere has no body among its parents: this fix lends the static back to its sphere for the time
of that call ([The fix: the statics](../../the-fix.md#lending-the-static-back-to-stock-code-that-expects-it-under-its-sphere)).

In stock, that call comes before this fix takes anything out. The ground stations of stock start with their
statics, while the flight scene loads; the KSC's is a component of the KSC itself, and starts before this fix
takes the KSC out. The runs below check it on the way a player goes into flight, from the space centre: the KSC is
taken out of its sphere once, and never put back before KSP quits, so never lent.

[Kerbal Konstructs](https://github.com/KSP-RO/Kerbal-Konstructs) adds ground stations of its own, later.
Each group of its statics hangs from a stock `PQSCity` of its own, named after the group, which this fix takes out
of its sphere in flight, near a craft, like the KSC. In a career, a static of Kerbal Konstructs can be a ground
station, closed until the player pays to open it (in a sandbox, every station is open from the start); that can be
done in flight, from the window a click on the static opens. Kerbal Konstructs then adds a `CommNetHome` to the
static (`GroundStation.SetOpen`, then `ConnectionManager.AttachGroundStation` and `AddCommNetStation`, in
`Modules/RemoteNet/ConnectionManager.cs`), whose `Start` runs at the next frame: in flight, near the craft, while the
group is out of its sphere. That is the case this test plays.

## What a player sees of it

The craft's CommNet link. In the part action window of a crewed cabin, under *Command*, the first hop of
the signal goes to the nearest ground station, with its distance. That window does not refresh by itself:
close it and open it again to read it anew. On the launchpad, the first hop goes to the KSC; once a
station of Kerbal Konstructs is open a few tens of metres away, it goes to that station.

## The test

KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1, and Kerbal Konstructs with CustomPreLaunchChecks,
which it requires, at the latest version CKAN offers (Kerbal Konstructs 1.12.3.0 and CustomPreLaunchChecks 1.8.1.0 in
the runs below). With this mod, its Statics fix runs at `logLevel = Debug`, so that `KSP.log` says when it takes a
static out of its sphere and puts it back.

The save, [`statics-a-ground-station-opened-in-flight.sfs.zip`](../../../../../ksp-auto-tests/ground/statics/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/statics-a-ground-station-opened-in-flight.sfs.zip),
made by hand: a career game, a Mk1 pod on the launchpad of the KSC. CommNet is on, and so is *Enable CommNet
GroundStations*, in the difficulty options of Kerbal Konstructs, off by default: without it, Kerbal Konstructs adds
no ground station. In the same options, *Open everything* is off: it would open every station at once. The other
options are left as they come.

The station is not in the save: Kerbal Konstructs reads its statics from `GameData`, here from two files in
[`station/GameData/KerbalKonstructs/NewInstances/`](../../../../../ksp-auto-tests/ground/statics/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/station/GameData/KerbalKonstructs/NewInstances/),
written by hand as Kerbal Konstructs writes them: a group `PadGroundStation`, 31 m due east of the pod, holding one
`KSC_WaterTower` (the water tower of the launchpad, in the *Tanks* category), set up as a ground station: *Open
Cost* 1000, closed, *Antenna Range* 1 (any value but 0: at 0, Kerbal Konstructs adds no station).

1. The save is loaded, and the pod read 5 seconds later: each hop of its CommNet control path, the first of which
   the part action window of the pod shows.
2. The camera is turned round the pod until the water tower shows, clear of the interface, and the tower is
   clicked: the facility manager of Kerbal Konstructs opens.
3. Its button *Open for 1000 funds* is clicked, and the time of day noted before and after the click.
4. The pod is read again, 3 seconds later.

The time of day places the click among the lines of `KSP.log`, which it stamps with the same clock. The distance
from the pod to the station is read when the tower is found on screen.

That is played without this mod, then with it.

## Without this mod

| reading | the first hop goes to | its length |
|---|---|---|
| the save loaded | Kerbin: KSC | 447.4 m |
| the station open | PadGroundStation_KSC_WaterTower_0 | 31.2 m |

| what | value |
|---|---|
| the station from the pod | 31.2 m |
| Kerbal Konstructs adds it to CommNet | between the clicks, as PadGroundStation |
| its static, as it is added | under its sphere |
| its static, within a second after | no line |
| the KSC, before the run quits KSP | under its sphere |

At the click on *Open*, Kerbal Konstructs adds the station, under the name of the object of the water tower, and the
first hop goes to it: 31.2 m, the distance from the pod to the station, within 0.01 m. No error or exception follows
in `KSP.log` before KSP quits. Nothing takes a static out of its sphere.

## With this mod

| reading | the first hop goes to | its length |
|---|---|---|
| the save loaded | Kerbin: KSC | 447.4 m |
| the station open | PadGroundStation_KSC_WaterTower_0 | 31.2 m |

| what | value |
|---|---|
| the station from the pod | 31.2 m |
| Kerbal Konstructs adds it to CommNet | between the clicks, as PadGroundStation |
| its static, as it is added | out of its sphere |
| its static, within a second after | back under its sphere (+5 ms), then out of it (+5 ms) |
| the KSC, before the run quits KSP | out of its sphere |

As the flight opens, this fix takes the KSC out of its sphere, and the group of the station with it, 31 m from the
pod. At the click on *Open*, `KSP.log` shows Kerbal Konstructs adding the station, then, 5 ms later, at the next
frame, this fix lending the group back to its sphere and taking it out again, in the same millisecond:

```
[LOG 13:24:42.257] KK: [ConnectionManager] AddCommNetStation: Adding Groundstation: PadGroundStation
[LOG 13:24:42.262] [NMW/Statics] [DEBUG] Kerbin static 'PadGroundStation': back under its sphere
[LOG 13:24:42.262] [NMW/Statics] [DEBUG] Kerbin static 'PadGroundStation': out of its sphere, corrected by 47.01 mm
```

The correction is how far the group's rounded position was from where it belongs, and changes from one session to
the next. The first hop goes to the station as without this mod: 31.2 m, the distance to it within 0.02 m. No error
or exception follows before KSP quits, and none has this mod in its stack. The KSC is taken out once, and not put back
before KSP quits.

## What the results show

**A ground station that starts while its static is out of its sphere finds its body.** This fix lends the static back
for the time of its `Start`, and CommNet links the craft to the station as it does without this mod. Without that
lend, `CommNetHome.Start` would find no body among the parents of the station, and `CreateNode` would fail on it: not
played, since this fix has no switch for that lend alone.

*Not covered:* a flight entered straight from the main menu, a training or a mission (an earlier version of this
page read *Training → Flight Basics* by hand; no tool of the scripts plays a training); a station closed again in
flight; RemoteTech, which Kerbal Konstructs feeds from the latitude and longitude of the static rather than from a
`CommNetHome`.

## Played by a script

The test is played by scripts, through [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): no AI,
nothing but Python 3 and the command line of [CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods, those of
other authors at the latest version it offers on the day of the run. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock install,
kept for the tests, is best. They start KSP and quit it themselves, and the clicks move the pointer of Windows. In
[`ksp-auto-tests/ground/statics/automation/`](../../../../../ksp-auto-tests/ground/statics/automation/):

| Step | Folder | Script |
|---|---|---|
| The career game `statics-kk-career`, made from the save, and the save put into it | `_setup` | `python setup.py --step 1` |
| The install: Kerbal Konstructs and the files of the station, without this mod or with it, its Statics fix at `logLevel = Debug` | `a-ground-station-opened-in-flight` | `python setup.py --install kk-career-stock` (or `kk-career-fix`) |
| The test, on the same install | `a-ground-station-opened-in-flight` | `python run.py --install kk-career-stock --log kk-career-stock.log.gz > kk-career-stock.txt` |

`run.py` finds the water tower on screen with the tool `locate_static` of KSP-Util-MCPServer, which gives a point where
the game's mouse is over it. The facility manager of Kerbal Konstructs is drawn by Unity's immediate interface, which
no tool reads: its button *Open* is clicked at a fixed point of the game's window, where the manager opens the first
time in a session of KSP, whatever the size of the window. A click that misses leaves the station closed, and the
validation fails.

`run.py` prints a raw log: one section per step, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables of this page, and `validate.py --install kk-career-stock` (or `kk-career-fix`)
checks what this page says of them, one PASS or FAIL per claim: the pod loaded and linked by CommNet, its first hop to
the KSC at 400 to 500 m, the tower found on screen; Kerbal Konstructs adding the station once, between the clicks on
*Open*; the first hop then to the station, its length the distance to it within 1 m; no error or exception from then
until KSP quits; without this mod, no static taken out; with it, the static of the station out of its sphere as it is
added, put back and taken out again within a second, and the KSC taken out once and never put back before KSP quits;
and no error or exception with this mod in its stack. Each script tells how to run it.

The save, the files of the station, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/statics/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/`](../../../../../ksp-auto-tests/ground/statics/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/):

- the save: [`statics-a-ground-station-opened-in-flight.sfs.zip`](../../../../../ksp-auto-tests/ground/statics/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/statics-a-ground-station-opened-in-flight.sfs.zip);
- the station: [`KK_GroupCenter_Kerbin_PadGroundStation.cfg`](../../../../../ksp-auto-tests/ground/statics/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/station/GameData/KerbalKonstructs/NewInstances/KK_GroupCenter_Kerbin_PadGroundStation.cfg), [`KSC_WaterTower-instances.cfg`](../../../../../ksp-auto-tests/ground/statics/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/station/GameData/KerbalKonstructs/NewInstances/KSC_WaterTower-instances.cfg);
- without this mod: [`kk-career-stock.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/kk-career-stock.txt), [`kk-career-stock.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/kk-career-stock.log.gz);
- with this mod: [`kk-career-fix.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/kk-career-fix.txt), [`kk-career-fix.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/kk-career-fix.log.gz).
