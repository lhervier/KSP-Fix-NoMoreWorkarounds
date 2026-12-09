# Scene changes

Part of [No More Workarounds](../../../../../README.md#ground), [Statics](../../README.md#non-regression-tests): one
non-regression test, on stock.

**Status: checked on Kerbin and on Earth in Real Solar System.** With this fix, after every way of leaving a flight
and coming back to the craft on the launchpad, the launchpad is where it was, within 0.107 mm on Kerbin and 0.079 mm
on Earth; without it, it moves by 134 to 230 mm on Kerbin and 716 to 1 863 mm on Earth, in three runs. A craft launched
from the VAB stands on the launchpad, one launched from the SPH on the runway, and every building of the space centre
opens.

*Why.* This fix takes the KSC out of its terrain sphere in flight, near a craft, and has to put it back
before every scene change: the next scene, and the next flight, look for it under its sphere
([The fix: the statics](../../the-fix.md)): KSP finds the buildings of the KSC by their place
in the hierarchy below it, and places a new craft on a spawn point that hangs from it, on the launchpad or
on the runway. A craft leaving for another body takes the KSC out of
its reach: it goes back under its sphere on the way, and has to come out again when the player switches
back to a craft near it.

## The test

KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1 and [KSP Diag - Terrain
Height](https://github.com/lhervier/KSP-Diag-TerrainHeight), which reads, under a craft, the first surface a ray
pointed straight down meets, here the launchpad or the runway, and the height KSP computes for the ground at the same
spot. Every figure below is one of its lines: *Difference*, the first minus the second, in millimetres. On Earth, the
same with Real Solar System and what it requires, at the latest version CKAN offers: in the runs below, Real Solar
System 20.2.0.0, Kopernicus 1.0.257, Modular Flight Integrator 1.3.0.0, KSPTextureLoader 1.0.47 and the RSS textures
at 2048.

The career of [Destroyed buildings](destroyed-buildings.md), at the Custom difficulty: the largest starting funds and
science (500 000 and 5 000), funds penalties at 10 %, *Bypass Entry Purchase After Research* on; the Research and
Development at its last level and the nodes the craft below need researched, every other facility at its first level:
[`career-with-the-parts.sfs.zip`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/destroyed-buildings/career-with-the-parts.sfs.zip),
to copy as `persistent.sfs` into a new folder of `saves`, on Kerbin and on Earth alike. In a sandbox game, three of the
buildings of step 3 only show a dialog saying they are closed in that mode: hence the career.
[`Diag3-Rocket.craft`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/scene-changes/Diag3-Rocket.craft)
launched from the space centre onto the launchpad, then, in turn, leaving the flight and coming back to the craft
each time:

1. *Revert to Launch*, twice;
2. a quicksave (F5), then a quickload of it (F9), twice;
3. the space centre: the Astronaut Complex, the Research and Development, Mission Control and the
   Administration, each opened and closed; then the Tracking Station, entered through its building, and
   the craft flown from there;
4. the space centre again, the Vehicle Assembly Building entered through its building, and a launch;
5. *Revert to Vehicle Assembly Building*, and a launch;
6. *Recover*, and a launch from the space centre;
7. *Quit to Main Menu*, and the game loaded back into the flight of the craft;
8. the space centre again, the Space Plane Hangar entered through its building, and
   [`Diag3-Rover.craft`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/scene-changes/Diag3-Rover.craft)
   launched from it onto the runway, its brakes put on at once; the rover then put on a circular
   orbit 100 km above the Mun (`Alt+F12 → Cheats → Set Orbit`; on Earth, the Moon), and the player
   switched back to the craft on the launchpad from the map view (*Switch To*).

That makes eleven arrivals of the craft on the launchpad, with the launch that starts the game, and one of the rover
on the runway. At each one, once the craft lies still and the digits of Diag Terrain Height have stopped moving, Diag
Terrain Height records the launchpad or the runway under it. That is played without this mod, then with it, its
Statics fix at `logLevel = Debug` (the `Statics` node of [the settings](../../../../common/settings.md)): at that
level, `KSP.log` says each time this fix takes a static out of its sphere or puts it back under it.

## The space centre

In the four runs, the same: each building of step 3 opens its screen, closed as that screen, not as a dialog; the
tracking station opens behind the guide of a new career, closed first; the recovery report (in the language of the
install) places the craft on the launchpad:

| building | closed after it |
|---|---|
| AstronautComplex | AstronautComplex |
| RnD | RnD |
| MissionControl | MissionControl |
| Administration | Administration |
| TrackingStation | dialog |
| the recovery report | À Aire de lancement, 100.0% |

## Without this mod

On Kerbin:

| arrival | on | *Difference* | since the arrival on the launchpad before |
|---|---|---|---|
| launched from the space centre | launchpad | +2,695.131 | — |
| reverted to launch (1) | launchpad | +2,857.916 | +162.785 |
| reverted to launch (2) | launchpad | +2,758.288 | -99.629 |
| quickloaded (1) | launchpad | +2,728.153 | -30.135 |
| quickloaded (2) | launchpad | +2,682.201 | -45.951 |
| flown from the tracking station | launchpad | +2,740.129 | +57.928 |
| launched from the VAB | launchpad | +2,740.160 | +0.031 |
| launched after a revert to the VAB | launchpad | +2,774.460 | +34.299 |
| launched after a recovery | launchpad | +2,774.460 | -0.000 |
| loaded after the main menu | launchpad | +2,684.920 | -89.539 |
| the rover launched from the SPH | runway | +4,057.954 | — |
| switched back from the other body | launchpad | +2,824.610 | +139.690 |

| on | arrivals | *Difference*, lowest | *Difference*, highest | spread |
|---|---|---|---|---|
| launchpad | 11 | +2,682.201 | +2,857.916 | 175.715 mm |
| runway | 1 | +4,057.954 | +4,057.954 | 0.000 mm |

On Earth:

| arrival | on | *Difference* | since the arrival on the launchpad before |
|---|---|---|---|
| launched from the space centre | launchpad | +3,212.351 | — |
| reverted to launch (1) | launchpad | +3,552.140 | +339.789 |
| reverted to launch (2) | launchpad | +4,400.746 | +848.606 |
| quickloaded (1) | launchpad | +3,857.796 | -542.950 |
| quickloaded (2) | launchpad | +4,297.880 | +440.084 |
| flown from the tracking station | launchpad | +3,925.206 | -372.673 |
| launched from the VAB | launchpad | +3,900.448 | -24.758 |
| launched after a revert to the VAB | launchpad | +3,614.706 | -285.742 |
| launched after a recovery | launchpad | +3,306.635 | -308.071 |
| loaded after the main menu | launchpad | +3,614.475 | +307.840 |
| the rover launched from the SPH | runway | +4,061.122 | — |
| switched back from the other body | launchpad | +3,384.814 | -229.661 |

| on | arrivals | *Difference*, lowest | *Difference*, highest | spread |
|---|---|---|---|---|
| launchpad | 11 | +3,212.351 | +4,400.746 | 1188.395 mm |
| runway | 1 | +4,061.122 | +4,061.122 | 0.000 mm |

Without this mod, KSP places the KSC again at most arrivals, rounded each time in a different way
([The culprits: the statics](../../the-culprit.md)), by up to a float step and more: 62.5 mm at that distance from
the centre of Kerbin, 500 mm from the centre of Earth. How far the launchpad moves changes from one run to the next.
Played three times, it moved over its eleven arrivals by 175.7, 229.9 and 134.2 mm on Kerbin, and 1 188.4, 715.6 and 1 862.7 mm on Earth, more
than a tenth of a float step every time. The runs above are the first.

## With this mod

On Kerbin:

| arrival | on | *Difference* | since the arrival on the launchpad before |
|---|---|---|---|
| launched from the space centre | launchpad | +2,747.108 | — |
| reverted to launch (1) | launchpad | +2,747.092 | -0.015 |
| reverted to launch (2) | launchpad | +2,747.107 | +0.015 |
| quickloaded (1) | launchpad | +2,747.086 | -0.021 |
| quickloaded (2) | launchpad | +2,747.123 | +0.037 |
| flown from the tracking station | launchpad | +2,747.092 | -0.031 |
| launched from the VAB | launchpad | +2,747.123 | +0.032 |
| launched after a revert to the VAB | launchpad | +2,747.151 | +0.028 |
| launched after a recovery | launchpad | +2,747.151 | -0.000 |
| loaded after the main menu | launchpad | +2,747.193 | +0.042 |
| the rover launched from the SPH | runway | +4,064.068 | — |
| switched back from the other body | launchpad | +2,747.144 | -0.050 |

| on | arrivals | *Difference*, lowest | *Difference*, highest | spread |
|---|---|---|---|---|
| launchpad | 11 | +2,747.086 | +2,747.193 | 0.107 mm |
| runway | 1 | +4,064.068 | +4,064.068 | 0.000 mm |

On Earth:

| arrival | on | *Difference* | since the arrival on the launchpad before |
|---|---|---|---|
| launched from the space centre | launchpad | +3,581.787 | — |
| reverted to launch (1) | launchpad | +3,581.795 | +0.009 |
| reverted to launch (2) | launchpad | +3,581.766 | -0.029 |
| quickloaded (1) | launchpad | +3,581.804 | +0.038 |
| quickloaded (2) | launchpad | +3,581.742 | -0.063 |
| flown from the tracking station | launchpad | +3,581.816 | +0.074 |
| launched from the VAB | launchpad | +3,581.741 | -0.075 |
| launched after a revert to the VAB | launchpad | +3,581.820 | +0.079 |
| launched after a recovery | launchpad | +3,581.819 | -0.002 |
| loaded after the main menu | launchpad | +3,581.779 | -0.039 |
| the rover launched from the SPH | runway | +3,861.221 | — |
| switched back from the other body | launchpad | +3,581.760 | -0.019 |

| on | arrivals | *Difference*, lowest | *Difference*, highest | spread |
|---|---|---|---|---|
| launchpad | 11 | +3,581.741 | +3,581.820 | 0.079 mm |
| runway | 1 | +3,861.221 | +3,861.221 | 0.000 mm |

Only the statics within reach of the craft are taken out: on Kerbin, the KSC alone, the Island Airfield, 33 km away,
staying under its sphere; on Earth, the KSC and the tracking station of Cape Canaveral. In `KSP.log`, this fix takes
the KSC out of its sphere once in each of the twelve flights, and puts it back under it once before each of the
eleven scene changes that leave a flight; the last flight ends as the script quits KSP. Before the switch back from
the other body, the KSC is already under its sphere: it went back as soon as the rover reached the Mun, out of its
reach. It comes out again once the flight is open on the craft on the launchpad. On Kerbin, stripped of the rest:

```
[HighLogic]: =========================== Scene Change : From EDITOR to FLIGHT =====================
setting new dominant body: Kerbin
[NMW/Statics] [DEBUG] Kerbin static 'KSC': out of its sphere, corrected by 71.41 mm
setting new dominant body: Mun
[NMW/Statics] [DEBUG] Kerbin static 'KSC': back under its sphere
[HighLogic]: =========================== Scene Change : From FLIGHT to FLIGHT =====================
setting new dominant body: Kerbin
[NMW/Statics] [DEBUG] Kerbin static 'KSC': out of its sphere, corrected by 15.42 mm
```

## What the results show

**The KSC comes back to the same place, whichever way the flight was left.** With this fix, the launchpad stays
within 0.107 mm on Kerbin and 0.079 mm on Earth over its eleven arrivals, the switch back from the other body
included; without it, it moves by up to 230 mm on Kerbin and 1 863 mm on Earth, in three runs. With this fix as without
it, every building of the space centre opens and closes, the recovery report places the craft on the launchpad, and
a craft launched from the SPH stands on the runway, a metre and more above the ground KSP computes.

While the test plays, none of the errors or exceptions of the four logs has this fix in its stack, and the logs with
it show none that the logs without it do not show: the exception of KSP Community Fixes as KSP starts (`Terminating
stock loader coroutine, this is intended and not an error`); 18 `NullReferenceException` of KSP Community Fixes as the
pointer passes over a part in the map view (`BlockMapViewPartClick`), in every log; and, on Earth, errors of Real
Solar System as it loads (materials without a property, the launch sites of Making History it does not place). Once
the script has asked KSP to quit, the two runs without this fix show a `NullReferenceException` of the tooltip of a
crew hatch (`CrewHatchController.HideTooltip`), and the two runs on Earth an error of Kopernicus
(`PQSMod_OnDemandHandler` inactive).

Leaving the space centre within its first frames loses the anchor of its camera for the rest of the
session, a bug of the game without this fix, which a script going straight on would trigger:
KSP-Util-MCPServer hands the script back at the space centre only once its camera has taken its place.

## Played by a script

The test is played by scripts, through [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): no AI,
nothing but Python 3 and the command line of [CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They
change the KSP install the environment variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under
`saves/`), and ask first: a clean stock install, kept for the tests, is best. They start KSP and quit it themselves.
In [`ksp-auto-tests/ground/statics/automation/`](../../../../../ksp-auto-tests/ground/statics/automation/):

| Step | Folder | Script |
|---|---|---|
| The career games `statics-career` and `statics-rss-career`, from `career-with-the-parts`, the rocket put into their `Ships/VAB`, the rover into their `Ships/SPH` | `_setup` | `python setup.py --step 1` |
| The install: on Kerbin or on Earth, without this mod, or with it, its Statics fix at `logLevel = Debug`; the `persistent.sfs` of the game written anew | `scene-changes` | `python setup.py --install career-stock` (or `career-fix`, `rss-career-stock`, `rss-career-fix`) |
| The test, on the same install | `scene-changes` | `python run.py --install career-stock --log career-stock.log.gz > career-stock.txt` |

`career-stock` and `career-fix` hold the mods of the other pages' `stock` and `fix`, `rss-career-stock` and
`rss-career-fix` those of `rss-stock` and `rss-fix`, each pair for a career game of its own. `run.py` launches the
craft, opens the buildings, puts the rover around the other body and switches back through KSP-Util-MCPServer, and
prints a raw log: one section per step, one line per reading of the game. From it and the `KSP.log` of the session,
`extract.py` writes the tables of this page, and `validate.py --install career-stock` (or the other three) checks
what this page says of them, one PASS or FAIL per claim: a flight in `KSP.log` for each of the twelve arrivals; the
four buildings each opened and closed as their screen, the tracking station entered, the craft recovered at 100 %;
twelve arrivals in the order of the protocol, the craft landed on the launchpad or the runway of the home body and at
rest; at each arrival on the launchpad, the craft within a kilometre of the first spawn point of the launchpad, where
the KSC of the home body places it (on Earth, at Cape Canaveral, where Kopernicus moves the KSC for Real Solar System:
[The KSC moved by Real Solar System](../kopernicus/the-ksc-moved-by-real-solar-system.md)); no warning of this fix, and no error or exception with it in its stack; without this mod, the launchpad moving
by more than a tenth of a float step over its arrivals; and, with this mod, the KSC taken out of its sphere once in
every flight and put back under it before each scene change, already back once the rover reached the other body,
only the statics within reach taken out, and the launchpad within half a millimetre over its arrivals. Each script
tells how to run it.

The craft, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/statics/non-regression/stock/scene-changes/`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/scene-changes/):

- the craft: [`Diag3-Rocket.craft`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/scene-changes/Diag3-Rocket.craft),
  [`Diag3-Rover.craft`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/scene-changes/Diag3-Rover.craft);
- on Kerbin, without this mod: [`career-stock.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/scene-changes/career-stock.txt),
  [`career-stock.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/scene-changes/career-stock.log.gz);
- on Kerbin, with this mod: [`career-fix.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/scene-changes/career-fix.txt),
  [`career-fix.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/scene-changes/career-fix.log.gz);
- on Earth, without this mod: [`rss-career-stock.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/scene-changes/rss-career-stock.txt),
  [`rss-career-stock.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/scene-changes/rss-career-stock.log.gz);
- on Earth, with this mod: [`rss-career-fix.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/scene-changes/rss-career-fix.txt),
  [`rss-career-fix.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/scene-changes/rss-career-fix.log.gz).
