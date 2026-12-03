# Checking the culprit: switching to a craft far away

Part of [No More Workarounds](../../../../README.md#ground), [Terrain](../README.md#checked): the measurements that
check [the culprit](../the-culprit.md) on a craft switched to from two kilometres away. A save is loaded flying a
rover, then the game's *switch vessel* key flies a capsule landed 1.97 km away: six rounds, each starting by loading
the same save, on Kerbin, on stock, then with this mod.

Two instruments take the readings, at the same moments, on the capsule.
[KSP Diag - Landed Vessel](https://github.com/lhervier/KSP-Diag-LandedVessel) reads the craft: *On rails*, its distance
to the centre of the body as the game hands it to physics; *Settled*, the same once it has come to rest; *Moved*, the
second minus the first. [KSP Diag - Terrain Height](https://github.com/lhervier/KSP-Diag-TerrainHeight) reads the
ground under it: the collision surface a ray pointed straight down hits, against the height KSP computes for that
same spot; *Difference* is the first minus the second. Each instrument's page has its method.

This fix is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so every run on this page is played in an install that has it: KSP 1.12.5 with Harmony, ModuleManager,
KSP Community Fixes 1.41.1, both instruments, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer),
which plays the protocol — and this mod, or not.

## The save

`terrain-switching`, a sandbox game holding two craft, landed on the flat grass west of the KSC, 1.97 km apart on a
north–south line:

- **the capsule**, the one the readings are about: a Mk1 command pod on an FL-T100 tank, landed at latitude −0.1299°,
  longitude −74.7611°;
- **the rover**, 1.97 km to the south, at latitude −0.3180°, longitude −74.7578°. It is the craft you are flying when
  the save opens, and the capsule is already its target, so both instruments follow the capsule from the moment the
  scene opens: as the rover's target first, then, once you have switched to it, as the craft you are flying.

The capsule meets the conditions of [the craft of the loading protocol](loading.md#the-saves): no suspension, on a
spot where it does not slide. To build your own two craft instead, put them more than 500 m apart and less than
2250 m, so that the game keeps both of them loaded, the capsule packed (`VesselRanges` of `Physics.cfg`).

## The protocol

For each round, two records in both instruments:

| line | when | what the game is doing to the capsule | what the line is worth |
|---|---|---|---|
| 1 | three seconds after the save has opened, flying the rover | loaded, packed: held at the height the save recorded | the ground the loading built; *Moved* reads 0 |
| 2 | after switching to the capsule with `]`, the game's default *switch to next vessel* key: four seconds, then until the digits stop moving | flown, physics running on it | **the measurement** |

Then load the same save again: one round says nothing, the series does.

⚠️ **Do not touch the throttle of the capsule** while you are flying it. Throttling up frees a landed craft from what
holds it in place, and the next line would be measuring that.

⚠️ **Never save over the save you load.** It holds the height the capsule is handed back at, and every round must
start from that same height.

If nothing were wrong, the ground under the capsule would be at the same place at every loading, and the capsule would
come to rest at the same place.

## On stock

The capsule, *Moved* once the switch has handed it to physics, in millimetres:

| round | *Moved*, after the switch |
|---|---|
| 1 | +50.639 |
| 2 | +47.057 |
| 3 | -40.359 |
| 4 | +17.766 |
| 5 | -71.543 |
| 6 | -3.583 |

The ground under it, *Difference*, in millimetres; the last column is the capsule's *Moved* minus the ground's
*Difference* after the switch:

| round | line 1, the save opened | line 2, after the switch | across the switch | *Moved* minus *Difference* |
|---|---|---|---|---|
| 1 | +80.739 | +80.740 | +0.002 | **-30.102** |
| 2 | +77.184 | +77.184 | +0.001 | **-30.127** |
| 3 | -10.201 | -10.200 | +0.002 | **-30.159** |
| 4 | +47.885 | +47.880 | -0.005 | **-30.114** |
| 5 | -41.386 | -41.385 | +0.001 | **-30.159** |
| 6 | +26.569 | +26.568 | -0.001 | **-30.150** |

Over the series:

| what | spread |
|---|---|
| distance to the centre | 600.1 km |
| float step there | 62.5 mm |
| *On rails*, every line read | 0.001 mm |
| *Settled*, after the switch | 122.183 mm |
| *Difference*, the save opened | 122.125 mm |
| *Difference*, after the switch | 122.125 mm |
| *Difference*, across the switch, at most | 0.005 mm |
| *Moved* minus *Difference*, after the switch | 0.058 mm |
| the height KSP computes, every line read | 0.000 mm |

The capsule is held at the same height at every loading, to a thousandth of a millimetre, and the height KSP computes
never moves. Yet the ground under it is somewhere else at every loading, over 122.1 mm, and the capsule comes to rest
by as much: its *Moved* minus the ground's *Difference* reads −30.1 mm on every round, within 0.058 mm. The switch
itself moves the ground by 0.005 mm at most — the capsule settling a hair and moving the spot the ray is fired at.

## This mod as installed

The same save, the same protocol; this mod is the only difference.

| round | *Moved*, after the switch |
|---|---|
| 1 | -31.868 |
| 2 | -31.862 |
| 3 | -31.870 |
| 4 | -31.864 |
| 5 | -31.837 |
| 6 | -31.870 |

| round | line 1, the save opened | line 2, after the switch | across the switch | *Moved* minus *Difference* |
|---|---|---|---|---|
| 1 | -1.694 | -1.696 | -0.003 | **-30.171** |
| 2 | -1.694 | -1.697 | -0.002 | **-30.165** |
| 3 | -1.695 | -1.696 | -0.001 | **-30.174** |
| 4 | -1.696 | -1.695 | +0.001 | **-30.169** |
| 5 | -1.695 | -1.696 | -0.001 | **-30.141** |
| 6 | -1.696 | -1.696 | +0.000 | **-30.174** |

| what | spread |
|---|---|
| distance to the centre | 600.1 km |
| float step there | 62.5 mm |
| *On rails*, every line read | 0.002 mm |
| *Settled*, after the switch | 0.034 mm |
| *Difference*, the save opened | 0.003 mm |
| *Difference*, after the switch | 0.002 mm |
| *Difference*, across the switch, at most | 0.003 mm |
| *Moved* minus *Difference*, after the switch | 0.033 mm |
| the height KSP computes, every line read | 0.000 mm |

The ground is at the same place at every loading, within 0.002 mm, and the capsule comes to rest at the same place,
within 0.034 mm. Its `KSP.log` has `[NMW/Terrain] Terrain fix installed`.

The −31.9 mm *Moved* left is the same on every round, so it is not the defect. The save was made without this mod: the
height it holds the capsule at was taken on one of the grounds stock builds, and this mod builds the ground in one
place every time — not that one. As the save is loaded again at every round, and never saved, the capsule settles
by that much every time ([existing saves](../../../common/existing-saves.md)).

## What the measurements say

- **The ground is built when the save is loaded, and the switch does not move it.** The capsule is two kilometres
  from the craft being flown and not flown itself, yet its ground is already there, and switching to it moves that
  ground by a few thousandths of a millimetre at most.
- **The capsule comes to rest by as much as the ground moved.** Until the switch, the game holds it at the height the
  save recorded, inside that ground or above it; once physics takes it over, it comes to rest on it. On stock, the
  ground is somewhere else at every loading, over 122.1 mm, less than two float steps at that distance from the centre
  of Kerbin, and the capsule follows it.
- **With this mod, the ground is built at the same place at every loading**, within 0.002 mm, and the capsule comes to
  rest at the same place, within 0.034 mm.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/terrain/automation/`](../../../../ksp-auto-tests/ground/terrain/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `terrain`, and the saves put into it | `_setup` | `python setup.py` |
| The install, on stock or with this mod | `switching` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `switching` | `python run.py --install stock --log switches-stock.log.gz > switches-stock.txt` |

`run.py` switches to the capsule as the `]` key does, and waits for the digits as a player would: until they move by
less than half a thousandth of a millimetre over two seconds. It prints a raw log: one section per line of the
protocol, one line per reading of the game. From it and the `KSP.log` of the session, `extract.py` writes the tables
of this page, and `validate.py --install stock` (or `fix`) checks what this page says of them, one PASS or FAIL per
claim. Each script tells how to run it. A run takes about three minutes.

The save, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/terrain/checking/switching/`](../../../../ksp-auto-tests/ground/terrain/checking/switching/):

- the save: [`terrain-switching.sfs.zip`](../../../../ksp-auto-tests/ground/terrain/checking/switching/terrain-switching.sfs.zip);
- on stock: [`switches-stock.txt`](../../../../ksp-auto-tests/ground/terrain/checking/switching/switches-stock.txt),
  [`switches-stock.log.gz`](../../../../ksp-auto-tests/ground/terrain/checking/switching/switches-stock.log.gz);
- this mod as installed: [`switches-fix.txt`](../../../../ksp-auto-tests/ground/terrain/checking/switching/switches-fix.txt),
  [`switches-fix.log.gz`](../../../../ksp-auto-tests/ground/terrain/checking/switching/switches-fix.log.gz).
