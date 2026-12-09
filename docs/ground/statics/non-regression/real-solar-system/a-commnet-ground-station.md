# Real Solar System: a CommNet ground station

Part of [No More Workarounds](../../../../../README.md#ground), [Statics](../../README.md#non-regression-tests): one
non-regression test, on Real Solar System.

**Status: checked on Earth, no problem — the CommNet ground station of Kourou, added by Real Solar System, is taken
out of its sphere when a craft comes within 27.5 km of it and put back as the flight is left, without error, and
CommNet keeps linking the craft to it.** The length of that link follows the craft alone, within 0.02 m, as it does
without this mod: it goes down by the distance the craft drives, across the moment this fix takes the station out,
and holds still while the craft stands.

## Why

Kopernicus lets a planet pack add statics of its own to a body: a `City2` node in the `Mods` of a body's
`PQS` builds a stock `PQSCity2` under the body's terrain sphere (`Configuration/ModLoader/City2.cs`), the
kind of static the sites of Making History are. A `City2Extended` node builds a `PQSCity2Extended`, which
overrides only `OnSetup` and `OnUpdateFinished`, both calling the stock ones first, so the patches of this
fix on the methods of `PQSCity2` run on it too.

Real Solar System adds 63 of them to Earth (`RSS_CommNet_Stations.cfg`): its CommNet ground stations, such
as Woomera, Jiuquan or Kourou, each with `commnetStation = True`. In flight, this fix takes such a static out
of its sphere as it does the KSC ([The fix: the statics](../../the-fix.md)): when a craft comes within
27.5 km of it, that is the largest distance at which KSP keeps a craft loaded, 22.5 km, plus 5 km for the
extent of the largest statics. It puts it back under its sphere beyond 30.25 km, 10 % farther, when the
flight scene closes, or when the body's terrain sphere is turned off.

## What a player sees of it

Nothing on screen. The model Real Solar System gives these stations, `BUILTIN/Dish` at a tenth of its size,
turns out to be a tiny part of about 6 × 7 × 6 cm, and the station of Kourou stands 0.9 m below the ground
around it. What shows it is the craft's CommNet link: in the part action window of a crewed cabin, under
*Command*, the distance of the first hop of the signal is the distance to the station, the nearest one.
That window does not refresh by itself: close it and open it again to read the distance anew.

That distance shows that CommNet still finds the station, not where the station stands: CommNet places a
ground station from the latitude, longitude and altitude it read once, when the station was created
(`CommNetHome.CreateNode`), and works out its position from them at every update of the network
(`CommNetHome.OnNetworkPreUpdate`), whatever the static it belongs to does afterwards. Where the station's own object stands is not at stake
here: no player sees it or touches it, and CommNet, the one thing it does for a player, does not use it.

## The test

KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1, [Real Solar
System](https://github.com/KSP-RO/RealSolarSystem) and what it requires (Kopernicus, Modular Flight Integrator,
KSPTextureLoader, the RSS textures at 2048) at the latest version CKAN offers (Real Solar System 20.2.0.0 and Kopernicus
1.0.257 in the runs below). With this mod, its Statics fix runs at `logLevel = Debug`, so that `KSP.log` says when it
takes a static out of its sphere and puts it back.

The save, [`statics-a-commnet-ground-station-earth.sfs.zip`](../../../../../ksp-auto-tests/ground/statics/non-regression/real-solar-system/a-commnet-ground-station/statics-a-commnet-ground-station-earth.sfs.zip): a rover on Earth, landed at latitude
5.23899°, longitude −53.01984°, facing east, 27.83 km due west of the ground station of Kourou (latitude 5.23938°,
longitude −52.768487°), so a little beyond the 27.5 km at which this fix takes the station out. It was made by hand,
in four steps: a rover launched from the launch site of Kourou, which [KSCSwitcher](https://github.com/KSP-RO/KSCSwitcher)
offers with Real Solar System; moved about 28.9 km due west with `Alt+F12 → Cheats → Set Position`; driven north, near
the latitude of the station, then east to 27.83 km; saved. Without KSCSwitcher, the KSC goes back to Cape Canaveral
when the save is loaded, and the station of Kourou is the only static near the rover.

1. The save is loaded, and the rover read once it lies still: where it stands, and the length of its first CommNet
   hop, the distance the part action window of its cabin shows under *Command*, rounded there to 100 m.
2. The rover drives due east at 2 m/s and is read the same way 27.6 km, 27.4 km and 27.3 km from the station: either
   side of 27.5 km, 100 m from it, then the end.
3. It stands 30 seconds, and is read again.
4. The game leaves the flight for the space centre.

Each reading also notes the time of day, with which `KSP.log` stamps its lines: it places the reading among the lines
of this fix, and so says whether the station was out of its sphere then. The distance from the rover to the station
is worked out from their latitudes and longitudes.

That is played without this mod, then with it.

## Without this mod

| reading | the rover from the station | the first hop | the first hop minus that | the station |
|---|---|---|---|---|
| the save loaded | 27,833.1 m | 27,833.1 m | +0.05 m | under its sphere |
| driven to 27.6 km | 27,601.8 m | 27,601.9 m | +0.06 m | under its sphere |
| driven to 27.4 km | 27,401.9 m | 27,401.9 m | +0.07 m | under its sphere |
| driven to 27.3 km | 27,326.5 m | 27,326.6 m | +0.07 m | under its sphere |
| standing 30 s | 27,326.5 m | 27,326.6 m | +0.07 m | under its sphere |

| what | value |
|---|---|
| drives stopped, the rover thrown by the ground (ran away) | driven to 27.3 km, at 27,326.5 m |
| the drive after the ground threw the rover | driven to 27.3 km: stalled 26.5 m short, upside down (roll -179.8°) |
| stops reached after the ground threw the rover | driven to 27.3 km |

The first hop is the distance to the station, give or take a few hundredths of a metre, the same at every reading: it
goes down by the distance driven, and holds still while the rover stands. Nothing takes the station out of its sphere.

On the way to 27.3 km, about 500 m from where the save was loaded, KSP moves the floating origin back onto the rover,
and the ground of Earth, placed through floats, comes back elsewhere under it (see [Terrain](../../../terrain/README.md)):
the rover is thrown, at 9 to 13 m/s, and the drive stops. That is a result of its own, shown here, not something this
test checks: once the rover lies still, it is driven on, and where it ends is read all the same. In the run above it
came down upside down and stalled, 26.5 m short of its last stop, which it read from where it lay. The ground threw
the rover in each of the four runs without this mod: twice it came down upside down there, once it came down on its
wheels and reached the stop, and once, in a first version of the script, the run stopped there. With this mod, never.

## With this mod

| reading | the rover from the station | the first hop | the first hop minus that | the station |
|---|---|---|---|---|
| the save loaded | 27,833.1 m | 27,833.4 m | +0.29 m | under its sphere |
| driven to 27.6 km | 27,601.8 m | 27,602.1 m | +0.30 m | under its sphere |
| driven to 27.4 km | 27,401.8 m | 27,402.1 m | +0.31 m | out of it |
| driven to 27.3 km | 27,301.8 m | 27,302.1 m | +0.31 m | out of it |
| standing 30 s | 27,301.8 m | 27,302.1 m | +0.31 m | out of it |

| what | value |
|---|---|
| taken out of its sphere | between driven to 27.6 km and driven to 27.4 km |
| corrected by | 937.79 mm |
| put back under its sphere | as the flight is left |

`KSP.log` shows the station taken out once, on the way from 27.6 to 27.4 km:

```
[NMW/Statics] [DEBUG] Earth static 'LaunchSiteTrackingStation': out of its sphere, corrected by 937.79 mm
```

The name is that of every ground station of Real Solar System; Kourou is the only one within reach, and no other
static of Earth is taken out. The correction is how far the station's rounded position was from where it belongs, and
changes from one session to the next with the floating origin: 726.67 and 811.59 mm in two other sessions. The
station is put back once, as the game leaves the flight:

```
[NMW/Statics] [DEBUG] Earth static 'LaunchSiteTrackingStation': back under its sphere
```

The first hop behaves as without this mod: the distance to the station at every reading, within 0.02 m over the run,
before and after the station is taken out, and still to 0.001 m while the rover stands. The few tenths of a metre
between the two differ from one session to the next, with or without this mod (−0.6 to +0.9 m): CommNet places the
station once, when it creates it. No error or exception of `KSP.log` has this mod in its stack.

## What the results show

**CommNet does not see this fix taking its station out.** CommNet links the craft to where it placed the station when
it created it, and this fix moves only the station's object, which CommNet does not use: the first hop is the same,
reading for reading, with this mod and without it.

*Not covered:* a static added by a planet pack that a player sees or touches, with a real model or colliders, where
this fix would also have to keep the static in its place: none is known so far; and the station put back beyond
30.25 km while driving away (here, only as the flight is left).

## Played by a script

The test is played by scripts, through [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): no AI,
nothing but Python 3 and the command line of [CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods, those of
other authors at the latest version it offers on the day of the run. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock install,
kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/statics/automation/`](../../../../../ksp-auto-tests/ground/statics/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `statics-rss`, and the save put into it | `_setup` | `python setup.py --step 1` |
| The install: Real Solar System, without this mod or with it, its Statics fix at `logLevel = Debug` | `a-commnet-ground-station` | `python setup.py --install rss-stock` (or `rss-fix`) |
| The test, on the same install | `a-commnet-ground-station` | `python run.py --install rss-stock --log rss-stock.log.gz > rss-stock.txt` |

`run.py` prints a raw log: one section per reading, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables of this page, and `validate.py --install rss-stock` (or `rss-fix`) checks what
this page says of them, one PASS or FAIL per claim: every reading made, the rover at rest, linked by CommNet, each stop
within 5 m of its distance but one reached after the ground threw the rover, shown and not judged; the first hop the distance to the station within 1 m at every reading, still within 0.1 m
while the rover stands; without this mod, no static taken out; with it, the station under its sphere beyond 27.5 km and
out of it within, taken out once, put back once as the flight is left, no other static taken out, and no drive stopped
by the ground throwing the rover; and no error or exception with this mod in its stack. Each script tells how to run
it.

The save, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/statics/non-regression/real-solar-system/a-commnet-ground-station/`](../../../../../ksp-auto-tests/ground/statics/non-regression/real-solar-system/a-commnet-ground-station/):

- the save: [`statics-a-commnet-ground-station-earth.sfs.zip`](../../../../../ksp-auto-tests/ground/statics/non-regression/real-solar-system/a-commnet-ground-station/statics-a-commnet-ground-station-earth.sfs.zip);
- without this mod: [`rss-stock.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/real-solar-system/a-commnet-ground-station/rss-stock.txt), [`rss-stock.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/real-solar-system/a-commnet-ground-station/rss-stock.log.gz);
- with this mod: [`rss-fix.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/real-solar-system/a-commnet-ground-station/rss-fix.txt), [`rss-fix.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/real-solar-system/a-commnet-ground-station/rss-fix.log.gz).
