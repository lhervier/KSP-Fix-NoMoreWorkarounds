# Checking the scatter: in flight

Part of [No More Workarounds](../../../../README.md#ground), [Scatter](../README.md#checked): the measurements that
check [its culprit](../the-culprit.md), along a flight over the Mun, on stock and with this mod.

[KSP Diag - Scatter](https://github.com/lhervier/KSP-Diag-Scatter) lists the objects of scatter nearest to a craft,
and reads each at its *root point*, where the origin of its model is drawn: how far it stands above the ground right
under it ([its page](https://github.com/lhervier/KSP-Diag-Scatter/blob/main/docs/what-it-measures.md#the-root-point-of-an-object)).
After a load, it is read in [Checking the scatter: loading the same save](loading.md). In flight, the world origin
follows the craft, moving the whole world back under it every few hundred metres: [the scatter fix](../the-fix.md)
leaves each holder of scatter to follow its quad through all of that. The protocol, step by step:
[The protocol: the scatter, along a flight](flight-protocol.md).

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so every run on this page is played in an install that has it: KSP 1.12.5 with Harmony, ModuleManager,
KSP Community Fixes 1.41.1, the instrument, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer),
which plays the protocol — and this mod as installed, or not.

The save `scatter-flight`, a Mk1 command pod in a circular equatorial orbit 5 km over the Mun, is loaded once; 30 s
into the flight, then every two minutes, five times, the rock nearest to the pod is pinned, and its root point read
above the ground as it is pinned, 1 s later and 4 s later, while the pod flies on by some 2 km. Flown the same way,
both flights pass over the same ground, and most records pin the same rock in both. The rock is kilometres from the
pod, where single precision steps by about a quarter of a millimetre.

## On stock

| record | seconds into the flight | the nearest object, pinned | from the pod (m) | above the ground (mm) | above the ground, 1 s later (mm) | above the ground, 4 s later (mm) | range (mm) |
|---|---|---|---|---|---|---|---|
| 1 | 30 | `Mun Zp200000000 / Rock00 #12` | 2609 to 3571 | +6.104 | -3.661 | -1.706 | **9.766** |
| 2 | 150 | `Mun Xn213333331 / Rock00 #8` | 1974 to 2900 | +1.679 | -5.945 | -0.311 | **7.624** |
| 3 | 270 | `Mun Xn211311131 / Rock00 #12` | 1257 to 2388 | +53.002 | +51.524 | +47.225 | **5.776** |
| 4 | 390 | `Mun Xn122002220 / Rock00 #17` | 989 to 2322 | -270.835 | -279.663 | -271.868 | **8.828** |
| 5 | 510 | `Mun Xn013313333 / Rock00 #5` | 3150 to 3933 | +3.271 | -8.321 | -5.064 | **11.592** |

**The rock moves against its ground as the pod flies on**: by 5.776 to 11.592 mm in 4 s, at every record. Every
move of the world places the quads of the ground again, and stock leaves the holders of their scatter where it first
placed them.

## This mod as installed

| record | seconds into the flight | the nearest object, pinned | from the pod (m) | above the ground (mm) | above the ground, 1 s later (mm) | above the ground, 4 s later (mm) | range (mm) |
|---|---|---|---|---|---|---|---|
| 1 | 30 | `Mun Zp200000000 / Rock00 #12` | 2607 to 3555 | +0.001 | -0.001 | +0.003 | **0.003** |
| 2 | 150 | `Mun Xn213333331 / Rock00 #8` | 1975 to 2900 | 0.000 | 0.000 | -0.081 | **0.081** |
| 3 | 270 | `Mun Xn211311131 / Rock00 #12` | 1255 to 2388 | +63.317 | +63.440 | +63.416 | **0.123** |
| 4 | 390 | `Mun Xn122002220 / Rock00 #17` | 988 to 2332 | -269.819 | -269.887 | -269.904 | **0.085** |
| 5 | 510 | `Mun Xn013331111 / Rock00 #14` | 3166 to 4100 | -0.024 | -0.020 | +0.032 | **0.055** |

**The rock stays on its ground**: within 0.123 mm in 4 s, at every record — the step of single precision there, and
nothing more.

## What the measurements say

**Along a flight, stock lets the scatter drift against its ground, and this mod holds it there.** On stock, the rock
followed moves by up to 11.6 mm against the ground under it within a few seconds of flight; with this mod, every rock
followed stays where it was, as after a load.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/scatter/automation/`](../../../../ksp-auto-tests/ground/scatter/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `scatter`, and the saves made by hand put into it | `_setup` | `python setup.py` |
| The install: on stock, or with this mod | `flight` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `flight` | `python run.py --install stock --log flight-stock.log.gz > flight-stock.txt` |

`run.py` pins the nearest rock at 30 s and every two minutes after it, counted from the end of the load, five times,
and records it as it is pinned, 1 s and 4 s later; it prints a raw log, one section per record. From it and the
`KSP.log` of the session, `extract.py` writes the table of this page, and `validate.py --install stock` (or `fix`)
checks what this page says of it, one PASS or FAIL per claim: five records of three lines, the same rock in the three;
on stock, that the rock moves against its ground by more than 1 mm at one record at least; with this mod, that it
stays within 0.5 mm at every record. Each script tells how to run it. A run takes about nine minutes.

The save, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/scatter/checking/flight/`](../../../../ksp-auto-tests/ground/scatter/checking/flight/):

- the save: [`scatter-flight.sfs.zip`](../../../../ksp-auto-tests/ground/scatter/checking/flight/scatter-flight.sfs.zip), the same as
  [PQSBench's](https://github.com/lhervier/KSP-Util-PQSBench/blob/main/perfs/README.md);
- on stock: [`flight-stock.txt`](../../../../ksp-auto-tests/ground/scatter/checking/flight/flight-stock.txt), [`flight-stock.log.gz`](../../../../ksp-auto-tests/ground/scatter/checking/flight/flight-stock.log.gz);
- this mod as installed: [`flight-fix.txt`](../../../../ksp-auto-tests/ground/scatter/checking/flight/flight-fix.txt), [`flight-fix.log.gz`](../../../../ksp-auto-tests/ground/scatter/checking/flight/flight-fix.log.gz).
