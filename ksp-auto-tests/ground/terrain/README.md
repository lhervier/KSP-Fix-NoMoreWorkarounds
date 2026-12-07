# The runs: Terrain

Part of [No More Workarounds](../../../README.md#ground), [Ground](../../../docs/ground/README.md),
[Terrain](../../../docs/ground/terrain/README.md): the saves, the scripts and the `KSP.log` of every session
([filtered](../../common/ground/README.md)), without this fix and with it.

The pages revised to the model of the scripts are played from [`automation/`](automation), on stock and with this mod
as installed, and the same under Kopernicus and on Real Solar System:

- [`_setup/setup.py`](automation/_setup/setup.py) makes the sandbox games `terrain` (the four stock worlds),
  `terrain-kopernicus` (the same worlds under Kopernicus) and `terrain-rss` (the Moon and Earth) in the install of
  `KSPDIR`, and puts into them the saves made by hand and the craft of the flight (step 1); then, Kerbal Planetary
  Base Systems and this mod installed, saves the base made on stock again with this mod (step 2); then, Real Solar
  System and this mod installed, saves its seven saves made by hand again with this mod (step 3), each step that
  plays validated;
- one folder per page, today [`loading/`](automation/loading), [`approach/`](automation/approach),
  [`switching/`](automation/switching), [`driving/`](automation/driving), [`flight/`](automation/flight) and
  [`a-landed-craft-reloaded-in-flight/`](automation/a-landed-craft-reloaded-in-flight),
  [`the-ground-workaround/`](automation/the-ground-workaround),
  [`coming-back-to-a-craft-left-parked-on-the-moon/`](automation/coming-back-to-a-craft-left-parked-on-the-moon),
  [`switching-to-a-craft-left-parked-on-the-moon/`](automation/switching-to-a-craft-left-parked-on-the-moon),
  [`drawing-the-ground-loading/`](automation/drawing-the-ground-loading),
  [`drawing-the-ground-approach/`](automation/drawing-the-ground-approach) and
  [`a-base-on-the-ground/`](automation/a-base-on-the-ground), with
  four scripts:
  `setup.py --install stock|fix|kopernicus-stock|kopernicus-fix|rss-stock|rss-fix|deferred-stock|deferred-fix|kpbs-stock|kpbs-fix`
  (the installs a page is played in; the mods of [`mods-stock.txt`](automation/mods-stock.txt), [`mods-fix.txt`](automation/mods-fix.txt),
  [`mods-kopernicus-stock.txt`](automation/mods-kopernicus-stock.txt),
  [`mods-kopernicus-fix.txt`](automation/mods-kopernicus-fix.txt),
  [`mods-rss-stock.txt`](automation/mods-rss-stock.txt), [`mods-rss-fix.txt`](automation/mods-rss-fix.txt),
  [`mods-deferred-stock.txt`](automation/mods-deferred-stock.txt),
  [`mods-deferred-fix.txt`](automation/mods-deferred-fix.txt),
  [`mods-kpbs-stock.txt`](automation/mods-kpbs-stock.txt) or [`mods-kpbs-fix.txt`](automation/mods-kpbs-fix.txt), and
  the [`settings.cfg`](../../settings.cfg) of the tests),
  `run.py` (plays the protocol, prints its raw log), `extract.py` (the tables of the page, as Markdown) and
  `validate.py` (one PASS or FAIL per claim of the page);
- [`terrain.py`](automation/terrain.py), what they share.

The other pages are played by the scripts of [`automation/`](automation) and
[`../../common/automation/`](../../common/automation), against a KSP started by hand.

## Loading the same save

Six saves, a capsule on a small flat fuel tank on bare ground, made by hand:
[`terrain-loading-kerbin`](checking/loading/terrain-loading-kerbin.sfs.zip),
[`-mun`](checking/loading/terrain-loading-mun.sfs.zip),
[`-minmus`](checking/loading/terrain-loading-minmus.sfs.zip),
[`-gilly`](checking/loading/terrain-loading-gilly.sfs.zip), and on Real Solar System
[`-moon`](checking/loading/terrain-loading-moon.sfs.zip) and
[`-earth`](checking/loading/terrain-loading-earth.sfs.zip), these two saved again with this mod by step 3 of
`_setup` as [`terrain-loading-save-again-moon`](checking/loading/terrain-loading-save-again-moon.sfs.zip) and
[`-earth`](checking/loading/terrain-loading-save-again-earth.sfs.zip), which the runs load
([On Real Solar System](#on-real-solar-system)). Each loaded six times by
[`loading/run.py`](automation/loading/run.py), on stock (`loads-stock`), with this mod as installed (`loads-fix`), and
the same on Real Solar System (`loads-rss-stock`, `loads-rss-fix`). Read in
[Checking the ground: loading the same save](../../../docs/ground/terrain/checking/loading.md), which tells how to
play, extract and validate them. In [`checking/loading/`](checking/loading/), the raw log of each run (`.txt`) and the
`KSP.log` of its session (`.log.gz`).

## Switching to a craft far away

[`terrain-switching.sfs.zip`](checking/switching/terrain-switching.sfs.zip), a capsule landed on the grass west of the
KSC and a rover 1.97 km to the south of it: the save loaded six times, flying the rover, then the capsule switched to,
by [`switching/run.py`](automation/switching/run.py), on stock (`switches-stock`) and with this mod as installed
(`switches-fix`). Read in
[Checking the culprit: switching to a craft far away](../../../docs/ground/terrain/checking/switching.md), which tells
how to play, extract and validate them. In [`checking/switching/`](checking/switching/), the raw log of each run
(`.txt`) and the `KSP.log` of its session (`.log.gz`).

## Coming back to a craft left parked

[`terrain-approach.sfs.zip`](checking/approach/terrain-approach.sfs.zip), a capsule landed on the flat grass west of
the KSC and a rover 26 m from it: six round trips of the rover in a single flight, by
[`approach/run.py`](automation/approach/run.py), on stock (`trips-stock`) and with this mod as installed
(`trips-fix`). Read in
[Checking the culprit: coming back to a craft left parked](../../../docs/ground/terrain/checking/approach.md), which
tells how to play, extract and validate them. In [`checking/approach/`](checking/approach/), the raw log of each run
(`.txt`) and the `KSP.log` of its session (`.log.gz`).

## Driving on while the world moves

`Diag2-Rover`, a crewed rover on four wheels, alone on the grass south of the runway of the KSC, facing due
south: [`terrain-driving-kerbin.sfs.zip`](checking/driving/terrain-driving-kerbin.sfs.zip) on Kerbin,
[`terrain-driving-earth.sfs.zip`](checking/driving/terrain-driving-earth.sfs.zip) on Earth, by the KSC at Cape
Canaveral (it loads only on Real Solar System), saved again with this mod by step 3 of `_setup` as
[`terrain-driving-save-again-earth`](checking/driving/terrain-driving-save-again-earth.sfs.zip), which the runs on
Earth load. Three shifts of the floating origin in one drive, the ground read on
one spot before each and on that same spot after it, by [`driving/run.py`](automation/driving/run.py), on stock
(`shifts-kerbin-stock`, `shifts-earth-rss-stock`) and with this mod as installed (`shifts-kerbin-fix`,
`shifts-earth-rss-fix`). Read in
[Checking the ground: driving on while the world moves](../../../docs/ground/terrain/checking/driving.md), which tells
how to play, extract and validate them. In [`checking/driving/`](checking/driving/), the raw log of each run (`.txt`)
and the `KSP.log` of its session (`.log.gz`).

## In flight

[`Quad-Rocket.craft`](checking/flight/Quad-Rocket.craft), launched from the Vehicle Assembly Building onto the
launchpad of the Space Center, and of Cape Canaveral under Real Solar System: one flight from each into the sea, a
*Log* of KSP Diag - Terrain Quads every second, by [`flight/run.py`](automation/flight/run.py), on stock (`flight-kerbin-stock`,
`flight-earth-rss-stock`) and with this mod as installed (`flight-kerbin-fix`, `flight-earth-rss-fix`). Read in
[Checking the ground: in flight](../../../docs/ground/terrain/checking/flight.md), which tells how to play, extract and
validate them. In [`checking/flight/`](checking/flight/), the raw log of each run (`.txt`), with what
[`flight/quads.py`](automation/flight/quads.py) read in the files of the *Logs* (the quads they wrote, some 40 MB, are
not kept: replaying the protocol writes them again), and the `KSP.log` of its session (`.log.gz`).

## The seam between subdivision levels

KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1,
[KSP Diag - Terrain Quads](https://github.com/lhervier/KSP-Diag-TerrainQuads) and KSP-Util-MCPServer, without
this fix and with it at `logLevel = Debug`: the craft `Diag3-Rocket` on the launchpad, reverted to
launch by the script of [the protocol of the seam](../../../docs/ground/terrain/limits/stock/the-seam-between-subdivision-levels/the-protocol.md),
[`run-revert.py`](automation/run-revert.py), until the finer quad is above at the largest gap, on land:
`--min-step 500 --ut 64800` on Earth, `--min-step 50 --ut 3600` on Kerbin. Read in
[Measured without this fix](../../../docs/ground/terrain/limits/stock/the-seam-between-subdivision-levels.md#measured-without-this-fix) and
[The seam with this fix](../../../docs/ground/terrain/limits/stock/the-seam-between-subdivision-levels.md#the-seam-with-this-fix).

- [`revert-earth-rss-stock.log.gz`](limits/stock/the-seam-between-subdivision-levels/revert-earth-rss-stock.log.gz) — on Earth, Real Solar System
  20.1.3.0 as released and what it requires added, at Cape Canaveral, without this fix, with
  `--candidates 8 --max-reverts 80`: 79 loads, the screenshots taken at 8 of them; what the script
  printed in [`revert-earth-rss-stock-script.txt`](limits/stock/the-seam-between-subdivision-levels/revert-earth-rss-stock-script.txt),
  and every reading in [`revert-earth-rss-stock-readings.json`](limits/stock/the-seam-between-subdivision-levels/revert-earth-rss-stock-readings.json).
- [`revert-kerbin-stock.log.gz`](limits/stock/the-seam-between-subdivision-levels/revert-kerbin-stock.log.gz) — on Kerbin, at the Space Center,
  without this fix, seven loads; what the script printed in
  [`revert-kerbin-stock-script.txt`](limits/stock/the-seam-between-subdivision-levels/revert-kerbin-stock-script.txt), and every reading in
  [`revert-kerbin-stock-readings.json`](limits/stock/the-seam-between-subdivision-levels/revert-kerbin-stock-readings.json).
- [`revert-earth-rss-fix-diag4.log.gz`](limits/stock/the-seam-between-subdivision-levels/revert-earth-rss-fix-diag4.log.gz) — on Earth, Real Solar
  System 20.1.3.0 as released and what it requires added, at Cape Canaveral, nine loads; what the
  script printed in [`revert-earth-rss-fix-diag4-script.txt`](limits/stock/the-seam-between-subdivision-levels/revert-earth-rss-fix-diag4-script.txt),
  and every reading in [`revert-earth-rss-fix-diag4-readings.json`](limits/stock/the-seam-between-subdivision-levels/revert-earth-rss-fix-diag4-readings.json).
- [`revert-kerbin-fix-diag4.log.gz`](limits/stock/the-seam-between-subdivision-levels/revert-kerbin-fix-diag4.log.gz) — on Kerbin, at the Space
  Center, ten loads; what the script printed in
  [`revert-kerbin-fix-diag4-script.txt`](limits/stock/the-seam-between-subdivision-levels/revert-kerbin-fix-diag4-script.txt), and every
  reading in [`revert-kerbin-fix-diag4-readings.json`](limits/stock/the-seam-between-subdivision-levels/revert-kerbin-fix-diag4-readings.json).

## With Kopernicus

The saves of [the loading protocol](#loading-the-same-save) on the four stock worlds, copied as
[`terrain-a-landed-craft-reloaded-in-flight-kerbin`](non-regression/kopernicus/a-landed-craft-reloaded-in-flight/terrain-a-landed-craft-reloaded-in-flight-kerbin.sfs.zip),
[`-mun`](non-regression/kopernicus/a-landed-craft-reloaded-in-flight/terrain-a-landed-craft-reloaded-in-flight-mun.sfs.zip),
[`-minmus`](non-regression/kopernicus/a-landed-craft-reloaded-in-flight/terrain-a-landed-craft-reloaded-in-flight-minmus.sfs.zip)
and [`-gilly`](non-regression/kopernicus/a-landed-craft-reloaded-in-flight/terrain-a-landed-craft-reloaded-in-flight-gilly.sfs.zip).
Each loaded six times by [`a-landed-craft-reloaded-in-flight/run.py`](automation/a-landed-craft-reloaded-in-flight/run.py)
under Kopernicus release 252, without this mod (`reloads-kopernicus-stock`) and with it as installed
(`reloads-kopernicus-fix`). Read in
[Kopernicus: a landed craft reloaded in flight](../../../docs/ground/terrain/non-regression/kopernicus/a-landed-craft-reloaded-in-flight.md),
which tells how to play, extract and validate them. In
[`non-regression/kopernicus/a-landed-craft-reloaded-in-flight/`](non-regression/kopernicus/a-landed-craft-reloaded-in-flight/),
the raw log of each run (`.txt`) and the `KSP.log` of its session (`.log.gz`).

## With Deferred

The four saves of [the loading protocol](#loading-the-same-save) and the save of
[the approach protocol](#coming-back-to-a-craft-left-parked), under the page's names:
[`terrain-drawing-the-ground-kerbin`](non-regression/deferred/drawing-the-ground/terrain-drawing-the-ground-kerbin.sfs.zip), `-mun`, `-minmus`, `-gilly`
and [`terrain-drawing-the-ground-approach`](non-regression/deferred/drawing-the-ground/terrain-drawing-the-ground-approach.sfs.zip). Played with
[Deferred](https://github.com/LGhassen/Deferred) 1.3.5 and [Shabby](https://github.com/KSPModdingLibs/Shabby) 0.4.2
installed, by [`drawing-the-ground-loading/run.py`](automation/drawing-the-ground-loading/run.py) (six loads of each
save) and [`drawing-the-ground-approach/run.py`](automation/drawing-the-ground-approach/run.py) (six round trips in one
flight), without this mod (`-deferred-stock`) and with it as installed (`-deferred-fix`). Read in
[Deferred: drawing the ground](../../../docs/ground/terrain/non-regression/deferred/drawing-the-ground.md), which tells
how to play, extract and validate them. In [`non-regression/deferred/drawing-the-ground/`](non-regression/deferred/drawing-the-ground/), the raw log of each run (`loads-*.txt`, `trips-*.txt`) and
the `KSP.log` of its session (`.log.gz`).

## With Kerbal Planetary Base Systems

A base of 28 parts of [Kerbal Planetary Base Systems](https://github.com/n116-software/KerbalPlanetaryBaseSystems), legs
retracted, on a slope of Kerbin, made on stock:
[`terrain-a-base-on-the-ground-kerbin`](non-regression/kerbal-planetary-base-systems/a-base-on-the-ground/terrain-a-base-on-the-ground-kerbin.sfs.zip);
saved again with this mod by step 2 of [`_setup/setup.py`](automation/_setup/setup.py)
([`terrain-a-base-on-the-ground-save-again-kerbin`](non-regression/kerbal-planetary-base-systems/a-base-on-the-ground/terrain-a-base-on-the-ground-save-again-kerbin.sfs.zip),
its raw log `base-save-again.txt` and the `KSP.log` of its session). That second save loaded six times by
[`a-base-on-the-ground/run.py`](automation/a-base-on-the-ground/run.py), Kerbal Planetary Base Systems and what it
requires installed, without this mod (`loads-kpbs-stock`) and with it as installed (`loads-kpbs-fix`). Read in
[Kerbal Planetary Base Systems: a base on the ground](../../../docs/ground/terrain/non-regression/kerbal-planetary-base-systems/a-base-on-the-ground.md),
which tells how to play, extract and validate them. In
[`non-regression/kerbal-planetary-base-systems/a-base-on-the-ground/`](non-regression/kerbal-planetary-base-systems/a-base-on-the-ground/),
the raw log of each run (`.txt`) and the `KSP.log` of its session (`.log.gz`).

## With Parallax

The saves of [the loading protocol](#loading-the-same-save) on Kerbin and Minmus, under the page's names:
[`terrain-loading-a-craft-on-its-ground-kerbin`](non-regression/parallax/loading-a-craft-on-its-ground/terrain-loading-a-craft-on-its-ground-kerbin.sfs.zip)
and `-minmus`. Played with [Parallax Continued](https://github.com/Gameslinx/Parallax-Continued), its stock textures
and what it requires, and Deferred, installed, by
[`loading-a-craft-on-its-ground/run.py`](automation/loading-a-craft-on-its-ground/run.py) (six loads of each save),
without this mod (`loads-parallax-stock`) and with it as installed (`loads-parallax-fix`). Read in
[Parallax: loading a craft on its ground](../../../docs/ground/terrain/non-regression/parallax/loading-a-craft-on-its-ground.md),
which tells how to play, extract and validate them. In
[`non-regression/parallax/loading-a-craft-on-its-ground/`](non-regression/parallax/loading-a-craft-on-its-ground/), the
raw log of each run (`.txt`) and the `KSP.log` of its session (`.log.gz`).

The other non-regression tests on Parallax, not yet played by the scripts of this folder: KSP 1.12.5 with Harmony,
ModuleManager, KSP Community Fixes 1.41.1, Parallax Continued 1.0.5 with its stock textures and what it requires,
Deferred, both instruments, [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), and this fix at
`logLevel = Debug`, or not: each session is here twice, `-without-this-mod` and `-fix`.

- [`approach-kerbin-tundra.sfs.zip`](non-regression/parallax/coming-back-to-a-craft-on-its-ground/approach-kerbin-tundra.sfs.zip) — the
  two craft of [the approach protocol](#coming-back-to-a-craft-left-parked) in the tundra of Kerbin, at 72° north.
  Six round trips by `run-approach.py --heading 135`: `approach-*` in
  [`coming-back-to-a-craft-on-its-ground/`](non-regression/parallax/coming-back-to-a-craft-on-its-ground/), with the
  `KSP.log`, what the script printed and every line it recorded; the screenshots of the tables, trip by
  trip, in
  [`docs/ground/terrain/imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/`](../../../docs/ground/terrain/imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground).

## On Real Solar System

KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1, plus [Real Solar System](https://github.com/KSP-RO/RealSolarSystem) 20.1.3.0 and what
it requires (Kopernicus, Modular Flight Integrator, KSPTextureLoader, the RSS textures), as released
unless said otherwise. In the runs not played from [`automation/`](automation), this fix ran at `logLevel = Debug`,
so each log also holds one line per quad placed, with how far it was moved.

The seven saves of Real Solar System the pages load were made by hand under 20.1.3.0, and are the starting point.
Step 3 of [`_setup/setup.py`](automation/_setup/setup.py), Real Solar System at the release CKAN offers (20.2.0.0 on
the day of the runs) and this mod installed, loads each, lets its craft come to rest, saves it again (`-save-again`
in its name, beside the save it starts from) and takes out of it what this mod wrote, but for the switching page's;
the runs load the saves it made, without this mod and with it. Its raw log and the `KSP.log` of its session:
[`rss-save-again.txt`](checking/loading/rss-save-again.txt),
[`rss-save-again.log.gz`](checking/loading/rss-save-again.log.gz).

The saves of [the loading protocol](#loading-the-same-save) on the Moon and Earth, copied as
[`terrain-the-ground-workaround-moon`](non-regression/real-solar-system/the-ground-workaround/terrain-the-ground-workaround-moon.sfs.zip)
and [`-earth`](non-regression/real-solar-system/the-ground-workaround/terrain-the-ground-workaround-earth.sfs.zip),
the craft on Earth set from `PRELAUNCH` to `LANDED` in the file, the situation in which Real Solar System's ground
workaround runs, and saved again with this mod as
[`terrain-the-ground-workaround-save-again-moon`](non-regression/real-solar-system/the-ground-workaround/terrain-the-ground-workaround-save-again-moon.sfs.zip)
and [`-earth`](non-regression/real-solar-system/the-ground-workaround/terrain-the-ground-workaround-save-again-earth.sfs.zip).
Each loaded six times by [`the-ground-workaround/run.py`](automation/the-ground-workaround/run.py),
without this mod (`reloads-rss-stock`) and with it as installed (`reloads-rss-fix`). Read in
[Real Solar System: the ground workaround](../../../docs/ground/terrain/non-regression/real-solar-system/the-ground-workaround.md),
which tells how to play, extract and validate them. In
[`non-regression/real-solar-system/the-ground-workaround/`](non-regression/real-solar-system/the-ground-workaround/),
the raw log of each run (`.txt`) and the `KSP.log` of its session (`.log.gz`).

- [`launch-earth-rss-fix.log.gz`](limits/stock/the-seam-between-subdivision-levels/launch-earth-rss-fix.log.gz) — no instrument, MechJeb2 2.15.0.0
  added to the install: one session, a small rocket launched from the VAB onto the launchpad at Cape
  Canaveral, then flown towards orbit, the flight started over three times. The launch was saved
  afterwards as [`rss-launch-to-earth-orbit.sfs.zip`](limits/stock/the-seam-between-subdivision-levels/rss-launch-to-earth-orbit.sfs.zip), which needs MechJeb2
  to load. Used in [The seam between subdivision levels](../../../docs/ground/terrain/limits/stock/the-seam-between-subdivision-levels.md).

The two craft of [the approach protocol](#coming-back-to-a-craft-left-parked) in the Sea of Tranquillity, on the
Moon, the rover set for its low gravity:
[`terrain-coming-back-to-a-craft-left-parked-on-the-moon`](non-regression/real-solar-system/coming-back-to-a-craft-left-parked-on-the-moon/terrain-coming-back-to-a-craft-left-parked-on-the-moon.sfs.zip),
saved again with this mod as
[`terrain-coming-back-to-a-craft-left-parked-on-the-moon-save-again`](non-regression/real-solar-system/coming-back-to-a-craft-left-parked-on-the-moon/terrain-coming-back-to-a-craft-left-parked-on-the-moon-save-again.sfs.zip).
Six round trips in one flight by
[`coming-back-to-a-craft-left-parked-on-the-moon/run.py`](automation/coming-back-to-a-craft-left-parked-on-the-moon/run.py),
without this mod (`trips-rss-stock`) and with it as installed (`trips-rss-fix`). Read in
[Real Solar System: coming back to a craft left parked, on the Moon](../../../docs/ground/terrain/non-regression/real-solar-system/coming-back-to-a-craft-left-parked-on-the-moon.md),
which tells how to play, extract and validate them. In [`non-regression/real-solar-system/coming-back-to-a-craft-left-parked-on-the-moon/`](non-regression/real-solar-system/coming-back-to-a-craft-left-parked-on-the-moon/), the raw log of each run (`.txt`) and the
`KSP.log` of its session (`.log.gz`).

The same two craft, the rover driven about 3 km due south, flown, the capsule its target, too far away to be loaded:
[`terrain-switching-to-a-craft-left-parked-on-the-moon`](non-regression/real-solar-system/switching-to-a-craft-left-parked-on-the-moon/terrain-switching-to-a-craft-left-parked-on-the-moon.sfs.zip);
saved again with this mod, the capsule switched to and left to settle, then the rover switched back to, what this mod
wrote kept, as
[`terrain-switching-to-a-craft-left-parked-on-the-moon-save-again`](non-regression/real-solar-system/switching-to-a-craft-left-parked-on-the-moon/terrain-switching-to-a-craft-left-parked-on-the-moon-save-again.sfs.zip).
Six rounds, each loading the save, then switching to the capsule as the map view's *Switch To* does, by
[`switching-to-a-craft-left-parked-on-the-moon/run.py`](automation/switching-to-a-craft-left-parked-on-the-moon/run.py),
without this mod (`switches-rss-stock`) and with it as installed (`switches-rss-fix`). Read in
[Real Solar System: switching to a craft left parked, on the Moon](../../../docs/ground/terrain/non-regression/real-solar-system/switching-to-a-craft-left-parked-on-the-moon.md),
which tells how to play, extract and validate them. In [`non-regression/real-solar-system/switching-to-a-craft-left-parked-on-the-moon/`](non-regression/real-solar-system/switching-to-a-craft-left-parked-on-the-moon/), the raw log of each run (`.txt`) and the
`KSP.log` of its session (`.log.gz`).
