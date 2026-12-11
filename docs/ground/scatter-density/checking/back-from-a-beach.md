# Checking the scatter density: back from a beach

Part of [No More Workarounds](../../../../README.md#ground), [Scatter Density](../README.md#checked): the measurement
that checks [its culprit](../the-culprit.md), a craft back home from a beach, on stock and with this mod.

[KSP Diag - Scatter](https://github.com/lhervier/KSP-Diag-Scatter) lists the ten objects of scatter nearest to a
craft, the nearest first, each named after its terrain quad, its kind and its rank among the objects of its quad: stock
grows the scatter of a quad from a seed, so the same object comes back under the same name every time its quad is
built ([its page](https://github.com/lhervier/KSP-Diag-Scatter/blob/main/docs/what-it-measures.md)). Read before and
after a stay by the sea, that list tells whether the trees and the grass around the craft came back.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so every run on this page is played in an install that has it: KSP 1.12.5 with Harmony, ModuleManager,
KSP Community Fixes 1.41.1, the instrument, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer),
which plays the protocol — and this mod as installed, or not.

## The protocol

The save `scatter-density-back-from-a-beach`: a single Mk1 command pod landed on Kerbin, about 8 km north-west of
the KSC, where the scatter is grass and trees. In a sandbox game, terrain scatter on (*Settings → Graphics → Terrain
Scatters*), the window of Diag Scatter open (`Alt+F6`):

1. **Load the save**, and with *Set Position* of the cheat menu (`Alt+F12`), put the pod down where it stands, its
   latitude and longitude as the save gives them: **home**. Once the list of the nearest objects stops changing, note
   it.
2. **Put the pod down on the island of the Island Airfield**, latitude −1.51°, longitude −72.02°, some 30 km south-east
   of home: a small island, beach on every side, whose terrain stock builds as the pod lands: **the island**.
3. **Put the pod down home again**, at the same latitude and longitude as in step 1: **home again**. Once the list
   stops changing, compare it with the one of step 1.

The island is far enough from home for stock to take the terrain of home apart while the pod is there, and to build it
again when the pod comes back, after the island.

## On stock

| stop | where | pod at (latitude, longitude) | objects listed | the nearest, from the pod (m) | kinds |
|---|---|---|---|---|---|
| 1 | home | 0.26965, -75.27827 | 10 | 84.0 | 9 `Grass00`, 1 `Tree00` |
| 2 | the island | -1.51001, -72.02001 | 3 | 3,293.1 | 3 `boulder` |
| 3 | home again | 0.26967, -75.27826 | 0 | none | none |

| object | first visit, from the pod (m) | second visit | above the ground, change (mm) |
|---|---|---|---|
| `Kerbin Zn3010000130 / Grass00 #73` | 84.0 | gone | none |
| `Kerbin Zn3010000130 / Grass00 #26` | 85.8 | gone | none |
| `Kerbin Zn3010000130 / Grass00 #37` | 91.2 | gone | none |
| `Kerbin Zn3010000130 / Grass00 #36` | 141.3 | gone | none |
| `Kerbin Zn3010000130 / Grass00 #5` | 144.6 | gone | none |
| `Kerbin Zn3010000130 / Grass00 #94` | 156.1 | gone | none |
| `Kerbin Zn3010000130 / Grass00 #10` | 161.1 | gone | none |
| `Kerbin Zn3010000130 / Tree00 #1` | 171.9 | gone | none |
| `Kerbin Zn3010000130 / Grass00 #7` | 171.1 | gone | none |
| `Kerbin Zn3010000130 / Grass00 #101` | 174.0 | gone | none |

**Home again, nothing grows around the pod.** None of the ten objects of home comes back, and the list is empty: no
tree, no tuft of grass left within its reach. The island itself grows no grass on stock: its three objects, kilometres
away, are rocks, which no beach takes off.

## This mod as installed

| stop | where | pod at (latitude, longitude) | objects listed | the nearest, from the pod (m) | kinds |
|---|---|---|---|---|---|
| 1 | home | 0.26965, -75.27827 | 10 | 84.0 | 9 `Grass00`, 1 `Tree00` |
| 2 | the island | -1.51001, -72.02001 | 10 | 940.9 | 10 `Grass00` |
| 3 | home again | 0.26967, -75.27826 | 10 | 84.1 | 9 `Grass00`, 1 `Tree00` |

| object | first visit, from the pod (m) | second visit | above the ground, change (mm) |
|---|---|---|---|
| `Kerbin Zn3010000130 / Grass00 #73` | 84.0 | found, 84.1 m | 0.008 |
| `Kerbin Zn3010000130 / Grass00 #26` | 85.8 | found, 85.7 m | 0.000 |
| `Kerbin Zn3010000130 / Grass00 #37` | 91.2 | found, 91.0 m | 0.000 |
| `Kerbin Zn3010000130 / Grass00 #36` | 141.3 | found, 141.4 m | 0.003 |
| `Kerbin Zn3010000130 / Grass00 #5` | 144.6 | found, 144.4 m | 0.004 |
| `Kerbin Zn3010000130 / Grass00 #94` | 156.1 | found, 156.3 m | 0.000 |
| `Kerbin Zn3010000130 / Grass00 #10` | 161.1 | found, 161.0 m | 0.001 |
| `Kerbin Zn3010000130 / Tree00 #1` | 171.9 | found, 172.0 m | 0.000 |
| `Kerbin Zn3010000130 / Grass00 #7` | 171.1 | found, 171.0 m | 0.000 |
| `Kerbin Zn3010000130 / Grass00 #101` | 174.0 | found, 173.8 m | 0.000 |

**Home again, every object is back where it was.** The ten objects of home come back, each as high against the ground
as before, within 0.008 mm. The island grows its grass, the nearest tuft 941 m from the pod.

## What the measurements say

**After a stay on a beach, stock grows no trees and no grass where the craft goes next, and this mod grows them as
before.** On stock, the trees and the grass the island's beaches take off are carried to the next quads built: those
of the island first, then those of home. With this mod, each quad grows its own, and the pod finds home as it left it.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/scatter-density/automation/`](../../../../ksp-auto-tests/ground/scatter-density/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `scatter-density`, and the save made by hand put into it | `_setup` | `python setup.py` |
| The install: on stock, or with this mod | `back-from-a-beach` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `back-from-a-beach` | `python run.py --install stock --log beach-stock.log.gz > beach-stock.txt` |

`run.py` puts the pod down three times, as *Set Position* does, and at each stop waits for the list of the nearest
objects to name the same objects three seconds in a row; it prints a raw log, one section per stop. From it and the
`KSP.log` of the session, `extract.py` writes the tables of this page, and `validate.py --install stock` (or `fix`)
checks what this page says of them, one PASS or FAIL per claim: three stops, the pod put down and the list read at
each, home again within 5 m of home, ten objects listed at home; on stock, that at least half of the objects of home
are gone home again; with this mod, that every one is found again; every object found again as high against the
ground as before, within 1 mm. Each script tells how to run it. A run takes about two minutes.

The save, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/scatter-density/checking/back-from-a-beach/`](../../../../ksp-auto-tests/ground/scatter-density/checking/back-from-a-beach/):

- the save: [`scatter-density-back-from-a-beach.sfs.zip`](../../../../ksp-auto-tests/ground/scatter-density/checking/back-from-a-beach/scatter-density-back-from-a-beach.sfs.zip),
  the same as [the scatter's](../../scatter/checking/loading.md);
- on stock: [`beach-stock.txt`](../../../../ksp-auto-tests/ground/scatter-density/checking/back-from-a-beach/beach-stock.txt), [`beach-stock.log.gz`](../../../../ksp-auto-tests/ground/scatter-density/checking/back-from-a-beach/beach-stock.log.gz);
- this mod as installed: [`beach-fix.txt`](../../../../ksp-auto-tests/ground/scatter-density/checking/back-from-a-beach/beach-fix.txt), [`beach-fix.log.gz`](../../../../ksp-auto-tests/ground/scatter-density/checking/back-from-a-beach/beach-fix.log.gz).
