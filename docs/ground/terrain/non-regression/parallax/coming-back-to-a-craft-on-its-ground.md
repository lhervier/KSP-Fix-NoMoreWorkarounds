# Parallax: coming back to a craft on its ground

Part of [No More Workarounds](../../../../../README.md#ground), [Terrain](../../README.md#non-regression-tests): one
non-regression test, on Parallax.

**Status: checked in the tundra of Kerbin, no problem — with Parallax installed, a craft left parked comes back as it
does without Parallax.** Over six round trips of a rover, the ground under the parked capsule comes back within
0.047 mm with this mod, and the capsule within 0.043 mm, never moving once back in physics; without it, the ground
comes back within 36.7 mm, and the capsule pops up by up to 148 mm.

[Parallax Continued](https://github.com/Gameslinx/Parallax-Continued) draws the terrain with shaders of its own, and
hangs its rocks and trees from the terrain quads this mod places
([what it does with the ground](what-it-does-with-the-ground.md)). A craft left parked and come back to is not loaded
from a save: the game unloads it when the rover drives away, and builds the quads under it again when the rover comes
back, after the floating origin has moved. If this mod placed them less well under Parallax, the parked craft would
sit higher or lower than its ground when the player comes back to it, as it does without this mod.

## Where to drive

The rover drives over 3 km away in a straight line, and back. On the ground of Parallax, that line has to stay clear
of every object of its scatter with a collider: a rock or a tree on the way stops the rover. On Kerbin, the oaks of
Parallax grow from 52 m up, its pines from 140 m, its palms, cacti and baobabs from 30 to 50 m, none of them in the
tundra (`Parallax_StockScatterTextures/Configs/Kerbin.cfg`, in Parallax Continued 1.1.2); the pines that stand there
are of the stock scatter, which has no collider: a rover driven into one goes through it. The grass west of the KSC,
where [the approach protocol](../../checking/approach.md#the-protocol) parks its craft, lies at about 65 m, where the
oaks of Parallax can grow.

## The test

The protocol of [Checking the culprit: coming back to a craft left parked](../../checking/approach.md#the-protocol),
with its instruments, under Parallax: KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1,
[KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel),
[KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight) and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol; Parallax Continued with
its stock textures and what it requires, and [Deferred](https://github.com/LGhassen/Deferred), which Parallax
recommends, all at the latest version CKAN offered on the day of the runs: Parallax Continued 1.1.2 (its assembly
says 1.0.0 in `KSP.log`, whatever the release), Kopernicus release 257, Modular Flight Integrator 1.2.10.0,
KSPTextureLoader 1.0.47, KSPBurst 1.7.4.15, Deferred 1.3.5.0 and Shabby 0.4.2, as `KSP.log` gives them — and this mod,
or not.

**The save**, made without this mod: the two craft of the approach protocol, in the tundra of
Kerbin at 72° north, around midday. The craft the readings are about, a Mk1 command pod on an FL-T100 tank, is landed
at latitude 72.0008°, longitude 29.9958°, and is the target of the rover, landed 26 m to its south-east, facing
south-east, the way it drives off. It is loaded once; six round trips of the rover, south-east and back, in a single
flight.

![The rover at its starting spot in the tundra of Kerbin, the parked capsule to its left, 26 m away](../../imgs/non-regression/parallax/coming-back-to-a-craft-on-its-ground/the-save.jpg)

*The save, seen from behind the rover, the way it drives off.*

## Without this mod

The craft, *Moved* once physics has taken it over again, in millimetres:

| round trip | *Moved*, back in physics |
|---|---|
| start: the save loaded | +41.380 |
| 1 | -36.882 |
| 2 | +15.536 |
| 3 | +8.248 |
| 4 | -13.661 |
| 5 | -0.560 |
| 6 | +27.181 |

The ground under it, *Difference*, in millimetres:

| round trip | line 2, before | line 4, back in range | line 5, settled | across the round trip |
|---|---|---|---|---|
| 1 | +860.365 | +823.592 | +823.631 | **-36.734** |
| 2 | +823.631 | +839.150 | +838.804 | **+15.173** |
| 3 | +838.804 | +847.046 | +846.991 | **+8.187** |
| 4 | +846.991 | +833.386 | +833.411 | **-13.580** |
| 5 | +833.411 | +832.889 | +832.893 | **-0.519** |
| 6 | +832.893 | +860.225 | +859.641 | **+26.748** |

Over the series:

| what | spread |
|---|---|
| distance to the centre | 600.4 km |
| float step there | 62.5 mm |
| *On rails*, from line 2 to line 4, at most | 0.030 mm |
| *Settled*, at the start and after each round trip | 36.901 mm |
| *Difference*, the same | 36.719 mm |
| *Difference*, from line 4 to line 5, at most | 0.584 mm |
| the height KSP computes, every line read | 0.572 mm |

*Highest*, how far above *On rails* the craft went before it came to rest, back in physics: 288.047 mm as the save
loads, 59.237, 22.664 and 148.425 mm after round trips 2, 3 and 6, nothing after the others.

As without Parallax, the ground under the parked craft comes back somewhere else after every round trip, and the
craft with it: from 0.5 to 36.7 mm, upwards as often as downwards. Where the ground comes back inside the capsule, the
capsule pops up as physics takes it over again, by up to 148 mm. It has moved before the craft comes back: from line 4,
the craft still packed, to line 5, the ground moves by 0.584 mm at most.

## With this mod

The same save, the same protocol; this mod is the only difference. Its `KSP.log` has
`[NMW/Terrain] Terrain fix installed`, then `terrain placed in double precision` for Kerbin; the safeguard, which
leaves the terrain of a body as stock builds it when a correction is too large to be a rounding error, never fired.

| round trip | *Moved*, back in physics |
|---|---|
| start: the save loaded | +1.042 |
| 1 | +0.000 |
| 2 | +0.000 |
| 3 | +0.000 |
| 4 | +0.000 |
| 5 | +0.000 |
| 6 | +0.000 |

| round trip | line 2, before | line 4, back in range | line 5, settled | across the round trip |
|---|---|---|---|---|
| 1 | +818.089 | +818.103 | +818.103 | **+0.013** |
| 2 | +818.103 | +818.111 | +818.111 | **+0.009** |
| 3 | +818.111 | +818.092 | +818.092 | **-0.019** |
| 4 | +818.092 | +818.081 | +818.081 | **-0.012** |
| 5 | +818.081 | +818.102 | +818.102 | **+0.022** |
| 6 | +818.102 | +818.065 | +818.065 | **-0.037** |

| what | spread |
|---|---|
| distance to the centre | 600.4 km |
| float step there | 62.5 mm |
| *On rails*, from line 2 to line 4, at most | 0.038 mm |
| *Settled*, at the start and after each round trip | 0.043 mm |
| *Difference*, the same | 0.047 mm |
| *Difference*, from line 4 to line 5, at most | 0.000 mm |
| the height KSP computes, every line read | 0.008 mm |

*Highest*: 1.044 mm as the save loads, nothing after any round trip.

The save was made without this mod: at its first load, the craft settles once onto the ground as this mod builds it,
1.0 mm away ([existing saves](../../../../common/existing-saves.md)). From then on, it comes back after every round
trip within 0.043 mm, and the ground under it within 0.047 mm: the same as without Parallax
([Checking the culprit: coming back to a craft left parked](../../checking/approach.md#this-mod-as-installed)).

Two things differ from the approach page, with this mod as without it. What is left of *Difference* is +818 mm, where
it is a few millimetres on the grass west of the KSC: the collision surface is made of triangles whose corners alone
lie at the height KSP computes, some 66 m apart on Kerbin, and where the ground is not flat at that scale, a triangle
passes above or below it; under the capsule, in the tundra, it passes 0.82 m above, round trip after round trip. And
*On rails* reads the same at line 2 and line 4 within a few hundredths of a millimetre (0.030 mm without this mod,
0.038 with it), where it is a thousandth on the approach page, as in the first runs of this test, on Parallax 1.0.5.
That is the instrument: Diag Landed Vessel takes the distance to the centre of the body from the position of the
craft in the Unity scene, which Unity holds in single precision, and back in range at line 4, the craft lies some
2 km from the floating origin, where the step of a float is 0.24 mm. The game hands it back where it held it: with
the craft held on rails by [KSP Diag - On Rails](https://github.com/lhervier/KSP-Diag-OnRails) after a round trip,
its latitude, longitude and altitude, in double precision, are those it had before, to the last digit, while Diag
Landed Vessel reads 0.002 mm less. So the page checks *On rails* within 0.1 mm, still far below what the ground moves
without this mod.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods, those of other authors at the latest version it
offers on the day of the run, which `extract.py` reads in `KSP.log`. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock install,
kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/terrain/automation/`](../../../../../ksp-auto-tests/ground/terrain/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `terrain-kopernicus`, and the saves put into it | `_setup` | `python setup.py` |
| The install: under Parallax, without this mod or with it | `coming-back-to-a-craft-on-its-ground` | `python setup.py --install parallax-stock` (or `parallax-fix`) |
| The protocol, on the same install | `coming-back-to-a-craft-on-its-ground` | `python run.py --install parallax-stock --log trips-parallax-stock.log.gz > trips-parallax-stock.txt` |

`run.py` turns on the cheat *Infinite Electricity* first, for the rover; it changes nothing on the parked craft. It
prints a raw log: one section per line of the protocol, one line per reading of the game. From it and the `KSP.log` of
the session, `extract.py` writes the tables of this page, and `validate.py --install parallax-stock` (or
`parallax-fix`) checks what this page says of them, one PASS or FAIL per claim: that Parallax and Kopernicus ran, that
every line is recorded where the protocol puts it and the craft handed back within 0.1 mm of where KSP held it;
without this mod, that the ground spreads over more than a tenth of a float step; with it, that the ground stays
within 0.1 mm and the craft within a tenth of a float step, and that this mod placed the terrain of Kerbin without its
safeguard firing. Each script tells how to run it. Each run takes about fifty-five minutes; do not let the computer go
to sleep meanwhile.

The save, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/terrain/non-regression/parallax/coming-back-to-a-craft-on-its-ground/`](../../../../../ksp-auto-tests/ground/terrain/non-regression/parallax/coming-back-to-a-craft-on-its-ground/):

- the save: [`terrain-coming-back-to-a-craft-on-its-ground.sfs.zip`](../../../../../ksp-auto-tests/ground/terrain/non-regression/parallax/coming-back-to-a-craft-on-its-ground/terrain-coming-back-to-a-craft-on-its-ground.sfs.zip);
- without this mod: [`trips-parallax-stock.txt`](../../../../../ksp-auto-tests/ground/terrain/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trips-parallax-stock.txt),
  [`trips-parallax-stock.log.gz`](../../../../../ksp-auto-tests/ground/terrain/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trips-parallax-stock.log.gz);
- this mod as installed: [`trips-parallax-fix.txt`](../../../../../ksp-auto-tests/ground/terrain/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trips-parallax-fix.txt),
  [`trips-parallax-fix.log.gz`](../../../../../ksp-auto-tests/ground/terrain/non-regression/parallax/coming-back-to-a-craft-on-its-ground/trips-parallax-fix.log.gz).
