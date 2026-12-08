# Facility levels

Part of [No More Workarounds](../../../../../README.md#ground), [Statics](../../README.md#non-regression-tests): one
non-regression test, on stock.

**Status: checked on Kerbin.** At each of their three levels, a craft launched onto the launchpad stands on the
launchpad of that level, and one launched onto the runway on the runway of that level, as without this fix. With it,
each stays within 0.226 mm over its four arrivals at a level, and stands higher at each level; without it, they move
by 35 to 162 mm over the arrivals of a level, in three runs.

*Why.* KSP finds an upgradeable facility by its path below the KSC, as it does a destructible building, and builds
each level by replacing the model of the facility below the KSC, which this fix moves out of its terrain sphere in
flight ([The fix: the statics](../../the-fix.md)). The levels have models of their own, colliders included, at heights
of their own: the test checks that each level comes in place, and that the craft arrives on it where it did, level by
level.

## The test

KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1 and [KSP Diag - Terrain
Height](https://github.com/lhervier/KSP-Diag-TerrainHeight), which reads, under a craft, the first surface a ray
pointed straight down meets, here the launchpad or the runway, and the height KSP computes for the ground at the same
spot. Every figure below is one of its lines: *Difference*, the first minus the second, in millimetres.

The career of [Destroyed buildings](destroyed-buildings.md), at the Custom difficulty: the largest starting funds and
science (500 000 and 5 000), funds penalties at 10 %, for the upgrades below, and *Bypass Entry Purchase After
Research* on; the Research and Development at its last level and the nodes the craft below need researched, every
other facility at its first level:
[`career-with-the-parts.sfs.zip`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/destroyed-buildings/career-with-the-parts.sfs.zip),
to copy as `persistent.sfs` into a new folder of `saves`. Its building impact damage multiplier is at 1, the largest,
for Destroyed buildings; it changes nothing here. Then, at each level of the launchpad and the runway, starting from
the first, the one a new career starts with:

1. from the second level on, the launchpad and the runway upgraded from their menus (*Upgrade*); then their menus,
   for their level;
2. the Vehicle Assembly Building entered through its building, and
   [`Diag3-Rocket.craft`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/facility-levels/Diag3-Rocket.craft)
   launched onto the launchpad; *Revert to Launch*, twice; a quicksave (F5), then a quickload of it (F9); *Recover*;
3. the Space Plane Hangar entered through its building, and
   [`Diag3-Rover.craft`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/facility-levels/Diag3-Rover.craft)
   launched onto the runway, its brakes put on at once, and again after each revert; the same reverts, quicksave and
   quickload; *Recover*.

That makes four arrivals on each of the three launchpads and the three runways. At each one, once the craft lies
still and the digits of Diag Terrain Height have stopped moving, Diag Terrain Height records the launchpad or the
runway under it. That is played without this mod, then with it, its Statics fix at `logLevel = Debug` (the `Statics`
node of [the settings](../../../../common/settings.md)): at that level, `KSP.log` says each time this fix takes a
static out of its sphere or puts it back under it.

## The menus

Both ways, the same:

| level | from its menu | the launchpad's menu | the runway's menu | funds left |
|---|---|---|---|---|
| 1 | — | level 1 of 3, upgrade 5,000 funds | level 1 of 3, upgrade 7,500 funds | 285,900 |
| 2 | upgraded | level 2 of 3, upgrade 28,200 funds | level 2 of 3, upgrade 28,200 funds | 273,400 |
| 3 | upgraded | level 3 of 3 | level 3 of 3 | 217,000 |

## Without this mod

| level | on | arrival | *Difference* |
|---|---|---|---|
| 1 | launchpad | launched | +2,720.867 |
| 1 | launchpad | reverted to launch (1) | +2,854.941 |
| 1 | launchpad | reverted to launch (2) | +2,741.587 |
| 1 | launchpad | quickloaded | +2,729.294 |
| 1 | runway | launched | +4,114.510 |
| 1 | runway | reverted to launch (1) | +4,049.453 |
| 1 | runway | reverted to launch (2) | +4,095.114 |
| 1 | runway | quickloaded | +4,080.392 |
| 2 | launchpad | launched | +4,920.381 |
| 2 | launchpad | reverted to launch (1) | +4,935.412 |
| 2 | launchpad | reverted to launch (2) | +4,863.680 |
| 2 | launchpad | quickloaded | +4,892.559 |
| 2 | runway | launched | +4,061.613 |
| 2 | runway | reverted to launch (1) | +4,191.932 |
| 2 | runway | reverted to launch (2) | +4,224.099 |
| 2 | runway | quickloaded | +4,088.624 |
| 3 | launchpad | launched | +7,615.453 |
| 3 | launchpad | reverted to launch (1) | +7,717.803 |
| 3 | launchpad | reverted to launch (2) | +7,575.391 |
| 3 | launchpad | quickloaded | +7,627.439 |
| 3 | runway | launched | +4,305.765 |
| 3 | runway | reverted to launch (1) | +4,325.991 |
| 3 | runway | reverted to launch (2) | +4,273.394 |
| 3 | runway | quickloaded | +4,296.229 |

| on | level | arrivals | *Difference*, lowest | *Difference*, highest | spread |
|---|---|---|---|---|---|
| launchpad | 1 | 4 | +2,720.867 | +2,854.941 | 134.074 mm |
| launchpad | 2 | 4 | +4,863.680 | +4,935.412 | 71.732 mm |
| launchpad | 3 | 4 | +7,575.391 | +7,717.803 | 142.412 mm |
| runway | 1 | 4 | +4,049.453 | +4,114.510 | 65.056 mm |
| runway | 2 | 4 | +4,061.613 | +4,224.099 | 162.485 mm |
| runway | 3 | 4 | +4,273.394 | +4,325.991 | 52.597 mm |

Without this mod, how far the launchpad and the runway move changes from one run to the next. Played three times, they
moved over the four arrivals of a level by 52.6 to 162.5 mm, 81.0 to 160.7 mm and 34.9 to 122.5 mm, more than a tenth
of a float step (62.5 mm at that distance from the centre of Kerbin) every time. The run above is the first.

## With this mod

| level | on | arrival | *Difference* |
|---|---|---|---|
| 1 | launchpad | launched | +2,747.121 |
| 1 | launchpad | reverted to launch (1) | +2,747.151 |
| 1 | launchpad | reverted to launch (2) | +2,747.086 |
| 1 | launchpad | quickloaded | +2,747.179 |
| 1 | runway | launched | +4,064.084 |
| 1 | runway | reverted to launch (1) | +4,063.905 |
| 1 | runway | reverted to launch (2) | +4,064.131 |
| 1 | runway | quickloaded | +4,064.098 |
| 2 | launchpad | launched | +4,954.445 |
| 2 | launchpad | reverted to launch (1) | +4,954.464 |
| 2 | launchpad | reverted to launch (2) | +4,954.360 |
| 2 | launchpad | quickloaded | +4,954.444 |
| 2 | runway | launched | +4,116.608 |
| 2 | runway | reverted to launch (1) | +4,116.697 |
| 2 | runway | reverted to launch (2) | +4,116.573 |
| 2 | runway | quickloaded | +4,116.541 |
| 3 | launchpad | launched | +7,629.018 |
| 3 | launchpad | reverted to launch (1) | +7,629.036 |
| 3 | launchpad | reverted to launch (2) | +7,629.039 |
| 3 | launchpad | quickloaded | +7,628.996 |
| 3 | runway | launched | +4,301.151 |
| 3 | runway | reverted to launch (1) | +4,301.169 |
| 3 | runway | reverted to launch (2) | +4,301.053 |
| 3 | runway | quickloaded | +4,301.193 |

| on | level | arrivals | *Difference*, lowest | *Difference*, highest | spread |
|---|---|---|---|---|---|
| launchpad | 1 | 4 | +2,747.086 | +2,747.179 | 0.093 mm |
| launchpad | 2 | 4 | +4,954.360 | +4,954.464 | 0.104 mm |
| launchpad | 3 | 4 | +7,628.996 | +7,629.039 | 0.043 mm |
| runway | 1 | 4 | +4,063.905 | +4,064.131 | 0.226 mm |
| runway | 2 | 4 | +4,116.541 | +4,116.697 | 0.156 mm |
| runway | 3 | 4 | +4,301.053 | +4,301.193 | 0.139 mm |

In `KSP.log`, this fix takes the KSC out of its sphere at every arrival in flight, 24 times, and puts it back under it
as each flight ends, by a revert, a quickload or *Recover*, 24 times. The first launch and its first revert, stripped
of the rest:

```
[HighLogic]: =========================== Scene Change : From EDITOR to FLIGHT =====================
[NMW/Statics] Kerbin: statics placed in double precision (first one, 'KSC', corrected by 21.02 mm)
[NMW/Statics] [DEBUG] Kerbin static 'KSC': out of its sphere, corrected by 21.02 mm
[NMW/Statics] [DEBUG] Kerbin static 'KSC': back under its sphere
[HighLogic]: =========================== Scene Change : From FLIGHT to FLIGHT =====================
[NMW/Statics] [DEBUG] Kerbin static 'KSC': out of its sphere, corrected by 54.08 mm
[NMW/Statics] [DEBUG] Kerbin static 'KSC': back under its sphere
```

## What the results show

**Each level comes in place below the KSC, wherever the KSC hangs.** With this fix as without it, the menus show the
launchpad and the runway at each of their levels, each upgrade paid for, and the craft stands on the model of that
level: the launchpad 2.2 m higher at the second level than at the first, 2.7 m higher again at the third, the runway
53 and 185 mm higher. With this fix, the KSC is out of its sphere at every arrival, and the launchpad and the runway
stay within 0.104 and 0.226 mm over the four arrivals of a level. Without this mod, they move by 52.6 to 162.5 mm over the
four arrivals of a level, as much as the runway rises from one level to the next. While the test plays, both
logs show no error and the same one exception, as KSP starts: `Terminating stock loader coroutine, this is intended and
not an error`, of KSP Community Fixes.

## Played by a script

The test is played by scripts, through [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): no AI,
nothing but Python 3 and the command line of [CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They
change the KSP install the environment variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under
`saves/`), and ask first: a clean stock install, kept for the tests, is best. They start KSP and quit it themselves.
In [`ksp-auto-tests/ground/statics/automation/`](../../../../../ksp-auto-tests/ground/statics/automation/):

| Step | Folder | Script |
|---|---|---|
| The career game `statics-career`, from `career-with-the-parts`, the rocket put into its `Ships/VAB`, the rover into its `Ships/SPH` | `_setup` | `python setup.py --step 1` |
| The install: without this mod, or with it, its Statics fix at `logLevel = Debug`; the `persistent.sfs` of the game written anew | `facility-levels` | `python setup.py --install career-stock` (or `career-fix`) |
| The test, on the same install | `facility-levels` | `python run.py --install career-stock --log career-stock.log.gz > career-stock.txt` |

`career-stock` and `career-fix` hold the mods of the other pages' `stock` and `fix`, for a game of their own.
`run.py` upgrades the launchpad and the runway and reads their menus through `facility_menu` of KSP-Util-MCPServer,
launches the craft, and prints a raw log: one section per step, one line per reading of the game. From it and the
`KSP.log` of the session, `extract.py` writes the tables of this page, and `validate.py --install career-stock` (or
`career-fix`) checks what this page says of them, one PASS or FAIL per claim: the menus of the launchpad and the runway
at level 1 of 3, then at levels 2 and 3 once upgraded; 24 arrivals, four on each facility at each level, the craft
landed on the launchpad or the runway and at rest; a flight in `KSP.log` for each launch, revert and quickload, no
part exploding; the launchpad more than a metre higher at each level; no warning of this fix, and no error or exception
with it in its stack; without this mod, the launchpad and the runway each moving by more than a tenth of a float step over the arrivals of one level at least; and, with this mod, the KSC taken out of its sphere once in every flight and put back
under it as each flight ends, the launchpad and the runway within half a millimetre over the arrivals of a level, and
the runway higher at each level than at every arrival of the level before. Each script tells how to run it.

The craft, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/statics/non-regression/stock/facility-levels/`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/facility-levels/):

- the craft: [`Diag3-Rocket.craft`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/facility-levels/Diag3-Rocket.craft),
  [`Diag3-Rover.craft`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/facility-levels/Diag3-Rover.craft);
- without this mod: [`career-stock.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/facility-levels/career-stock.txt),
  [`career-stock.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/facility-levels/career-stock.log.gz);
- with this mod: [`career-fix.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/facility-levels/career-fix.txt),
  [`career-fix.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/facility-levels/career-fix.log.gz).
