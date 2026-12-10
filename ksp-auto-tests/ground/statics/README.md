# The runs: Statics

Part of [No More Workarounds](../../../README.md#ground), [Ground](../../../docs/ground/README.md),
[Statics](../../../docs/ground/statics/README.md): the saves, the scripts and the `KSP.log` of every session
([filtered](../../common/ground/README.md)), without this fix and with it. The scripts are in
[`automation/`](automation).

## The runway protocol

[Checking the statics: loading the same save](../../../docs/ground/statics/checking/loading.md), played by the scripts
of [`automation/`](automation), on the model of every page "played by a script": `automation/_setup/setup.py` makes
the game `statics` and the saves (steps 1 to 3), `automation/loading/` holds `setup.py`, `run.py`, `extract.py` and
`validate.py`, and `statics.py` what they share. Four installs: `stock` and `fix` (`automation/mods-stock.txt`,
`mods-fix.txt`) on Kerbin, `kk-stock` and `kk-fix` on the Mun, with Kerbal Konstructs, the two files of its runway
merged into `GameData` (and those of the launch pad of [the time warp flyover](#the-time-warp-flyover-protocol), 200 km
away), and KSP Diag - Colliders. The page tells how to run them.

In [`checking/loading/`](checking/loading):

- the saves made by hand: [`statics-loading-kerbin.sfs.zip`](checking/loading/statics-loading-kerbin.sfs.zip), two
  identical craft, one on the grass beside the runway of the KSC and one on the runway, 152 m apart;
  [`statics-loading-mun.sfs.zip`](checking/loading/statics-loading-mun.sfs.zip), the same on the Mun, one craft on a
  runway placed by [Kerbal Konstructs](https://github.com/KSP-RO/Kerbal-Konstructs) and one on the ground 42 m away,
  made by [Making the save on the Mun](../../../docs/ground/statics/checking/making-the-mun-save.md); the runway itself
  in the two files of
  [`statics-loading-mun/GameData/KerbalKonstructs/NewInstances/`](checking/loading/statics-loading-mun/GameData/KerbalKonstructs/NewInstances/);
- the saves made again with this fix, which the runs load:
  [`statics-loading-save-again-kerbin.sfs.zip`](checking/loading/statics-loading-save-again-kerbin.sfs.zip),
  [`statics-loading-save-again-mun.sfs.zip`](checking/loading/statics-loading-save-again-mun.sfs.zip), with the raw log
  and the `KSP.log` of the steps that made them: [`kerbin-save-again.txt`](checking/loading/kerbin-save-again.txt),
  [`.log.gz`](checking/loading/kerbin-save-again.log.gz), [`mun-save-again.txt`](checking/loading/mun-save-again.txt),
  [`.log.gz`](checking/loading/mun-save-again.log.gz);
- the runs, a raw log and a `KSP.log` per install: `loads-stock`, `loads-fix`, `loads-kk-stock`, `loads-kk-fix`
  (`.txt`, `.log.gz`).

## On the runway, while the world moves

[Checking the statics: driving on while the world moves](../../../docs/ground/statics/checking/driving.md), played by
the scripts of [`automation/driving/`](automation/driving), on `stock` and `fix`, with KSP Diag - Floating Origin
added to both installs. No save: `run.py` launches
[`Diag2-Rover`](checking/driving/Diag2-Rover.craft) onto the runway of the KSC (`automation/_setup/setup.py`, step 1,
puts it into the game `statics`). In [`checking/driving/`](checking/driving), the raw log and the `KSP.log` of each
run: `shifts-stock`, `shifts-fix` (`.txt`, `.log.gz`). Earth is under [On Real Solar System](#on-real-solar-system).

## The launch pad protocol

[Checking the culprit: launching from a launch pad of Making History](../../../docs/ground/statics/checking/launch-pad.md),
played by the scripts of [`automation/launch-pad/`](automation/launch-pad), on `stock` and `fix`, in an install with
the Making History expansion. No save: `run.py` launches [`Capsule.craft`](checking/launch-pad/Capsule.craft), a Mk1
command pod on an FL-T100 tank, from the Desert Launch Site, in six sessions of KSP, one launch each
(`automation/_setup/setup.py`, step 1, puts it into the game `statics`). In [`checking/launch-pad/`](checking/launch-pad),
the raw log of each run and the `KSP.log` of its six sessions, one after the other: `launches-stock`, `launches-fix`
(`.txt`, `.log.gz`).

## The altitude where KSP turns the body

[A static turning with its body](../../../docs/ground/statics/non-regression/stock/a-static-turning-with-its-body.md),
played by the scripts of [`automation/a-static-turning-with-its-body/`](automation/a-static-turning-with-its-body), on
the stock system on `stock` and `fix`, in the game `statics`; in Real Solar System on `rss-stock` and `rss-fix`, in
the game `statics-rss`; with Outer Planets Mod on `opm-stock` and `opm-fix` (`automation/mods-opm-stock.txt`,
`mods-opm-fix.txt`: the mods of `stock` and `fix`, Outer Planets Mod and what it requires at the latest version CKAN
offers), in a sandbox game of their own, `statics-opm`, which `automation/_setup/setup.py`, step 1, makes from the same
save as `statics`. On the installs with this mod, the `setup.py` of the page sets the Statics fix at
`logLevel = Debug`, so that `KSP.log` says when a static goes out of its sphere and back under it. No save: `run.py`
launches [`Diag2-Rover`](non-regression/stock/a-static-turning-with-its-body/Diag2-Rover.craft) onto the runway, then
moves it from orbit to orbit with Set Orbit, body by body, and reads the *Frame* column of KSP Diag - Floating Origin,
down to the altitude above which KSP turns the body rather than the world. In
[`non-regression/stock/a-static-turning-with-its-body/`](non-regression/stock/a-static-turning-with-its-body), the raw
log and the `KSP.log` of each run: `stock`, `fix`, `rss-stock`, `rss-fix`, `opm-stock`, `opm-fix` (`.txt`,
`.log.gz`).

## The scene changes protocol

[Scene changes](../../../docs/ground/statics/non-regression/stock/scene-changes.md), played by the scripts of
[`automation/scene-changes/`](automation/scene-changes), on Kerbin on `career-stock` and `career-fix`, in the career
game `statics-career` of [destroyed buildings](#the-destroyed-buildings-protocol), and on Earth on `rss-career-stock`
and `rss-career-fix`, the mods of `rss-stock` and `rss-fix`, in a career game of their own, `statics-rss-career`,
which `automation/_setup/setup.py`, step 1, makes from the same
[`career-with-the-parts.sfs.zip`](non-regression/stock/destroyed-buildings/career-with-the-parts.sfs.zip) (in a
sandbox, three buildings of the space centre only show a dialog saying they are closed);
[`Diag3-Rocket.craft`](non-regression/stock/scene-changes/Diag3-Rocket.craft) in their `Ships/VAB` and
[`Diag3-Rover.craft`](non-regression/stock/scene-changes/Diag3-Rover.craft) in their `Ships/SPH`; the `setup.py` of
the page writes the `persistent.sfs` anew, and with this mod sets the Statics fix at `logLevel = Debug`, so that
`KSP.log` says when the KSC goes out of its sphere and back under it. `run.py` launches the rocket onto the launchpad,
then leaves the flight and comes back to it every way the page lists (reverts, quickloads, the buildings of the space
centre and the tracking station, the VAB, a recovery, the main menu), and launches the rover from the SPH onto the
runway, puts it around the Mun (on Earth, the Moon) and switches back to the rocket: eleven arrivals on the
launchpad, one on the runway. In [`non-regression/stock/scene-changes/`](non-regression/stock/scene-changes), the raw
log and the `KSP.log` of each run: `career-stock`, `career-fix`, `rss-career-stock`, `rss-career-fix` (`.txt`,
`.log.gz`). The runs on Earth also check
[The KSC moved by Real Solar System](../../../docs/ground/statics/non-regression/kopernicus/the-ksc-moved-by-real-solar-system.md),
which has no script of its own: the craft on the launchpad where Kopernicus moves the KSC for Real Solar System.

## The destroyed buildings protocol

[Destroyed buildings](../../../docs/ground/statics/non-regression/stock/destroyed-buildings.md), played by the scripts
of [`automation/destroyed-buildings/`](automation/destroyed-buildings), on `career-stock` and `career-fix`: the mods of
`stock` and `fix`, in the career game `statics-career`, which `automation/_setup/setup.py`, step 1, makes from
[`career-with-the-parts.sfs.zip`](non-regression/stock/destroyed-buildings/career-with-the-parts.sfs.zip) (a new career
at the Custom difficulty, the Research and Development at its last level and the nodes of the craft researched),
[`VAB-Fairing.craft`](non-regression/stock/destroyed-buildings/VAB-Fairing.craft) and
[`Diag3-Rocket.craft`](non-regression/stock/destroyed-buildings/Diag3-Rocket.craft) in its `Ships/VAB`,
[`Diag3-Rover.craft`](non-regression/stock/destroyed-buildings/Diag3-Rover.craft) in its `Ships/SPH`; the `setup.py`
of the page writes its `persistent.sfs` anew, and on `career-fix` sets the Statics fix at `logLevel = Debug`, so that
`KSP.log` says when the KSC goes out of its sphere and back under it. `run.py` drops VAB-Fairing onto the VAB twice
(three drops at most each time, until the VAB collapses), launches the rover from the SPH onto the runway around the
VAB in ruins, saves and loads the game again, repairs the VAB and launches the rocket from it; three arrivals on the
launchpad, two on the runway, the VAB read in flight and in its menu (`list_buildings`, `facility_menu`). In
[`non-regression/stock/destroyed-buildings/`](non-regression/stock/destroyed-buildings), the raw log and the `KSP.log`
of each run: `career-stock`, `career-fix` (`.txt`, `.log.gz`).

## The facility levels protocol

[Facility levels](../../../docs/ground/statics/non-regression/stock/facility-levels.md), played by the scripts of
[`automation/facility-levels/`](automation/facility-levels), on `career-stock` and `career-fix`, in the career game
`statics-career` of [destroyed buildings](#the-destroyed-buildings-protocol), the launchpad and the runway at their
first level; [`Diag3-Rocket.craft`](non-regression/stock/facility-levels/Diag3-Rocket.craft) in its `Ships/VAB` and
[`Diag3-Rover.craft`](non-regression/stock/facility-levels/Diag3-Rover.craft) in its `Ships/SPH`; the `setup.py` of the
page writes its `persistent.sfs` anew, and on `career-fix` sets the Statics fix at `logLevel = Debug`, so that
`KSP.log` says when the KSC goes out of its sphere and back under it. At each of the three levels, the second and the
third upgraded from the menus (`facility_menu`), `run.py` launches the rocket onto the launchpad and the rover onto the
runway, reverts each twice, saves and loads the game again, and recovers it: four arrivals on each facility at each
level, 24 in all. In [`non-regression/stock/facility-levels/`](non-regression/stock/facility-levels), the raw log and
the `KSP.log` of each run: `career-stock`, `career-fix` (`.txt`, `.log.gz`).

## The time warp protocol

[Time warp](../../../docs/ground/statics/non-regression/stock/time-warp.md#on-the-ground), on the ground, and [The
lights of the KSC](../../../docs/ground/statics/non-regression/stock/the-lights-of-the-ksc.md), played by the scripts of
[`automation/time-warp-on-the-ground/`](automation/time-warp-on-the-ground), on `stock` and `fix`; on `fix`, its
`setup.py` sets the Statics fix at `logLevel = Debug`, so that `KSP.log` says when the KSC goes out of its sphere and
back under it. No save: `run.py`
launches [`Diag2-Rover`](non-regression/stock/time-warp/Diag2-Rover.craft) onto the runway of the KSC
(`automation/_setup/setup.py`, step 1, puts it into the game `statics`), warps three days at 100 000×, then *Warp To*
the night and the next noon at the KSC; four readings, and a screenshot of the lights at night and at noon, which
`extract.py --images` puts next to the page of the lights. In
[`non-regression/stock/time-warp/`](non-regression/stock/time-warp), the raw log and the `KSP.log` of each run:
`on-the-ground-stock`, `on-the-ground-fix` (`.txt`, `.log.gz`).

## The map view protocol

[The map view](../../../docs/ground/statics/non-regression/stock/the-map-view.md), played by the scripts of
[`automation/the-map-view/`](automation/the-map-view), on `stock` and `fix`; on `fix`, its `setup.py` sets the Statics
fix at `logLevel = Debug`. No save: `run.py` launches the rover of [the time warp protocol](#the-time-warp-protocol)
onto the runway of the KSC, then opens the map three times for ten seconds, the deck under the rover read before,
about once a second while the map is open, and after it is closed; on `fix`, `KSP.log` says that the KSC, taken out
of its sphere as the rover arrives, is neither put back under it nor taken out again as the map opens or closes. In
[`non-regression/stock/the-map-view/`](non-regression/stock/the-map-view), the raw log and the `KSP.log` of each run:
`stock`, `fix` (`.txt`, `.log.gz`).

## The time warp flyover protocol

[Time warp](../../../docs/ground/statics/non-regression/stock/time-warp.md#in-flight-low-over-a-static), in flight,
played by the scripts of [`automation/time-warp-in-flight/`](automation/time-warp-in-flight), on `kk-stock` and
`kk-fix`; on `kk-fix`, its `setup.py` sets the Statics fix at `logLevel = Debug`, so that `KSP.log` says when the launch
pad goes out of its sphere and back under it. The save,
[`statics-time-warp-mun.sfs.zip`](non-regression/stock/time-warp/statics-time-warp-mun.sfs.zip), made by hand: a
capsule landed on a launch pad Kerbal Konstructs places near the highest point of the Mun's equator, whose two files,
in [`non-regression/stock/time-warp/statics-time-warp-mun/`](non-regression/stock/time-warp/statics-time-warp-mun),
the setup of `kk-stock` and `kk-fix` merges into `GameData` (`automation/_setup/setup.py`, step 1, puts the save into
the game `statics`). `run.py` reads the capsule, launches
[`Diag2-Rover`](non-regression/stock/time-warp/Diag2-Rover.craft) onto the runway of the KSC, puts it on a low orbit
of the Mun, warps at 10× as it passes over the capsule, then *Switch To* the capsule and reads it again. In
[`non-regression/stock/time-warp/`](non-regression/stock/time-warp), the raw log and the `KSP.log` of each run:
`in-flight-kk-stock`, `in-flight-kk-fix` (`.txt`, `.log.gz`).

## The ground station of Kerbal Konstructs protocol

[Kerbal Konstructs: a ground station opened in flight](../../../docs/ground/statics/non-regression/kerbal-konstructs/a-ground-station-opened-in-flight.md),
played by the scripts of [`automation/a-ground-station-opened-in-flight/`](automation/a-ground-station-opened-in-flight),
on `kk-career-stock` and `kk-career-fix` (`automation/mods-kk-career-stock.txt`, `mods-kk-career-fix.txt`: the mods of
`kk-stock` and `kk-fix`), in the career game `statics-kk-career`, which `automation/_setup/setup.py`, step 1, makes from
the save of the page and puts that save into; the `setup.py` of the page writes it anew, and on `kk-career-fix` sets the
Statics fix at `logLevel = Debug`, so that `KSP.log` says when a static goes out of its sphere and back under it. The
save, [`statics-a-ground-station-opened-in-flight.sfs.zip`](non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/statics-a-ground-station-opened-in-flight.sfs.zip),
made by hand: a Mk1 pod on the launchpad. The station, a water tower of Kerbal Konstructs 31 m east of it, closed, is in
the two files of
[`non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/station/`](non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/station),
which the setup of those two installs alone merges into `GameData`. `run.py` reads the pod's CommNet link, clicks the
tower, found on screen by `locate_static`, then the button *Open* of the facility manager of Kerbal Konstructs, and
reads the link again. In
[`non-regression/kerbal-konstructs/a-ground-station-opened-in-flight/`](non-regression/kerbal-konstructs/a-ground-station-opened-in-flight),
the raw log and the `KSP.log` of each run: `kk-career-stock`, `kk-career-fix` (`.txt`, `.log.gz`).

## The campaigns of BurstPQS

[BurstPQS: the campaigns, the statics](../../../docs/ground/statics/non-regression/burst-pqs/the-campaigns.md): five
protocols of the pages above played again with [BurstPQS](https://github.com/Phantomical/BurstPQS) installed, by the
scripts of `automation/the-campaigns-loading/`, `-driving/`, `-time-warp-in-flight/`, `-facility-levels/` and
`-scene-changes/`, each with the claims of its page. Six installs: `burstpqs-stock` and `burstpqs-fix`
(`automation/mods-burstpqs-stock.txt`, `mods-burstpqs-fix.txt`: the mods of `stock` and `fix`, BurstPQS and what it
requires, Kopernicus and KSPBurst among them, at the latest version CKAN offers) in the game `statics`, for loading on
Kerbin and driving; `burstpqs-kk-stock` and `burstpqs-kk-fix` (the same and the mods of `kk-stock`, the files of the
runway and of the launch pad of Kerbal Konstructs merged into `GameData`) in the same game, for loading on the Mun and
time warp in flight; `burstpqs-career-stock` and `burstpqs-career-fix` in the career game `statics-career`, for facility
levels and scene changes. The `setup.py` of time warp, facility levels and scene changes sets the Statics fix at
`logLevel = Debug` on the installs with this fix, as on their pages. In
[`non-regression/burst-pqs/the-campaigns/`](non-regression/burst-pqs/the-campaigns):

- the saves: `statics-the-campaigns-loading-kerbin` and `-loading-mun`, copies of the saves the loading page loads as
  published (made again with this fix by its `_setup`), and `statics-the-campaigns-time-warp-mun`, a copy of the save of
  the time warp flyover (`.sfs.zip`); the craft: `Diag2-Rover`, `Diag3-Rocket` and `Diag3-Rover` (`.craft`), copies of
  those of the pages, which `automation/_setup/setup.py`, step 1, puts into the games;
- the runs, a raw log and a `KSP.log` per install: `loads-burstpqs-stock`, `loads-burstpqs-fix`,
  `loads-burstpqs-kk-stock`, `loads-burstpqs-kk-fix`, `shifts-burstpqs-stock`, `shifts-burstpqs-fix`,
  `in-flight-burstpqs-kk-stock`, `in-flight-burstpqs-kk-fix`, `levels-burstpqs-career-stock`,
  `levels-burstpqs-career-fix`, `scenes-burstpqs-career-stock`, `scenes-burstpqs-career-fix` (`.txt`, `.log.gz`).

## With Kerbal Konstructs

KSP 1.12.5 with the Making History expansion, Harmony, ModuleManager, KSP Community Fixes 1.41.1,
[Kerbal Konstructs](https://github.com/KSP-RO/Kerbal-Konstructs) 1.12.3 and CustomPreLaunchChecks 1.8.1,
which it requires, no instrument, this fix at `logLevel = Debug`.

- [`kk-group-editor-fix.log.gz`](limits/kerbal-konstructs/the-group-editor/kk-group-editor-fix.log.gz) — `non-reg-runway-mune-kk.sfs`, its
  runway in `GameData/KerbalKonstructs/NewInstances`: the group moved with the gizmo of the group editor,
  saved with *Save&Close*, then the save loaded again. Read in
  [Kerbal Konstructs: the group editor](../../../docs/ground/statics/limits/kerbal-konstructs/the-group-editor.md).

## With Kopernicus

KSP 1.12.5 with the Making History expansion, Harmony, ModuleManager, KSP Community Fixes 1.41.1 and
[Real Solar System](https://github.com/KSP-RO/RealSolarSystem) 20.1.3.0 with what it requires (Kopernicus
248, Modular Flight Integrator, KSPTextureLoader, the RSS textures), no instrument. Each
session plays the mission [`kopernicus-flag-fix/Missions/KSC flag fix`](limits/kopernicus/the-flag-fix/Missions)
once, as described in [Seeing the patch](../../../docs/ground/statics/limits/kopernicus/the-flag-fix.md#seeing-the-patch).

- [`kopernicus-flag-fix-without-this-mod.log.gz`](limits/kopernicus/the-flag-fix/kopernicus-flag-fix-without-this-mod.log.gz) —
  without this fix.
- [`kopernicus-flag-fix-patch-off.log.gz`](limits/kopernicus/the-flag-fix/kopernicus-flag-fix-patch-off.log.gz) — this fix at
  `logLevel = Debug`, with `enabled = false` in the `KopernicusCompat` node.
- [`kopernicus-flag-fix-patch-on.log.gz`](limits/kopernicus/the-flag-fix/kopernicus-flag-fix-patch-on.log.gz) — this fix at
  `logLevel = Debug`, with its defaults.

## On Real Solar System

KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1, plus [Real Solar System](https://github.com/KSP-RO/RealSolarSystem) 20.1.3.0 and what
it requires (Kopernicus, Modular Flight Integrator, KSPTextureLoader, the RSS textures), as released
unless said otherwise. This fix ran at `logLevel = Debug`, so each log also holds one line per quad
placed, with how far it was moved. The sessions marked *first safeguard* ran with its first version,
a fixed metre, and hold the line where it refused part of Earth's terrain.

- [`kopernicus-flag-glitch-without-this-mod.log.gz`](limits/kopernicus/the-flag-fix/kopernicus-flag-glitch-without-this-mod.log.gz),
  [`kopernicus-flag-glitch-statics-fix.log.gz`](limits/kopernicus/the-flag-fix/kopernicus-flag-glitch-statics-fix.log.gz) and
  [`kopernicus-flag-glitch-statics-fix-off.log.gz`](limits/kopernicus/the-flag-fix/kopernicus-flag-glitch-statics-fix-off.log.gz) —
  MechJeb2 2.15.3 added to the first and the third, and Kopernicus built from the sources of its release
  248 with the change
  [`kopernicus-248-without-its-flag-fix.diff`](limits/kopernicus/the-flag-fix/kopernicus-248-without-its-flag-fix.diff),
  which turns its flag fix off: a craft on the launchpad at Cape Canaveral, without this mod, then with
  it, then with its statics fix turned off. Read in
  [The flag glitch](../../../docs/ground/statics/limits/kopernicus/the-flag-fix.md#the-flag-glitch).

- [Real Solar System: the runway fix](../../../docs/ground/statics/non-regression/real-solar-system/the-runway-fix.md),
  played by the scripts of [`automation/the-runway-fix/`](automation/the-runway-fix) on `rss-stock` and `rss-fix`
  (`automation/mods-rss-stock.txt`, `mods-rss-fix.txt`: Real Solar System and what it requires at the latest version
  CKAN offers, KSP Diag - Colliders added), in the game `statics-rss`, which `automation/_setup/setup.py` makes from
  [`statics-the-runway-fix-earth.sfs.zip`](non-regression/real-solar-system/the-runway-fix/statics-the-runway-fix-earth.sfs.zip),
  a sandbox game of Earth with no craft in it. No save: `run.py` launches
  [`Diag2-Rover`](non-regression/real-solar-system/the-runway-fix/Diag2-Rover.craft) onto the runway and saves the
  game itself. In [`non-regression/real-solar-system/the-runway-fix/`](non-regression/real-solar-system/the-runway-fix),
  the raw log and the `KSP.log` of each run: `runway-rss-stock`, `runway-rss-fix` (`.txt`, `.log.gz`).
- [Real Solar System: a CommNet ground station](../../../docs/ground/statics/non-regression/real-solar-system/a-commnet-ground-station.md),
  played by the scripts of [`automation/a-commnet-ground-station/`](automation/a-commnet-ground-station) on `rss-stock`
  and `rss-fix`, in the game `statics-rss`. On `rss-fix`, the `setup.py` of the page sets the Statics fix at
  `logLevel = Debug`, so that `KSP.log` says when the station goes out of its sphere and back under it. `run.py` loads
  [`statics-a-commnet-ground-station-earth.sfs.zip`](non-regression/real-solar-system/a-commnet-ground-station/statics-a-commnet-ground-station-earth.sfs.zip),
  a rover on Earth 27.83 km due west of the CommNet ground station of Kourou, made by hand, which
  `automation/_setup/setup.py`, step 1, puts into the game; drives it east to 27.6, 27.4 and 27.3 km of the station;
  and reads its first CommNet hop at each stop, with the time of day, which places each reading among the lines of
  `KSP.log`. In [`non-regression/real-solar-system/a-commnet-ground-station/`](non-regression/real-solar-system/a-commnet-ground-station),
  the raw log and the `KSP.log` of each run: `rss-stock`, `rss-fix` (`.txt`, `.log.gz`).
