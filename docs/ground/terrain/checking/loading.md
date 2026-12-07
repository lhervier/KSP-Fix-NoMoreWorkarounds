# Checking the ground: loading the same save

Part of [No More Workarounds](../../../../README.md#ground), [Terrain](../README.md#checked): the measurements that
check [its culprit](../the-culprit.md). A craft stands on bare ground; the same save is loaded six times on stock, then
six times with this mod, on the four stock worlds and on the Moon and Earth of
[Real Solar System](https://github.com/KSP-RO/RealSolarSystem).

Two instruments take the readings, at the same moments.
[KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel) reads the craft: *On rails*, its
distance to the centre of the body as the save hands it back; *Settled*, the same once it has come to rest on the
ground; *Moved*, the second minus the first.
[KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight) reads the ground under it, with no
craft in the reading: the collision surface a ray pointed straight down hits, against the height KSP computes for
that same spot. The second never moves; the first is what a landing leg touches. *Difference* is the first minus the
second. Each instrument's page has its method.

This fix is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so every run on this page is played in an install that has it: KSP 1.12.5 with Harmony, ModuleManager, KSP
Community Fixes 1.41.1, both instruments, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer),
which plays the protocol — and this mod, or not. On the Moon and Earth, the same plus Real Solar System and what it
requires, at the latest version CKAN offered on the day of the runs: Real Solar System 20.2.0.0, Kopernicus 257, Modular
Flight Integrator 1.2.10.0, KSPTextureLoader 1.0.47, and its textures at 2048, the smallest.

Why six worlds: the culprit predicts a spread of about one or two steps of a float, and a float's step doubles each
time the distance to the centre of the body crosses a power of two. Gilly's surface is 17.6 km from its centre,
Earth's 6,371 km: the spread should grow with the step, from about 2 mm to about 500 mm.

## The saves

One save per world, each a capsule on a small flat fuel tank landed on bare ground:

| World | The save | The spot |
|---|---|---|
| Kerbin | `terrain-loading-kerbin` | the levelled grass of the KSC, just south-west of the west end of the runway |
| Mun | `terrain-loading-mun` | flat ground |
| Minmus | `terrain-loading-minmus` | the frozen flats |
| Gilly | `terrain-loading-gilly` | flat ground |
| the Moon | `terrain-loading-save-again-moon` | flat ground; it loads on Real Solar System only |
| Earth | `terrain-loading-save-again-earth` | the grass about 1.4 km west of the KSC; it loads on Real Solar System only |

They were made by hand, and another can be made the same way:

1. **Two parts at least.** KSP treats a craft of a single part apart: at every load, it sets it back onto the ground
   itself, and the reading then mixes that move with the ground's.
2. **Launch the craft** — no anchor, no wheels, no landing legs — **and move it onto bare ground**:
   `Alt+F12 → Cheats → Set Position`, tick *Use middle click to set position*, and middle-click the spot. Not on the
   launchpad nor the runway: they are structures, not ground, and KSP puts them in place its own way
   ([The craft on a runway](../../statics/checking/loading.md#the-craft-on-a-runway)).
3. **On a spot where it does not slide.** The ground need not be flat: what counts is that the craft stays put. A craft
   that slides does so slowly, a fraction of a millimetre per second, and *Settled* never stops moving. Turning SAS on
   can be enough to hold it; otherwise, pick another spot. Keep the throttle closed: open, even by a few percent, the
   game no longer holds the craft still.
4. **Let it settle, and save once.**

**Two saves on Real Solar System.** The saves of the Moon and Earth were made that way by hand, under Real Solar
System 20.1.3: [`terrain-loading-moon`](../../../../ksp-auto-tests/ground/terrain/checking/loading/terrain-loading-moon.sfs.zip)
and [`terrain-loading-earth`](../../../../ksp-auto-tests/ground/terrain/checking/loading/terrain-loading-earth.sfs.zip).
They are the starting point, but not the saves loaded six times: the ground of the Moon of 20.2.0.0, the release
CKAN offers, lies 135 mm below that of 20.1.3, and the craft would come back that far above it at every load. So each
is first **saved again with this mod**: loaded once with Real Solar System 20.2.0.0 and this mod, left until it lies
still, and saved as [`terrain-loading-save-again-moon`](../../../../ksp-auto-tests/ground/terrain/checking/loading/terrain-loading-save-again-moon.sfs.zip)
and [`terrain-loading-save-again-earth`](../../../../ksp-auto-tests/ground/terrain/checking/loading/terrain-loading-save-again-earth.sfs.zip).
That load moved the craft 134.6 mm down on the Moon, KSP setting it onto the ground itself, and 0.5 mm on Earth. What
this mod writes into a save is then taken out of it — the nodes of its vessel modules, and the flag it sets on a craft
in *prelaunch*, which tells KSP not to set it back onto the ground — so that without this mod KSP loads it as a save of
its own. **The second save is the one this page loads, without this mod and with it.**

## The protocol

Unzip a save into the folder of a sandbox game and load it, then, by hand, six times:

1. load the save, and wait until the craft lies still;
2. watch the live line of both instruments until their digits stop moving (within half a thousandth of a millimetre
   over two seconds), then *Record* in both;
3. clear both tables before the next load.

⚠️ **Never save during the series.** Saving would write a new position every time, and the series would measure its
own round trip on top of the ground.

⚠️ **Do not touch the throttle.** A landed craft at rest is held in place by the game only while its throttle is
closed.

**A load where KSP moved the craft itself** is marked in the tables. At loading, KSP may run a pass that sets a landed
craft back onto the ground before its physics starts. It moves the craft only when it finds it more than 10 cm off,
and writes a line `ground contact! - error. Moving Vessel up` (or `down`) naming the craft, right before `Unpacking`,
in `KSP.log`. *Moved* then mixes that move with the ground's.

If nothing were wrong, *On rails* would read the same value at every load — KSP handing the craft back exactly where
it left it — and so would *Settled*, *Moved* and *Difference*.

## On stock

### Kerbin, the Mun, Minmus and Gilly

*Moved*, in millimetres:

| load | Kerbin | Mun | Minmus | Gilly |
|---|---|---|---|---|
| 1 | -8.796 | +24.959 | -0.040 | +0.079 |
| 2 | +516.857 | +41.200 | +1.732 | +0.649 |
| 3 | +105.502 | +36.239 | +4.652 | +0.061 |
| 4 | +503.571 | +26.566 | +2.845 | +0.296 |
| 5 | -46.141 | +22.914 | -3.166 | -0.585 |
| 6 | +71.493 | +18.331 | +3.098 | +0.340 |

*On rails* and *Settled*, over the six loads, against the step of a float at that distance from the centre of the
body:

| series | loads | distance to the centre | float step there | spread of *On rails* | spread of *Settled* | in steps |
|---|---|---|---|---|---|---|
| Kerbin | 6 | 600.1 km | 62.5 mm | 0.000 mm | 562.998 mm | 9.01 |
| Mun | 6 | 202.1 km | 15.6 mm | 0.000 mm | 22.869 mm | 1.46 |
| Minmus | 6 | 60.0 km | 3.91 mm | 0.000 mm | 7.817 mm | 2.00 |
| Gilly | 6 | 17.6 km | 1.95 mm | 0.001 mm | 1.234 mm | 0.63 |

The ground under the craft, *Difference*, in millimetres:

| load | Kerbin | Mun | Minmus | Gilly |
|---|---|---|---|---|
| 1 | -11.010 | -15.184 | -8.895 | +7.277 |
| 2 | +143.174 | +5.352 | -7.136 | +7.843 |
| 3 | +103.320 | -4.735 | -4.285 | +7.284 |
| 4 | +125.750 | -13.870 | -6.038 | +7.493 |
| 5 | -48.392 | -18.596 | -12.059 | +6.658 |
| 6 | +69.297 | -22.300 | -5.776 | +7.543 |
| **lowest to highest** | **191.566** | **27.652** | **7.774** | **1.185** |
| *the same, for the height KSP computes* | *0.001* | *5.651* | *0.000* | *0.003* |

KSP hands the craft back at the same place at every load, to a thousandth of a millimetre; the ground under it comes
back somewhere else every time, and the craft with it. KSP moved the craft itself at no load. On the Mun the height
KSP computes moves by 5.7 mm: the craft came to rest a little to one side, on a spot the ground does not hold level.

On Kerbin the ground spreads over 192 mm, three steps of a float there. At loads 2 and 4 it came back high enough
inside the craft to throw it up, by 2.3 and 1.8 m (*Highest*, in the raw log), and the craft came to rest half a metre
higher: its *Settled* spreads over nine steps. Stock draws anew at every load, and from one series to the next: four
other series of the same protocol on the same Kerbin save spread the ground over 44 to 126 mm.

### The Moon and Earth

*Moved*, in millimetres:

| load | the Moon | Earth |
|---|---|---|
| 1 | -65.681 | +629.009 *(moved up)* |
| 2 | +22.097 | +263.373 *(moved up)* |
| 3 | +46.301 | +355.912 *(moved up)* |
| 4 | +21.671 | -115.527 *(moved down)* |
| 5 | -33.976 | +806.860 *(moved up)* |
| 6 | -6.233 | +72.761 |

*(moved up)*, *(moved down)*: the craft came back more than 10 cm inside the ground, or above it, and KSP moved it
onto it before its physics started.

| series | loads | distance to the centre | float step there | spread of *On rails* | spread of *Settled* | in steps |
|---|---|---|---|---|---|---|
| the Moon | 6 | 1,744.4 km | 125 mm | 0.000 mm | 111.982 mm | 0.90 |
| Earth | 6 | 6,371.1 km | 500 mm | 0.000 mm | 922.387 mm | 1.84 |

| load | the Moon | Earth |
|---|---|---|
| 1 | -178.941 | +751.162 *(moved up)* |
| 2 | -91.194 | +385.280 *(moved up)* |
| 3 | -64.674 | +477.898 *(moved up)* |
| 4 | -92.258 | +6.632 *(moved down)* |
| 5 | -147.431 | +929.414 *(moved up)* |
| 6 | -119.627 | +197.819 |
| **lowest to highest** | **114.267** | **922.783** |
| *the same, for the height KSP computes* | *3.033* | *3.087* |

On Earth the ground comes back so far off that KSP moves the craft at five loads of six. There the craft is in
*prelaunch*, where stock runs that pass at every load
([Real Solar System's own workaround](../non-regression/real-solar-system/the-ground-workaround.md)). *Settled* is read
all the same, as a player gets it. On the Moon the ground spreads over 114 mm, almost a float step, but never more than
10 cm from the craft: KSP leaves it to its physics.

## This mod as installed

The same saves, the same protocol; this mod is the only difference. KSP moved the craft itself at no load, on
any of the six worlds, and its `KSP.log` has `[NMW/Terrain] Terrain fix installed`.

### Kerbin, the Mun, Minmus and Gilly

*Moved*, in millimetres:

| load | Kerbin | Mun | Minmus | Gilly |
|---|---|---|---|---|
| 1 | +0.035 | -0.025 | -0.062 | -0.006 |
| 2 | +0.034 | -0.031 | -0.017 | -0.028 |
| 3 | +0.018 | -0.017 | +0.046 | -0.067 |
| 4 | +0.006 | -0.045 | -0.058 | -0.004 |
| 5 | +0.018 | -0.023 | -0.066 | -0.005 |
| 6 | +0.017 | -0.037 | -0.046 | -0.033 |

| series | loads | distance to the centre | float step there | spread of *On rails* | spread of *Settled* | in steps |
|---|---|---|---|---|---|---|
| Kerbin | 6 | 600.1 km | 62.5 mm | 0.000 mm | 0.028 mm | 0.00 |
| Mun | 6 | 202.1 km | 15.6 mm | 0.000 mm | 0.028 mm | 0.00 |
| Minmus | 6 | 60.0 km | 3.91 mm | 0.000 mm | 0.112 mm | 0.03 |
| Gilly | 6 | 17.6 km | 1.95 mm | 0.000 mm | 0.063 mm | 0.03 |

*Difference*, in millimetres:

| load | Kerbin | Mun | Minmus | Gilly |
|---|---|---|---|---|
| 1 | -2.188 | -40.962 | -8.945 | +7.178 |
| 2 | -2.186 | -40.962 | -8.929 | +7.182 |
| 3 | -2.185 | -40.965 | -8.920 | +7.180 |
| 4 | -2.184 | -40.965 | -8.938 | +7.182 |
| 5 | -2.187 | -40.967 | -8.947 | +7.181 |
| 6 | -2.185 | -40.964 | -8.951 | +7.180 |
| **lowest to highest** | **0.004** | **0.006** | **0.030** | **0.004** |
| *the same, for the height KSP computes* | *0.000* | *0.000* | *0.000* | *0.001* |

### The Moon and Earth

*Moved*, in millimetres:

| load | the Moon | Earth |
|---|---|---|
| 1 | -0.056 | -0.040 |
| 2 | -0.289 | -0.004 |
| 3 | -0.165 | -0.041 |
| 4 | -0.121 | +0.015 |
| 5 | -0.033 | +0.054 |
| 6 | +0.142 | -0.160 |

| series | loads | distance to the centre | float step there | spread of *On rails* | spread of *Settled* | in steps |
|---|---|---|---|---|---|---|
| the Moon | 6 | 1,744.4 km | 125 mm | 0.000 mm | 0.431 mm | 0.00 |
| Earth | 6 | 6,371.1 km | 500 mm | 0.000 mm | 0.215 mm | 0.00 |

| load | the Moon | Earth |
|---|---|---|
| 1 | -113.506 | +122.052 |
| 2 | -113.549 | +122.147 |
| 3 | -113.575 | +122.210 |
| 4 | -113.449 | +122.056 |
| 5 | -113.582 | +122.323 |
| 6 | -113.383 | +122.449 |
| **lowest to highest** | **0.199** | **0.398** |
| *the same, for the height KSP computes* | *0.001* | *0.036* |

## What the measurements say

- **KSP puts the craft back at the same place, and on stock the craft does not come to rest there.** *On rails* is
  the same at every load of every series, to a thousandth of a millimetre; *Settled* is not, on any of the six worlds.
- **It is the ground that moves.** The height KSP computes holds still while the collision surface wanders: by 1.2 mm
  on Gilly up to 192 mm on Kerbin and 923 mm on Earth — 0.6 to 3 steps of a float at that distance from the centre of
  the body, the size the culprit predicts. Where it comes back far enough inside the craft, the craft is thrown up
  (Kerbin), or KSP moves it itself (Earth).
- **With this mod, both stop moving.** The ground comes back within 0.030 mm on the four stock worlds and 0.398 mm on
  the Moon and Earth, against 1.2 to 923 mm on stock; the craft comes to rest within 0.112 mm and 0.431 mm, a few
  hundredths of a float step at most, and KSP never has to move it.
- **What is left of *Difference* is geometry, and it stays.** The collision mesh is made of flat triangles, which miss
  what the ground does between two corners
  ([why a correct reading is not zero](https://github.com/lhervier/KSP-Diag-TerrainHeight/blob/main/docs/this-mods-demonstration.md#why-a-correct-reading-is-not-zero)):
  −2.2 mm on the grass of Kerbin, −41.0 on the Mun, −8.9 on Minmus, +7.2 on Gilly, −113.5 on the Moon, +122.1 on Earth,
  the same at every load. This fix does not choose a better number for that patch of ground; it stops drawing a new
  one at every load. Removing the rest would mean giving that mesh more triangles, which costs frames, for a gap nobody
  can feel.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods, those of other authors at the latest version it
offers on the day of the run. They change the KSP install the environment variable `KSPDIR` points at (its mods, its
`settings.cfg`, a game under `saves/`), and ask first: a clean stock install, kept for the tests, is best. They start
KSP and quit it themselves. In
[`ksp-auto-tests/ground/terrain/automation/`](../../../../ksp-auto-tests/ground/terrain/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox games `terrain` and `terrain-rss`, and the saves made by hand put into them | `_setup` | `python setup.py --step 1` |
| The saves of Real Solar System saved again with this mod | `_setup` | `python setup.py --step 3` |
| The install: on stock, with this mod, and the same on Real Solar System | `loading` | `python setup.py --install stock` (or `fix`, `rss-stock`, `rss-fix`) |
| The protocol, on the same install | `loading` | `python run.py --install stock --log loads-stock.log.gz > loads-stock.txt` |

`run.py` prints a raw log: one section per load, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables of this page, and `validate.py --install stock` (or another install) checks
what this page says of them, one PASS or FAIL per claim: on stock, that the ground spreads over more than a tenth of
a float step on every world; with this mod, that it stays within 0.1 mm (0.5 mm on Real Solar System) and the craft
within a tenth of a float step. Each script tells how to run it.

Step 3 of `_setup` makes the nine saves of Real Solar System the pages load at once, these two and those of
[driving](driving.md), of the non-regression pages of Real Solar System and of
[the bodies BurstPQS leaves to stock](../limits/burst-pqs/the-bodies-it-leaves-to-stock.md): it installs Real Solar System and this
mod, loads each save made by hand, waits until its craft lies still, records both instruments, saves the game and takes
out of the save what this mod wrote. It checks what it made, one PASS or FAIL per claim: this mod and Real Solar System
loaded, its safeguard never firing, each craft at rest and moved by less than a metre, the save holding the same craft
in the same situation as the one it started from, and nothing of this mod left in it. The saves it makes differ from
those published by a fraction of a millimetre: where a craft comes to rest varies a little from one load to the next.
It takes about nine minutes.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/terrain/checking/loading/`](../../../../ksp-auto-tests/ground/terrain/checking/loading/):

- the saves: [`terrain-loading-kerbin.sfs.zip`](../../../../ksp-auto-tests/ground/terrain/checking/loading/terrain-loading-kerbin.sfs.zip),
  [`-mun`](../../../../ksp-auto-tests/ground/terrain/checking/loading/terrain-loading-mun.sfs.zip),
  [`-minmus`](../../../../ksp-auto-tests/ground/terrain/checking/loading/terrain-loading-minmus.sfs.zip),
  [`-gilly`](../../../../ksp-auto-tests/ground/terrain/checking/loading/terrain-loading-gilly.sfs.zip),
  [`-moon`](../../../../ksp-auto-tests/ground/terrain/checking/loading/terrain-loading-moon.sfs.zip),
  [`-earth`](../../../../ksp-auto-tests/ground/terrain/checking/loading/terrain-loading-earth.sfs.zip), made by hand,
  and [`terrain-loading-save-again-moon.sfs.zip`](../../../../ksp-auto-tests/ground/terrain/checking/loading/terrain-loading-save-again-moon.sfs.zip),
  [`-earth`](../../../../ksp-auto-tests/ground/terrain/checking/loading/terrain-loading-save-again-earth.sfs.zip),
  saved again with this mod, which the runs on Real Solar System load;
- saving the nine saves of Real Solar System again (step 3 of `_setup`, for every page that loads one):
  [`rss-save-again.txt`](../../../../ksp-auto-tests/ground/terrain/checking/loading/rss-save-again.txt),
  [`rss-save-again.log.gz`](../../../../ksp-auto-tests/ground/terrain/checking/loading/rss-save-again.log.gz);
- on stock: [`loads-stock.txt`](../../../../ksp-auto-tests/ground/terrain/checking/loading/loads-stock.txt),
  [`loads-stock.log.gz`](../../../../ksp-auto-tests/ground/terrain/checking/loading/loads-stock.log.gz);
- this mod as installed: [`loads-fix.txt`](../../../../ksp-auto-tests/ground/terrain/checking/loading/loads-fix.txt),
  [`loads-fix.log.gz`](../../../../ksp-auto-tests/ground/terrain/checking/loading/loads-fix.log.gz);
- on Real Solar System, stock: [`loads-rss-stock.txt`](../../../../ksp-auto-tests/ground/terrain/checking/loading/loads-rss-stock.txt),
  [`loads-rss-stock.log.gz`](../../../../ksp-auto-tests/ground/terrain/checking/loading/loads-rss-stock.log.gz);
- on Real Solar System, this mod as installed: [`loads-rss-fix.txt`](../../../../ksp-auto-tests/ground/terrain/checking/loading/loads-rss-fix.txt),
  [`loads-rss-fix.log.gz`](../../../../ksp-auto-tests/ground/terrain/checking/loading/loads-rss-fix.log.gz).
