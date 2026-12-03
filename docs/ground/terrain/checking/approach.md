# Checking the culprit: coming back to a craft left parked

Part of [No More Workarounds](../../../../README.md#ground), [Terrain](../README.md#checked): the measurements that
check [the culprit](../the-culprit.md) on a craft left parked and come back to, in the middle of a flight. A rover
drives away from a parked craft until the game unloads it, then back until physics takes it over again: six round
trips in one single flight, on Kerbin, on stock, then with this mod.

The way a craft meets the ground that never quitting does not avoid: no save is loaded after the first, and the scene
never changes.

Two instruments take the readings, at the same moments, on the parked craft.
[KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel) reads the craft: *On rails*, its distance
to the centre of the body as the game hands it to physics; *Settled*, the same once it has come to rest; *Moved*, the
second minus the first. [KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight) reads the
ground under it: the collision surface a ray pointed straight down hits, against the height KSP computes for that
same spot; *Difference* is the first minus the second. Each instrument's page has its method.

This fix is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so every run on this page is played in an install that has it: KSP 1.12.5 with Harmony, ModuleManager,
KSP Community Fixes 1.41.1, both instruments, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer),
which drives the rover — and this mod, or not.

## The save

`terrain-approach`, a sandbox game holding two craft, 26 m apart on the flat grass west of the KSC:

- **the parked craft**, the one the readings are about: a Mk1 command pod on an FL-T100 tank, landed at latitude
  −0.0610°, longitude −74.7395°. It is already the target of the rover, so both instruments follow it from the moment
  the scene opens;
- **the rover**: a crewed rover on four wheels, with batteries and solar panels.

The parked craft meets the conditions of [the craft of the loading protocol](loading.md#the-saves): no suspension,
on a spot where it does not slide.

## The protocol

Load the save once, and **do not change scene again** — no save, no load, no trip back to the space centre. Then, for
each round trip, five records in both instruments, at the game's own distances for a landed craft (`VesselRanges` of
`Physics.cfg`: packed beyond 350 m, unloaded beyond 2500 m, loaded again under 2250 m, handed over to physics under
200 m):

| line | where | what the game is doing to the parked craft | what the line is worth |
|---|---|---|---|
| 1 | beside it | loaded, physics running on it | where the round trip before left it |
| 2 | about 700 m away | packed, still loaded | the ground before the round trip; *Moved* reads 0, a packed craft is held where it is |
| 3 | 2600 m away | unloaded | nothing to read: the proof that the round trip really happened |
| 4 | back at 2000 m | loaded again, still packed | the height the game hands the craft back at, and the ground it comes back to |
| 5 | back beside it, a few seconds after physics took it over | loaded, physics running | **the measurement** |

At line 5, wait for the digits to stop moving: the craft settles for a second or two after physics takes it over.
Then do it again: one round trip says nothing, the series does.

⚠️ **Do not save while the round trips are running.** Saving would write the craft's current height into the save,
and the next round trip would start from that instead.

If nothing were wrong, the craft would come back at the same place after every round trip, and so would the ground
under it.

## On stock

The craft, *Moved* once physics has taken it over again, in millimetres:

| round trip | *Moved*, back in physics |
|---|---|
| start: the save loaded | +23.037 |
| 1 | -16.481 |
| 2 | +48.721 |
| 3 | -0.167 |
| 4 | -27.302 |
| 5 | +10.966 |
| 6 | -35.017 |

The ground under it, *Difference*, in millimetres:

| round trip | line 2, before | line 4, back in range | line 5, settled | across the round trip |
|---|---|---|---|---|
| 1 | -21.109 | -37.579 | -37.586 | **-16.477** |
| 2 | -37.586 | +11.124 | +11.104 | **+48.690** |
| 3 | +11.104 | +10.955 | +10.947 | **-0.157** |
| 4 | +10.947 | -16.350 | -16.339 | **-27.286** |
| 5 | -16.339 | -5.383 | -5.384 | **+10.955** |
| 6 | -5.384 | -40.376 | -40.383 | **-34.999** |

Over the series:

| what | spread |
|---|---|
| distance to the centre | 600.1 km |
| float step there | 62.5 mm |
| *On rails*, from line 2 to line 4, at most | 0.001 mm |
| *Settled*, at the start and after each round trip | 51.520 mm |
| *Difference*, the same | 51.488 mm |
| *Difference*, from line 4 to line 5, at most | 0.020 mm |
| the height KSP computes, every line read | 0.000 mm |

The first line is not a round trip: it is the scene opening, the craft handed back by the save, which is what
[Checking the ground: loading the same save](loading.md) is about.

