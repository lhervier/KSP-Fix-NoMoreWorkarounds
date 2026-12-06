# Real Solar System: coming back to a craft left parked, on the Moon

Part of [No More Workarounds](../../../../../README.md#ground), [Terrain](../../README.md#non-regression-tests): one
non-regression test, on Real Solar System.

**Status: checked, no problem — a craft left parked on the Moon comes back to the same ground, as on Kerbin.** Over six
round trips of a rover, the ground under the parked capsule comes back within 0.043 mm with this mod, against
96.6 mm without it.

## Why

Every other reading of the ground under Real Solar System loads a landed craft again. A craft left parked
and come back to is not loaded from a save: the game unloads it when the rover drives away, and builds the
quads under it again when the rover comes back, after the floating origin has moved. If this mod broke
something there, the parked craft would sit higher or lower than its ground when the player comes back to
it. On stock, that is [Checking the culprit: coming back to a craft left parked](../../checking/approach.md),
on Kerbin.

**Why the Moon rather than Earth.** Once the parked craft is unloaded, the rover crosses a move of the
floating origin every 500 m, at full speed. On Earth, without this mod, the ground under a rover jumps by
22 to 164 mm at such a move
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
Solar System 20.2.0.0, Kopernicus 257, Modular Flight Integrator 1.2.10.0, KSPTextureLoader 1.0.47, and the RSS textures
at 2048 — and this mod, or not.

**The save** holds the two craft of the approach protocol in the Sea of Tranquillity, at the landing site of Apollo 11,
in the lunar morning. The craft the readings are about, a Mk1 command pod on an FL-T100 tank, is landed at latitude
0.6741°, longitude 23.4730°, and is the target of the rover, landed 25 m to its south, facing south, the way it drives
off. The ground on the way is gentle: over the 3.3 km south of the pod, its slope stays under 1.5° and it rises by
32 m. The save also holds a capsule left on Mars by an earlier test, which plays no part here.

**Two saves.** The save was made by hand, without this mod, under Real Solar System 20.1.3:
[`terrain-coming-back-to-a-craft-left-parked-on-the-moon`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/coming-back-to-a-craft-left-parked-on-the-moon/terrain-coming-back-to-a-craft-left-parked-on-the-moon.sfs.zip).
It is the starting point, but not the save this page loads: the ground of the Moon of 20.2.0.0, the release CKAN
offers, lies 135 mm below that of 20.1.3. So it is first **saved again with this mod**: loaded once with Real Solar
System 20.2.0.0 and this mod, left until the rover lies still, and saved as
[`terrain-coming-back-to-a-craft-left-parked-on-the-moon-save-again`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/coming-back-to-a-craft-left-parked-on-the-moon/terrain-coming-back-to-a-craft-left-parked-on-the-moon-save-again.sfs.zip).
That load moved the rover 11.1 mm up, after it rose to 57.2 mm; KSP did not move it itself. What this mod writes into
a save is then taken out of it, so that without this mod KSP loads it as a save of its own. **The second save is the
one this page loads, without this mod and with it.**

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
| start: the save loaded | +449.507 |
| 1 | +38.215 |
| 2 | -25.038 |
| 3 | +52.852 |
| 4 | +0.659 |
| 5 | +15.702 |
| 6 | -99.527 |

The ground under it, *Difference*, in millimetres:

| round trip | line 2, before | line 4, back in range | line 5, settled | across the round trip |
|---|---|---|---|---|
| 1 | -21.964 | +22.074 | +23.946 | **+45.910** |
| 2 | +23.946 | -1.113 | -5.254 | **-29.200** |
| 3 | -5.254 | +41.600 | +45.016 | **+50.271** |
| 4 | +45.016 | +49.969 | +49.601 | **+4.585** |
| 5 | +49.601 | +62.444 | +62.613 | **+13.013** |
| 6 | +62.640 | -33.754 | -33.963 | **-96.603** |

Over the series:

| what | spread |
|---|---|
| distance to the centre | 1,744.2 km |
| float step there | 125 mm |
| *On rails*, from line 2 to line 4, at most | 0.004 mm |
| *Settled*, at the start and after each round trip | 99.527 mm |
| *Difference*, the same | 96.576 mm |
| *Difference*, from line 4 to line 5, at most | 4.141 mm |
| the height KSP computes, every line read | 4.151 mm |

As on Kerbin, the game holds the craft where it was while it is away, to a thousandth of a millimetre, and the ground
under it comes back somewhere else after every round trip: from 4.6 to 96.6 mm, upwards as often as downwards. It has
moved before the craft comes back: line 4, the craft loaded again but still packed, already reads the new ground,
4.953 mm to 96.394 mm off line 2. Then, as physics takes
the capsule over, the ground moves it. Where it came back higher, the capsule held into it was thrown up, at four round
trips of six: by 188, 154, 26 and 34 mm (*Highest*, in the raw log). Where it came back lower, the capsule fell onto it:
by 25 mm at the second round trip, by 100 mm at the sixth. Either way it came down a little off its spot, and line 5
reads the ground there, up to 4.141 mm off line 4. The save itself, made with this mod, is a fraction of a float step
off the ground of stock: at its first load, the capsule was thrown 2.98 m up, and came down 450 mm higher than it was
held.

Real Solar System's ground workaround runs each time a landed craft goes off rails: twice as the scene opens, then
once per round trip, 8 times in the session. It never moved the parked craft, no `Moving Vessel` line in `KSP.log`:
the ground never came back 10 cm off, 96.6 mm at the sixth round trip, and the capsule was left to physics.

## With this mod

The same save, the same protocol; this mod is the only difference.

| round trip | *Moved*, back in physics |
|---|---|
| start: the save loaded | -0.105 |
| 1 | +0.074 |
| 2 | +0.128 |
| 3 | +0.082 |
| 4 | +0.000 |
| 5 | +0.000 |
| 6 | +0.000 |

| round trip | line 2, before | line 4, back in range | line 5, settled | across the round trip |
|---|---|---|---|---|
| 1 | -99.198 | -99.188 | -99.187 | **+0.010** |
| 2 | -99.187 | -99.194 | -99.194 | **-0.007** |
| 3 | -99.194 | -99.204 | -99.203 | **-0.009** |
| 4 | -99.203 | -99.209 | -99.209 | **-0.006** |
| 5 | -99.209 | -99.207 | -99.207 | **+0.003** |
| 6 | -99.207 | -99.231 | -99.231 | **-0.024** |

| what | spread |
|---|---|
| distance to the centre | 1,744.2 km |
| float step there | 125 mm |
| *On rails*, from line 2 to line 4, at most | 0.002 mm |
| *Settled*, at the start and after each round trip | 0.250 mm |
| *Difference*, the same | 0.043 mm |
| *Difference*, from line 4 to line 5, at most | 0.000 mm |
| the height KSP computes, every line read | 0.000 mm |

The save was made with this mod: at its first load, the craft is handed back on its ground, 0.105 mm away. It comes back
after every round trip within 0.250 mm, and the ground under it within 0.043 mm. Its `KSP.log` has `[NMW/Terrain]
Terrain fix installed`, then `terrain placed in double precision`; the safeguard never fired. Real Solar System's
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
| The sandbox game `terrain-rss`, and the saves made by hand put into it | `_setup` | `python setup.py --step 1` |
| The save saved again with this mod | `_setup` | `python setup.py --step 3` |
| The install: Real Solar System, without this mod or with it | `coming-back-to-a-craft-left-parked-on-the-moon` | `python setup.py --install rss-stock` (or `rss-fix`) |
| The protocol, on the same install | `coming-back-to-a-craft-left-parked-on-the-moon` | `python run.py --install rss-stock --log trips-rss-stock.log.gz > trips-rss-stock.txt` |

`run.py` turns on the cheat *Infinite Electricity* first, for the rover; it changes nothing on the parked craft. It
prints a raw log: one section per line of the protocol, one line per reading of the game. From it and the `KSP.log` of
the session, `extract.py` writes the tables of this page, and `validate.py --install rss-stock` (or `rss-fix`) checks
what this page says of them, one PASS or FAIL per claim: that the workaround runs at least once per round trip, that
every line is recorded where the protocol puts it and the craft held where it was while away; without this mod, that the
ground spreads over more than a tenth of a float step and has moved before physics takes the craft over, line 2 to
line 4 by more than 1 mm at every round trip; with it, that the ground stays within 0.5 mm and the craft
within a tenth of a float step, that nothing moves the craft onto the ground, and that this mod placed the terrain of
the Moon without its safeguard firing. Each script tells how to run it. A run takes about eighty minutes; do not let the
computer go to sleep meanwhile. Step 3 of `_setup`, which makes the save again, is told on
[the loading page](../../checking/loading.md#played-by-a-script).

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/terrain/non-regression/real-solar-system/coming-back-to-a-craft-left-parked-on-the-moon/`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/coming-back-to-a-craft-left-parked-on-the-moon/):

- the saves: [`terrain-coming-back-to-a-craft-left-parked-on-the-moon.sfs.zip`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/coming-back-to-a-craft-left-parked-on-the-moon/terrain-coming-back-to-a-craft-left-parked-on-the-moon.sfs.zip),
  made by hand, and [`terrain-coming-back-to-a-craft-left-parked-on-the-moon-save-again.sfs.zip`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/coming-back-to-a-craft-left-parked-on-the-moon/terrain-coming-back-to-a-craft-left-parked-on-the-moon-save-again.sfs.zip),
  saved again with this mod, which the runs load;
- saving it again: the journal of step 3 of `_setup`, [`rss-save-again.txt`](../../../../../ksp-auto-tests/ground/terrain/checking/loading/rss-save-again.txt),
  [`rss-save-again.log.gz`](../../../../../ksp-auto-tests/ground/terrain/checking/loading/rss-save-again.log.gz);
- without this mod: [`trips-rss-stock.txt`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/coming-back-to-a-craft-left-parked-on-the-moon/trips-rss-stock.txt),
  [`trips-rss-stock.log.gz`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/coming-back-to-a-craft-left-parked-on-the-moon/trips-rss-stock.log.gz);
- this mod as installed: [`trips-rss-fix.txt`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/coming-back-to-a-craft-left-parked-on-the-moon/trips-rss-fix.txt),
  [`trips-rss-fix.log.gz`](../../../../../ksp-auto-tests/ground/terrain/non-regression/real-solar-system/coming-back-to-a-craft-left-parked-on-the-moon/trips-rss-fix.log.gz).
