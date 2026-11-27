# Kerbal Konstructs: a ground station opened in flight

Part of [Terrain Precision Fix](../../../README.md), [the statics](../../README.md#non-regression-tests): one non-regression test, on Kerbal Konstructs.

**Status: checked, no problem — a CommNet ground station of Kerbal Konstructs, opened in flight beside a
craft while its static is out of its sphere, finds its body, and CommNet links the craft to it.**

## Why

A CommNet ground station is a stock component, `CommNetHome`. It finds its body once, in its `Start`, as
the `CelestialBody` among its parents, and places itself in the network from it. A static out of its
sphere has no body among its parents: this mod lends the static back to its sphere for the time of that
call ([The fix: the statics](../../the-fix.md#lending-the-static-back-to-stock-code-that-expects-it-under-its-sphere)).

In stock, that call comes before this mod takes anything out. The ground stations of stock start with
their statics, while the flight scene loads; the KSC's is a component of the KSC itself, and starts
before this mod takes the KSC out, even in a game that goes from the main menu straight into flight.
With this mod at `logLevel = Debug`, KSP started, then *Training → Flight Basics* from the main menu:
`KSP.log` shows the KSC taken out of its sphere once, with no `back under its sphere` before the scene
is left, so nothing was lent back
([`flight-basics-fix.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/flight-basics-fix.log.gz)).

[Kerbal Konstructs](https://github.com/KSP-RO/Kerbal-Konstructs) adds ground stations of its own, later.
Each group of its statics hangs from a stock `PQSCity` of its own, which this mod takes out of its sphere
in flight, near a craft, like the KSC. In a career, a static of Kerbal Konstructs can be a ground station,
closed until the player pays to open it; that can be done in flight, from the window a click on the
static opens. Kerbal Konstructs then adds a `CommNetHome` to the static
(`ConnectionManager.AttachGroundStation`, in `Modules/RemoteNet/ConnectionManager.cs`), whose `Start`
runs at the next frame: in flight, near the craft, while the group is out of its sphere. That is the case
this test plays.

## What a player sees of it

The craft's CommNet link. In the part action window of a crewed cabin, under *Command*, the first hop of
the signal goes to the nearest ground station, with its distance. That window does not refresh by itself:
close it and open it again to read it anew. On the launchpad, the first hop goes to the KSC; once a
station of Kerbal Konstructs is open a few tens of metres away, it goes to that station.

## The save

[`kk-ground-station.sfs.zip`](../../../../../ksp-auto-tests/ground/statics/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/kk-ground-station.sfs.zip): a career game, a Mk1 pod on the
launchpad of the KSC. CommNet is on, and so is *Enable CommNet GroundStations*, in the difficulty options
of Kerbal Konstructs, off by default: without it, Kerbal Konstructs adds no ground station. In the same
options, *Open everything* is off: it would open every station at once. The other options are left as
they come.

![The difficulty options of Kerbal Konstructs, opened in flight from the published save](../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/000-kk-settings.jpg)

## The protocol

KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1,
[Kerbal Konstructs](https://github.com/KSP-RO/Kerbal-Konstructs) 1.12.3 and CustomPreLaunchChecks 1.8.1,
which it requires, and this mod with `logLevel = Debug` in its settings, so that `KSP.log` shows each
static it takes out of its sphere and puts back.

1. Unzip `kk-ground-station.sfs.zip` into the folder of a game under `saves`, and load it.
2. Open the part action window of the pod and read the first hop of the signal: the KSC.
3. Open the statics editor of Kerbal Konstructs (`Ctrl+K`). Under *Edit Groups*, *Spawn new Group*
   creates `NewGroup` at the pod and opens its group editor: *Save&Close*. *Set Active Group*: choose
   `Kerbin:NewGroup`, then *OK*.
4. Under *Spawn New*, choose `KSC_WaterTower`, in the *Tanks* category: it appears on the pod, and its
   instance editor opens.
5. In the instance editor, *Facility Type: None* opens the facility editor. Choose *GroundStation*, set
   *Open Cost* to 1000, leave *Default State* on *Closed*, set *Antenna Range* to 1 (any value but 0),
   then *Save Facility*.
6. In the instance editor, move the water tower 31 m aside (*Left / Right*), then *Save&Close*. In the
   statics editor, *Save*, then close it.
7. Click the water tower: the facility manager of Kerbal Konstructs opens. Click *Open for 1000 funds*,
   then close the window.
8. Close the part action window of the pod, open it again, and read the first hop.

*What should happen.*

*The log lines quoted on this page come from runs of an earlier version of this mod, when its log prefix was `[TerrainPrecisionFix]`; it is now `[KSPFixTerrainPrecision]`.*

- At the click on *Open*, `KSP.log` shows Kerbal Konstructs adding the station, then, in the same
  moment, this mod lending the group back to its sphere and taking it out again:

  ```
  KK: [ConnectionManager] AddCommNetStation: Adding Groundstation: NewGroup
  [TerrainPrecisionFix] [DEBUG] Kerbin static 'NewGroup': back under its sphere
  [TerrainPrecisionFix] [DEBUG] Kerbin static 'NewGroup': out of its sphere, corrected by 28.92 mm
  ```

  The static named is the `PQSCity` of the group, named after it. The correction is how far the group's
  rounded position was from where it belongs, and changes from one session to the next.
- No exception follows in `KSP.log`.
- The first hop goes from the KSC, a few hundred metres away, to the new station, at the distance of the
  water tower.

<p class="thumbs">
<a href="../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/010-create-group.jpg"><img src="../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/010-create-group.jpg" alt="The statics editor, Edit Groups, Spawn new Group, and the group editor of NewGroup" width="96"></a>
<a href="../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/020-set-active-group.jpg"><img src="../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/020-set-active-group.jpg" alt="Set Active Group, Kerbin:NewGroup chosen" width="96"></a>
<a href="../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/030-spawn-water-tower.jpg"><img src="../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/030-spawn-water-tower.jpg" alt="Spawn New, KSC_WaterTower in the Tanks category, and its instance editor" width="96"></a>
<a href="../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/040-ground-station.jpg"><img src="../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/040-ground-station.jpg" alt="The facility editor, GroundStation chosen" width="96"></a>
<a href="../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/050-save-facility.jpg"><img src="../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/050-save-facility.jpg" alt="Open Cost 1000, Default State Closed, Antenna Range 1, Save Facility" width="96"></a>
<a href="../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/060-move-away-from-vessel.jpg"><img src="../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/060-move-away-from-vessel.jpg" alt="The water tower moved with Left / Right" width="96"></a>
<a href="../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/070-save-and-close-facility.jpg"><img src="../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/070-save-and-close-facility.jpg" alt="Left / Right at 31, Save&amp;Close" width="96"></a>
<a href="../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/080-save-and-close.jpg"><img src="../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/080-save-and-close.jpg" alt="The statics editor, Save" width="96"></a>
<a href="../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/090-facility-manager.jpg"><img src="../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/090-facility-manager.jpg" alt="A click on the water tower, the facility manager, Open for 1000 funds" width="96"></a>
<a href="../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/100-facility-opened.jpg"><img src="../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/100-facility-opened.jpg" alt="The facility manager once the station is open" width="96"></a>
</p>

<details>
<summary>The station made step by step, in pictures</summary>

| Step 3: a new group at the pod | Step 3: the group made active |
|---|---|
| ![The statics editor, Edit Groups, Spawn new Group, and the group editor of NewGroup](../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/010-create-group.jpg) | ![Set Active Group, Kerbin:NewGroup chosen](../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/020-set-active-group.jpg) |

| Step 4: the water tower spawned | Step 5: the type of facility |
|---|---|
| ![Spawn New, KSC_WaterTower in the Tanks category, and its instance editor](../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/030-spawn-water-tower.jpg) | ![The facility editor, GroundStation chosen](../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/040-ground-station.jpg) |

| Step 5: the ground station set up | Step 6: moved aside |
|---|---|
| ![Open Cost 1000, Default State Closed, Antenna Range 1, Save Facility](../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/050-save-facility.jpg) | ![The water tower moved with Left / Right](../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/060-move-away-from-vessel.jpg) |

| Step 6: 31 m aside, saved | Step 6: the statics editor saved and closed |
|---|---|
| ![Left / Right at 31, Save&Close](../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/070-save-and-close-facility.jpg) | ![The statics editor, Save](../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/080-save-and-close.jpg) |

| Step 7: the facility manager | Step 7: the station open |
|---|---|
| ![A click on the water tower, the facility manager, Open for 1000 funds](../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/090-facility-manager.jpg) | ![The facility manager once the station is open](../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/100-facility-opened.jpg) |

</details>

## The readings

Played as above from the published save, with this mod. The distance is the one the part action window
of the pod shows for the first hop. Log:
[`kk-ground-station-fix.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/kk-ground-station-fix.log.gz); earlier in the
same session, it also holds a first run of the same steps, whose lines are the same.

| Step | First hop |
|---|---|
| Before the station is opened (step 2) | 447 m |
| Once it is open (step 8) | 30.9 m |

| Before, step 2 | After, step 8 |
|---|---|
| ![The pod on the launchpad, its part action window open, before the station is opened](../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/005-check-commnet.jpg) | ![The pod on the launchpad, its part action window open again, once the station is open](../../imgs/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/110-ground-station-active.jpg) |

At the click on *Open*, the log shows the three lines above, within the same millisecond, and no
exception after them.
</content>
</invoke>
