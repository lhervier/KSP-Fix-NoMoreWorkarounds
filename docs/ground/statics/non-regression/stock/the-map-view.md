# The map view

Part of [No More Workarounds](../../../../../README.md#ground), [Statics](../../README.md#non-regression-tests): one
non-regression test, on stock.

**Status: checked on Kerbin.** A rover on the runway, the map opened and closed three times: the KSC does not move
when the map opens or closes, as without this fix. The deck under the rover stays within 0.050 mm of where it was
while the map is open, and within 0.055 mm of the launch after each closing (without this fix: 0.108 mm and
0.021 mm). The markers of the launch sites follow their statics wherever this fix places them, read in the code.

*Why.* The map draws the bodies from scaled space, which this fix does not touch. What it does to the terrain while
the map is open is in [the map view of the ground](../../../terrain/non-regression/stock/the-map-view.md): KSP
switches off the terrain sphere of the body (`PQSMod_CelestialBodyTransform.OnPreUpdate`, `PQS.DeactivateSphere`)
for as long as the map is open, but the craft, the colliders of the ground and those of the statics stay where they
are, and a craft landed stays on them. This fix puts back under its sphere every static of a sphere KSP has switched
off ([The fix: the statics](../../the-fix.md#at-every-frame-taking-the-statics-out-putting-them-back)), but not when
the map did it: while the map is open, a static out of its sphere stays out, and none is taken out, until the map
closes (`StaticsFix.IsWithinReach`). Put back under its sphere, at the place stock gives it, the KSC would move under
a craft standing on it, by 52 mm on the runway.

## The launch sites on the map

The map marks each launch site with a node, placed from the site's `Transform`
(`SiteNode`, through `LaunchSite.GetWorldPos`). That `Transform` belongs to a static, which this fix
takes out of its sphere in flight, near a craft (see [The fix: the statics](../../the-fix.md)).
`LaunchSite.GetWorldPos` would look for it by its path under the sphere, and not find it there; but it
only does so when nothing is cached, and `LaunchSite.Setup` caches it when the game loads the planetary
system, long before any flight. The node then follows the `Transform` itself, wherever this fix
places it, and this fix keeps the static at its place on the ground.

The KSC has a node of its own (`KSCSiteNode`), placed from the `Transform` of the runway of the space
centre: `PSystemSetup.SpaceCenterFacility.Setup` finds it by its path under the sphere and keeps it, when the
game loads the planetary system too, and `KSCSiteNode.GetWorldPos` never looks for it again. It is the
object that carries the levels of the runway, which a new level does not destroy (`UpgradeableObject` replaces
only the model under it): the node follows the KSC the same way.

## A rover on the runway, the map opened and closed

### The test

KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1 and [KSP Diag - Terrain
Height](https://github.com/lhervier/KSP-Diag-TerrainHeight), which reads, under a craft, the first surface a ray
pointed straight down meets, here the deck of the runway, and the height KSP computes for the ground at the same spot.
Every figure below is one of its lines: *Difference*, the first minus the second, in millimetres. It measures at every
frame, map open or not.

In a sandbox game with no craft in it, its time set to 3 600 s, in daylight at the KSC:

1. the rover of [the driving protocol](../../checking/driving-protocol.md),
   [`Diag2-Rover`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/time-warp/Diag2-Rover.craft), is
   launched onto the runway, its brakes put on at once; once it lies still and the digits of Diag Terrain Height have
   stopped moving, the deck under it is recorded;
2. the map is opened, as the `M` key does, and stays open ten seconds: about once a second, the deck under the rover,
   and where the rover lies;
3. the map is closed, as the `M` key does, and the deck recorded again once the rover lies still;
4. steps 2 and 3 twice more.

That is played without this mod, then with it, its Statics fix at `logLevel = Debug` (the `Statics` node of [the
settings](../../../../common/settings.md)): at that level, `KSP.log` says each time this fix takes a static out of its
sphere or puts it back under it.

### Without this mod

| map | before opening | map open, lowest | map open, highest | map open, farthest from before | after closing | after closing, from the launch |
|---|---|---|---|---|---|---|
| 1 | +4,248.909 | +4,248.801 | +4,248.955 | 0.108 | +4,248.890 | -0.020 |
| 2 | +4,248.890 | +4,248.886 | +4,248.947 | 0.058 | +4,248.909 | -0.001 |
| 3 | +4,248.920 | +4,248.866 | +4,248.920 | 0.054 | +4,248.889 | -0.021 |

| map | readings, map open | the rover, farthest from where it lay (mm) | the rover, highest speed (m/s) |
|---|---|---|---|
| 1 | 10 | 1.400 | 0.0005 |
| 2 | 10 | 1.423 | 0.0006 |
| 3 | 10 | 1.441 | 0.0004 |

### With this mod

| map | before opening | map open, lowest | map open, highest | map open, farthest from before | after closing | after closing, from the launch |
|---|---|---|---|---|---|---|
| 1 | +4,301.137 | +4,301.118 | +4,301.188 | 0.050 | +4,301.176 | -0.012 |
| 2 | +4,301.176 | +4,301.176 | +4,301.187 | 0.011 | +4,301.133 | -0.055 |
| 3 | +4,301.133 | +4,301.133 | +4,301.133 | 0.000 | +4,301.195 | +0.007 |

| map | readings, map open | the rover, farthest from where it lay (mm) | the rover, highest speed (m/s) |
|---|---|---|---|
| 1 | 10 | 0.352 | 0.0011 |
| 2 | 10 | 0.254 | 0.0015 |
| 3 | 10 | 0.034 | 0.0008 |

In `KSP.log`, this fix takes the KSC out of its sphere as the rover arrives on the runway, once, and never puts it
back under it before the test quits KSP: nothing as the map opens or closes, three times each. Stripped of the rest:

```
[NMW/Statics] Kerbin: statics placed in double precision (first one, 'KSC', corrected by 10.92 mm)
[NMW/Statics] [DEBUG] Kerbin static 'KSC': out of its sphere, corrected by 10.92 mm
[KSPUtilMCPServer] Quitting KSP, as asked
```

### What the results show

**The KSC does not move when the map opens or closes.** Without this mod, the deck stays within 0.108 mm of where it
was while the map is open, and within 0.021 mm of the launch after each closing. With it, the log shows the KSC out of
its sphere from the rover's arrival to the end of the test, not put back under it as the map opens, and the deck stays
within 0.050 mm while the map is open and 0.055 mm of the launch after each closing. The deck reads 52 mm higher with
this mod than without it, at every reading, as in [Time warp](time-warp.md#on-the-ground): the place this fix gives
the KSC out of its sphere. A KSC put back under its sphere as the map opens would drop by as much under the rover,
which would follow it down. The rover moves 1.4 mm at most while the map is open without this mod, 0.35 mm with it.
While the test plays, both logs show no error, and the same one exception, as KSP starts: `Terminating stock loader
coroutine, this is intended and not an error`, of KSP Community Fixes. As KSP quits from the flight, the log with this
mod shows a `NullReferenceException` of stock, `CrewHatchController.OnDestroy`, part of the game's interface being torn
down.

### Played by a script

The test is played by scripts, through [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): no AI,
nothing but Python 3 and the command line of [CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They
change the KSP install the environment variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under
`saves/`), and ask first: a clean stock install, kept for the tests, is best. They start KSP and quit it themselves.
In [`ksp-auto-tests/ground/statics/automation/`](../../../../../ksp-auto-tests/ground/statics/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `statics`, with no craft in it, and the rover put into its `Ships/VAB` | `_setup` | `python setup.py --step 1` |
| The install: without this mod, or with it, its Statics fix at `logLevel = Debug` | `the-map-view` | `python setup.py --install stock` (or `fix`) |
| The test, on the same install | `the-map-view` | `python run.py --install stock --log stock.log.gz > stock.txt` |

`run.py` launches the rover, opens and closes the map and prints a raw log: one section per opening and per closing,
one line per reading of the game. From it and the `KSP.log` of the session, `extract.py` writes the tables of this
page, and `validate.py --install stock` (or `fix`) checks what this page says of them, one PASS or FAIL per claim: the
map opened and closed three times, read at least eight times each time it is open; every reading at rest on the deck,
the rover landed and at rest; no part exploding, no error while the test plays; the deck within half a millimetre of
where it was while the map is open and of the launch after each closing, and the rover within 5 mm of where it lay;
and, with this mod, the KSC taken out of its sphere once, with no warning, and neither put back under it nor taken
out again as the map opens or closes. Each script tells how to run it.

The raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/statics/non-regression/stock/the-map-view/`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/the-map-view/):

- without this mod: [`stock.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/the-map-view/stock.txt),
  [`stock.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/the-map-view/stock.log.gz);
- with this mod: [`fix.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/the-map-view/fix.txt),
  [`fix.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/the-map-view/fix.log.gz).
