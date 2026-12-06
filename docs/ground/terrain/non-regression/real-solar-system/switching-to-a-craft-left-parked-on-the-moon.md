# Real Solar System: switching to a craft left parked, on the Moon

Part of [No More Workarounds](../../../../../README.md#ground), [Terrain](../../README.md#non-regression-tests): one
non-regression test, on Real Solar System.

**Status: checked, no problem — switched to from 3 km away, a craft left parked on the Moon comes back to the same
ground, and Real Solar System's ground workaround, which runs at that moment, has nothing to correct.** Over six
switches, the ground under the parked capsule comes back within 0.027 mm with this mod and the capsule within
0.151 mm, against 56.2 mm and 58.5 mm without it; the workaround never moved a craft.

## Why

Real Solar System's ground workaround runs whenever a landed craft goes off rails
([Real Solar System: the ground workaround](the-ground-workaround.md)). A save loaded is one of those moments; another
is the player switching to a craft left parked far away. A craft beyond the distance at which the game keeps it loaded
is not loaded at all: switched to from the map view (*Switch To*), the game opens the flight again on it, builds the
quads under it, and hands it back to physics, where the workaround runs. If this mod and the workaround got in each
other's way, the workaround would move the capsule (`Moving Vessel` in `KSP.log`), or the capsule would come to rest
at another height at each switch.

The Moon, for the reasons given in
[Coming back to a craft left parked, on the Moon](coming-back-to-a-craft-left-parked-on-the-moon.md#why): the same
capsule, the same site, and a rover that drives there.

## The test

The protocol of [Checking the culprit: switching to a craft far away](../../checking/switching.md#the-protocol), with
its instruments, on [Real Solar System](https://github.com/KSP-RO/RealSolarSystem): KSP 1.12.5 with Harmony,
ModuleManager, KSP Community Fixes 1.41.1,
[KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel),
[KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight) and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol; Real Solar System as
released and what it requires, at the latest version CKAN offered on the day of the runs, as `KSP.log` gives it: Real
Solar System 20.2.0.0, Kopernicus 257, Modular Flight Integrator 1.2.10.0, KSPTextureLoader 1.0.47, and the RSS textures
at 2048 — and this mod, or not.

**The save** holds the two craft of
[Coming back to a craft left parked, on the Moon](coming-back-to-a-craft-left-parked-on-the-moon.md#the-test): the
same Mk1 command pod on an FL-T100 tank, landed at latitude 0.6741°, longitude 23.4730°, and the same rover, driven
due south from its starting spot to latitude 0.5741°, about 3 km from the capsule. You are flying the rover when the
save opens, the capsule is its target, and it is too far away to be loaded: the instruments read nothing until you
switch to it.

**The save is made with this mod**, under Real Solar System 20.2.0.0. Once the rover was there, the capsule was
switched to once with this mod, left to come to rest on its ground, then the rover switched back to and the game
saved. A save made without this mod holds the capsule where the ground stood in that session, and this mod builds it
elsewhere: at every switch, the capsule held into it was thrown up, then came back to rest after a few seconds of
rocking, sometimes more than the protocol waits for. Made with this mod, the save hands the capsule back on its
ground. Without this mod, it is the other way round: see below.

![The capsule switched to, on the Moon](../../imgs/non-regression/real-solar-system/switching-to-a-craft-left-parked-on-the-moon/the-capsule-switched-to.jpg)

*The capsule switched to, alone on the plain.*

**The protocol**, six rounds: load the save, record in both instruments (the line stays empty, the capsule is not
loaded); switch to the capsule as the map view's *Switch To* does; once the flight is open on it, give it four
seconds and wait for the digits to stop moving, and record again.

## Without this mod

The capsule, *Moved* once the switch has handed it to physics, and *Highest*, how far above where it was handed back
it went before coming to rest, in millimetres:

| round | *Moved*, after the switch | *Highest* |
|---|---|---|
| 1 | +4.699 | +28.982 |
| 2 | +41.418 | +802.715 |
| 3 | +38.652 | +854.404 |
| 4 | -17.130 | +0.000 |
| 5 | +8.859 | +73.920 |
| 6 | +35.762 | +710.671 |

The ground under it, *Difference* once it has come to rest, in millimetres:

| round | line 2, after the switch | *Moved* minus *Difference* |
|---|---|---|
| 1 | -93.733 | **+98.432** |
| 2 | -61.849 | **+103.267** |
| 3 | -59.587 | **+98.239** |
| 4 | -115.817 | **+98.687** |
| 5 | -89.619 | **+98.478** |
| 6 | -64.504 | **+100.265** |

Over the series:

| what | spread |
|---|---|
| distance to the centre | 1,744.2 km |
| float step there | 125 mm |
| *On rails*, every line read | 0.000 mm |
| *Settled*, after the switch | 58.549 mm |
| *Difference*, after the switch | 56.230 mm |
| *Moved* minus *Difference*, after the switch | 5.028 mm |
| the height KSP computes, every line read | 4.978 mm |

The ground under the capsule is built somewhere else at each switch, over 56.2 mm, almost half a float step. The
save holds the capsule where this mod puts the ground; without it, the ground comes back up to 39 mm above that
(*Difference* −59.6 mm at round 3, against −98.4 mm with this mod) or 17 mm below it. Held into the ground, the
capsule is thrown up at five switches of six, by as much as 0.85 m; it comes back down onto the ground each time,
*Moved* minus *Difference* within 5.0 mm. Real Solar System's workaround ran at every load and every switch, 12
times, and never moved a craft: no `Moving Vessel` line in `KSP.log`.

## With this mod

The same save, the same protocol; this mod is the only difference.

| round | *Moved*, after the switch | *Highest* |
|---|---|---|
| 1 | -0.063 | +0.139 |
| 2 | -0.115 | +0.052 |
| 3 | +0.036 | +0.072 |
| 4 | -0.027 | +0.141 |
| 5 | -0.054 | +0.027 |
| 6 | -0.070 | +0.002 |

| round | line 2, after the switch | *Moved* minus *Difference* |
|---|---|---|
| 1 | -98.416 | **+98.353** |
| 2 | -98.420 | **+98.305** |
| 3 | -98.421 | **+98.457** |
| 4 | -98.443 | **+98.416** |
| 5 | -98.435 | **+98.381** |
| 6 | -98.439 | **+98.369** |

| what | spread |
|---|---|
| distance to the centre | 1,744.2 km |
| float step there | 125 mm |
| *On rails*, every line read | 0.000 mm |
| *Settled*, after the switch | 0.151 mm |
| *Difference*, after the switch | 0.027 mm |
| *Moved* minus *Difference*, after the switch | 0.152 mm |
| the height KSP computes, every line read | 0.004 mm |

The ground comes back to the same place at every switch, within 0.027 mm, and the capsule with it, within 0.151 mm:
it does not move off the ground it was saved on, by 0.115 mm at most. Its `KSP.log` has `[NMW/Terrain] Terrain fix
installed`, then the Moon `terrain placed in double precision`; the safeguard never fired. Real Solar System's
workaround ran 12 times, as without this mod, and never moved a craft. What is left of *Difference*, −98.4 mm, is the
same at every switch: the collision mesh of flat triangles against the height KSP computes, not a move.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods, those of other authors at the latest version it
offers on the day of the run, which `extract.py` reads in `KSP.log`. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock install,
kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/terrain/automation/`](../../../../../ksp-auto-tests/ground/terrain/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `terrain-rss`, and the saves put into it | `_setup` | `python setup.py` |
| The install: Real Solar System, without this mod or with it | `switching-to-a-craft-left-parked-on-the-moon` | `python setup.py --install rss-stock` (or `rss-fix`) |
| The protocol, on the same install | `switching-to-a-craft-left-parked-on-the-moon` | `python run.py --install rss-stock --log switches-rss-stock.log.gz > switches-rss-stock.txt` |

`run.py` prints a raw log: one section per line of the protocol, one line per reading of the game. From it and the
`KSP.log` of the session, `extract.py` writes the tables of this page, and `validate.py --install rss-stock` (or
`rss-fix`) checks what this page says of them, one PASS or FAIL per claim: that the workaround runs at every load and
every switch, that every line is recorded where the protocol puts it, the capsule not loaded then flown, and handed
back where the save put it; without this mod, that the ground spreads over more than a tenth of a float step; with
it, that the ground stays within 0.5 mm and the capsule within a tenth of a float step, resting by as much as the
ground moved, that nothing moves a craft onto the ground, and that this mod placed the terrain of the Moon without
its safeguard firing. Each script tells how to run it. A run takes five to six minutes.

The save, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/terrain/non-regression/real-solar-system/switching-to-a-craft-left-parked-on-the-moon/`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/switching-to-a-craft-left-parked-on-the-moon/):

- the save: [`terrain-switching-to-a-craft-left-parked-on-the-moon.sfs.zip`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/switching-to-a-craft-left-parked-on-the-moon/terrain-switching-to-a-craft-left-parked-on-the-moon.sfs.zip);
- without this mod: [`switches-rss-stock.txt`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/switching-to-a-craft-left-parked-on-the-moon/switches-rss-stock.txt),
  [`switches-rss-stock.log.gz`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/switching-to-a-craft-left-parked-on-the-moon/switches-rss-stock.log.gz);
- this mod as installed: [`switches-rss-fix.txt`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/switching-to-a-craft-left-parked-on-the-moon/switches-rss-fix.txt),
  [`switches-rss-fix.log.gz`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/switching-to-a-craft-left-parked-on-the-moon/switches-rss-fix.log.gz).
