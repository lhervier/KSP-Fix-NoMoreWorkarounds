# Real Solar System: coming back to a craft left parked, on the Moon

Part of [No More Workarounds](../../../../../README.md#ground), [Terrain](../../README.md#non-regression-tests): one
non-regression test, on Real Solar System.

**Status: checked, no problem — a craft left parked on the Moon comes back to the same ground, as on Kerbin.** Over six
round trips of a rover, the ground under the parked capsule comes back within 0.049 mm with this mod, against
107.4 mm without it.

## Why

Every other reading of the ground under Real Solar System loads a landed craft again. A craft left parked
and come back to is not loaded from a save: the game unloads it when the rover drives away, and builds the
quads under it again when the rover comes back, after the floating origin has moved. If this mod broke
something there, the parked craft would sit higher or lower than its ground when the player comes back to
it. On stock, that is [Checking the culprit: coming back to a craft left parked](../../checking/approach.md),
on Kerbin.

**Why the Moon rather than Earth.** Once the parked craft is unloaded, the rover crosses a move of the
floating origin every 500 m, at full speed. On Earth, without this mod, the ground under a rover jumps by
30 to 376 mm at such a move
([Checking the ground: driving on while the world moves](../../checking/driving.md#on-earth-in-real-solar-system)):
a step the rover would take several times per round trip, in the session that has to bring it back to its
starting spot each time. The bodies of Real Solar System as large as Kerbin, whose float step is Kerbin's
62.5 mm, are too light to drive on: from 0.15 m/s² on Tethys to 0.36 m/s² on Titania, against 0.49 m/s²
on Minmus. The Moon has the gravity of the Mun, 1.62 m/s², and a float step of 125 mm at the ground,
twice Kerbin's and a quarter of Earth's; it is still a body of Kopernicus, almost nine times the size of
the Mun.

## The test

The protocol of [Checking the culprit: coming back to a craft left parked](../../checking/approach.md#the-protocol),
with its instruments, on [Real Solar System](https://github.com/KSP-RO/RealSolarSystem): KSP 1.12.5 with Harmony,
ModuleManager, KSP Community Fixes 1.41.1,
[KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel),
[KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight) and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol; Real Solar System as
released and what it requires, at the latest version CKAN offered on the day of the runs, as `KSP.log` gives it: Real
Solar System 20.1.3.0, Kopernicus 248, Modular Flight Integrator 1.2.10.0, KSPTextureLoader 1.0.36, and the RSS textures
at 2048 — and this mod, or not.

**The save**, made without this mod: the two craft of the approach protocol in the Sea of Tranquillity, at the landing
site of Apollo 11, in the lunar morning. The craft the readings are about, a Mk1 command pod on an FL-T100 tank, is
landed at latitude 0.6741°, longitude 23.4730°, and is the target of the rover, landed 25 m to its south, facing
south, the way it drives off. The ground on the way is gentle: over the 3.3 km south of the pod, its slope stays under
1.5° and it rises by 32 m. The save also holds a capsule left on Mars by an earlier test, which plays no part here.

![The rover at its starting spot on the Moon, the parked capsule 25 m beyond it](../../imgs/non-regression/real-solar-system/coming-back-to-a-craft-left-parked-on-the-moon/the-save.jpg)

*The rover at its starting spot, seen from the south, the parked capsule beyond it.*

The rover of the save is set for the low gravity of the Moon: its reaction wheel is off, its wheels have their
friction at the highest, their traction control at 5 and their motor limited to 17 %. Without those last two, it tips
over when it speeds up to 8 m/s. Set so, it holds 10 m/s, and brakes over long distances: it drives at 10 m/s at most,
and comes back onto its starting spot at 2 m/s from 150 m away.

## Without this mod

The craft, *Moved* once physics has taken it over again, in millimetres:

| round trip | *Moved*, back in physics |
|---|---|
| start: the save loaded | +26.434 |
| 1 | +107.187 |
| 2 | -73.322 |
| 3 | +43.388 |
| 4 | -32.279 |
| 5 | -16.365 |
| 6 | +12.293 |

The ground under it, *Difference*, in millimetres:

| round trip | line 2, before | line 4, back in range | line 5, settled | across the round trip |
|---|---|---|---|---|
| 1 | -126.388 | -19.056 | -19.036 | **+107.352** |
| 2 | -19.036 | -92.610 | -92.616 | **-73.580** |
| 3 | -92.616 | -48.559 | -49.241 | **+43.374** |
| 4 | -49.241 | -81.647 | -81.648 | **-32.407** |
| 5 | -81.648 | -97.985 | -98.000 | **-16.352** |
| 6 | -98.000 | -85.407 | -85.374 | **+12.626** |

Over the series:

| what | spread |
|---|---|
| distance to the centre | 1,744.2 km |
| float step there | 125 mm |
| *On rails*, from line 2 to line 4, at most | 0.001 mm |
| *Settled*, at the start and after each round trip | 107.183 mm |
| *Difference*, the same | 107.352 mm |
| *Difference*, from line 4 to line 5, at most | 0.682 mm |
| the height KSP computes, every line read | 0.167 mm |

As on Kerbin, the game holds the craft where it was while it is away, to a thousandth of a millimetre, and the ground
under it comes back somewhere else after every round trip, and the craft with it: from 12.6 to 107.4 mm, upwards as
often as downwards. It has moved before the craft comes back: from line 4, the craft still packed, to line 5, the
ground moves by 0.682 mm at most.

Real Solar System's ground workaround runs each time a landed craft goes off rails: twice as the scene opens, then
once per round trip, 8 times in the session. It moved the parked craft once, at the first round trip, the only one where it came back more than 10 cm off: `Moving Vessel
up 0.107m` in `KSP.log`, the *Moved* +107.187 mm of that round trip.

## With this mod

The same save, the same protocol; this mod is the only difference.

| round trip | *Moved*, back in physics |
|---|---|
| start: the save loaded | +54.179 |
| 1 | +0.000 |
| 2 | +0.000 |
| 3 | +0.000 |
| 4 | +0.000 |
| 5 | +0.141 |
| 6 | +0.000 |

| round trip | line 2, before | line 4, back in range | line 5, settled | across the round trip |
|---|---|---|---|---|
| 1 | -99.547 | -99.517 | -99.517 | **+0.030** |
| 2 | -99.517 | -99.562 | -99.562 | **-0.045** |
| 3 | -99.562 | -99.566 | -99.566 | **-0.004** |
| 4 | -99.566 | -99.560 | -99.560 | **+0.006** |
| 5 | -99.560 | -99.511 | -99.561 | **-0.001** |
| 6 | -99.561 | -99.545 | -99.545 | **+0.016** |

| what | spread |
|---|---|
| distance to the centre | 1,744.2 km |
| float step there | 125 mm |
| *On rails*, from line 2 to line 4, at most | 0.003 mm |
| *Settled*, at the start and after each round trip | 0.149 mm |
| *Difference*, the same | 0.049 mm |
| *Difference*, from line 4 to line 5, at most | 0.050 mm |
| the height KSP computes, every line read | 0.000 mm |

The save was made without this mod: at its first load, the craft settles once onto the ground as this mod builds it,
54.2 mm away ([existing saves](../../../../common/existing-saves.md)). From then on, it comes back after every round
trip within 0.149 mm, and the ground under it within 0.049 mm. Its `KSP.log` has `[NMW/Terrain] Terrain fix
installed`, then the Moon `terrain placed in double precision`; the safeguard never fired. Real Solar System's
workaround runs as often as without this mod, and never moves the craft: no `Moving Vessel` line.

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
| The install: Real Solar System, without this mod or with it | `coming-back-to-a-craft-left-parked-on-the-moon` | `python setup.py --install rss-stock` (or `rss-fix`) |
| The protocol, on the same install | `coming-back-to-a-craft-left-parked-on-the-moon` | `python run.py --install rss-stock --log trips-rss-stock.log.gz > trips-rss-stock.txt` |

`run.py` turns on the cheat *Infinite Electricity* first, for the rover; it changes nothing on the parked craft. It
prints a raw log: one section per line of the protocol, one line per reading of the game. From it and the `KSP.log`
of the session, `extract.py` writes the tables of this page, and `validate.py --install rss-stock` (or `rss-fix`)
checks what this page says of them, one PASS or FAIL per claim: that the workaround runs at least once per round
trip, that every line is recorded where the protocol puts it and the craft held where it was while away; without this
mod, that the ground spreads over more than a tenth of a float step and has moved before physics takes the craft
over; with it, that the ground stays within 0.5 mm and the craft within a tenth of a float step, that nothing moves
the craft onto the ground, and that this mod placed the terrain of the Moon without its safeguard firing. Each script
tells how to run it. A run takes about eighty minutes; do not let the computer go to sleep meanwhile.

The save, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/terrain/non-regression/real-solar-system/coming-back-to-a-craft-left-parked-on-the-moon/`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/coming-back-to-a-craft-left-parked-on-the-moon/):

- the save: [`terrain-coming-back-to-a-craft-left-parked-on-the-moon.sfs.zip`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/coming-back-to-a-craft-left-parked-on-the-moon/terrain-coming-back-to-a-craft-left-parked-on-the-moon.sfs.zip);
- without this mod: [`trips-rss-stock.txt`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/coming-back-to-a-craft-left-parked-on-the-moon/trips-rss-stock.txt),
  [`trips-rss-stock.log.gz`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/coming-back-to-a-craft-left-parked-on-the-moon/trips-rss-stock.log.gz);
- this mod as installed: [`trips-rss-fix.txt`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/coming-back-to-a-craft-left-parked-on-the-moon/trips-rss-fix.txt),
  [`trips-rss-fix.log.gz`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/coming-back-to-a-craft-left-parked-on-the-moon/trips-rss-fix.log.gz).