The game holds the craft where it was while it is away, to a thousandth of a millimetre; the height KSP computes never
moves. Yet the ground under the craft comes back somewhere else after every round trip, and the craft with it, by as
much: from 0.2 to 48.7 mm, upwards as often as downwards. And it has moved before the craft comes back: from line 4,
the craft still packed, to line 5, once physics has taken it over, the ground moves by 0.020 mm at most.

## This mod as installed

The same save, the same protocol; this mod is the only difference.

| round trip | *Moved*, back in physics |
|---|---|
| start: the save loaded | +42.520 |
| 1 | +0.005 |
| 2 | +0.000 |
| 3 | +0.000 |
| 4 | +0.000 |
| 5 | +0.000 |
| 6 | +0.000 |

| round trip | line 2, before | line 4, back in range | line 5, settled | across the round trip |
|---|---|---|---|---|
| 1 | -1.606 | -1.607 | -1.607 | **-0.001** |
| 2 | -1.607 | -1.620 | -1.620 | **-0.012** |
| 3 | -1.620 | -1.616 | -1.616 | **+0.004** |
| 4 | -1.616 | -1.614 | -1.614 | **+0.002** |
| 5 | -1.614 | -1.612 | -1.612 | **+0.002** |
| 6 | -1.612 | -1.625 | -1.625 | **-0.013** |

| what | spread |
|---|---|
| distance to the centre | 600.1 km |
| float step there | 62.5 mm |
| *On rails*, from line 2 to line 4, at most | 0.001 mm |
| *Settled*, at the start and after each round trip | 0.005 mm |
| *Difference*, the same | 0.019 mm |
| *Difference*, from line 4 to line 5, at most | 0.000 mm |
| the height KSP computes, every line read | 0.000 mm |

The save was made without this mod: at its first load, the craft settles once onto the ground as this mod builds it,
42.5 mm away ([existing saves](../../../common/existing-saves.md)). From then on, it comes back after every round trip
within 0.005 mm, and the ground under it within 0.019 mm. Its `KSP.log` has `[NMW/Terrain] Terrain fix installed`.

## What the measurements say

- **The craft is handed back at the same place, and on stock it does not come to rest there.** While it is away the
  game holds it where it was, to a thousandth of a millimetre; once back, it settles somewhere else every time.
- **It is the ground that moves, and it has moved before the craft comes back.** The ground comes back somewhere else
  on every round trip, by as much as the craft, and it has already moved by the time the craft is back in range,
  still packed. Over the series it spreads over 51.5 mm, less than a float step at that distance from the centre of
  Kerbin, of the same size as six loads of a save there.
- **With this mod, the ground stays where it is while the craft is away.** The craft comes back within 0.005 mm and
  the ground within 0.019 mm: reload the same save, or leave a craft parked and come back to it in the middle of a
  flight, either way it comes back to the same place, on ground that is in the same place.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/terrain/automation/`](../../../../ksp-auto-tests/ground/terrain/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `terrain`, and the saves put into it | `_setup` | `python setup.py` |
| The install, on stock or with this mod | `approach` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `approach` | `python run.py --install stock --log trips-stock.log.gz > trips-stock.txt` |

`run.py` turns on the cheat *Infinite Electricity* first, for the rover: six round trips of more than six kilometres
empty its batteries faster than its panels fill them; it changes nothing on the parked craft. It prints a raw log:
one section per line of the protocol, one line per reading of the game. From it and the `KSP.log` of the session,
`extract.py` writes the tables of this page, and `validate.py --install stock` (or `fix`) checks what this page says
of them, one PASS or FAIL per claim. Each script tells how to run it. A run takes about fifty minutes; do not let the
computer go to sleep meanwhile.

The save, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/terrain/checking/approach/`](../../../../ksp-auto-tests/ground/terrain/checking/approach/):

- the save: [`terrain-approach.sfs.zip`](../../../../ksp-auto-tests/ground/terrain/checking/approach/terrain-approach.sfs.zip);
- on stock: [`trips-stock.txt`](../../../../ksp-auto-tests/ground/terrain/checking/approach/trips-stock.txt),
  [`trips-stock.log.gz`](../../../../ksp-auto-tests/ground/terrain/checking/approach/trips-stock.log.gz);
- this mod as installed: [`trips-fix.txt`](../../../../ksp-auto-tests/ground/terrain/checking/approach/trips-fix.txt),
  [`trips-fix.log.gz`](../../../../ksp-auto-tests/ground/terrain/checking/approach/trips-fix.log.gz).
