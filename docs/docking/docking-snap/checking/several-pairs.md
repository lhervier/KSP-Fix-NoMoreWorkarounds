# Checking Docking Snap: several pairs of ports at once

Part of [No More Workarounds](../../../../README.md#docking), [Docking Snap](../README.md#checked): two heavy modules of a base
that face each other with two or three docking ports, docked on the runway, then in orbit, on stock and with this mod.

The game joins two vessels by one pair of ports only. Each other pair gets a joint of its own, which holds the two ports
where they stood: on stock, it stays open if the vessels were slightly rolled from each other; and when two vessels docked
in place align, it could hold them apart. This page checks that every pair closes, and what becomes of ports that were not
built to face each other.

Every run on this page is played in an install that has
[KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes): KSP 1.12.5 with Harmony, ModuleManager, KSP
Community Fixes 1.41.1, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the
protocol, and this mod as installed, or not.

## The protocol

Two modules of 19 t each, a full fuel tank on four wheels, the autostruts of their wheels and legs set to the heaviest
part: once docked, they go across the ports. In a sandbox game:

1. **Load `docking-snap-two-pairs-runway`**: the modules 2 m apart, two ports 1.4 m from each other on each. Drive the
   active one straight ahead at 0.5 m/s until it docks, and watch.
2. **Load `docking-snap-three-pairs-runway`**: the same with three ports.
3. **Load `docking-snap-two-pairs-orbit`**: one module comes at 15 cm/s, slightly tilted, and rolled by 1.2°. Watch.
4. **Load `docking-snap-unmatched-orbit`**: the same with no roll, but one port was built 30 mm off the one it faces. Once
   everything is still, undock the first pair (**Undock**, in the window of its port), and watch the other one.

## On stock

| scene | first pair, once docked (mm) | the others, once docked (mm) | first pair, at the end (mm) | the others, at the end (mm) |
|---|---|---|---|---|
| two pairs, on the runway | 0.0 | 4.4 | 0.0 | 4.3 |
| three pairs, on the runway | 0.0 | 0.3, 0.8 | 0.0 | 0.3, 0.8 |
| two pairs, in orbit | 0.0 | 29.4 | 0.0 | 29.4 |
| two pairs, one 30 mm off, in orbit | 0.1 | 30.0 | 0.1 | 30.0 |

**The first pair is snapped together at once, the others stay as they are.** The game lines up the axes of the first pair,
and keeps the roll of the capture: in orbit, the second pair is left 29 mm apart, though it was built to meet.

## This mod as installed

| scene | first pair, once docked (mm) | the others, once docked (mm) | first pair, at the end (mm) | the others, at the end (mm) |
|---|---|---|---|---|
| two pairs, on the runway | 8.9 | 28.0 | 0.0 | 0.1 |
| three pairs, on the runway | 25.4 | 26.1, 36.0 | 0.1 | 0.1, 0.1 |
| two pairs, in orbit | 12.5 | 58.8 | 0.0 | 0.0 |
| two pairs, one 30 mm off, in orbit | 13.7 | 59.0 | 0.0 | 30.0 |

**Every pair built to meet closes.** In orbit, the first pair docks alone and starts to align; the second one is captured
on the way, and the module turns by 1.9° for it to close too. Autostruts do not hold the modules apart, nor does
their weight on the runway.

**Ports built 30 mm off stay 30 mm apart**, as on stock: nothing is bent, and the screen tells that not all ports meet,
and by how much.

## The first pair undocked

| install | gap of the pair left, once the first is undocked (mm) | at the end (mm) |
|---|---|---|
| stock | 0.0 | 0.0 |
| this mod | 30.0 | 0.0 |

The game hands the modules over to the other pair: on stock, it is snapped together at once; with this mod, it docks in
place, then aligns by itself.

## Played by a script

The protocol is played by scripts, as told in [the page on autostruts](autostruts.md#played-by-a-script), from
[`ksp-auto-tests/docking/docking-snap/automation/`](../../../../ksp-auto-tests/docking/docking-snap/automation/), folder
`several-pairs`: `setup.py`, `run.py`, `extract.py`, `validate.py`. A run takes about two minutes.

The saves, the raw logs and the `KSP.log` of the runs on this page:

- the saves: [`docking-snap-two-pairs-runway.sfs.zip`](../../../../ksp-auto-tests/docking/docking-snap/checking/several-pairs/docking-snap-two-pairs-runway.sfs.zip),
  [`docking-snap-three-pairs-runway.sfs.zip`](../../../../ksp-auto-tests/docking/docking-snap/checking/several-pairs/docking-snap-three-pairs-runway.sfs.zip),
  [`docking-snap-two-pairs-orbit.sfs.zip`](../../../../ksp-auto-tests/docking/docking-snap/checking/several-pairs/docking-snap-two-pairs-orbit.sfs.zip),
  [`docking-snap-unmatched-orbit.sfs.zip`](../../../../ksp-auto-tests/docking/docking-snap/checking/several-pairs/docking-snap-unmatched-orbit.sfs.zip);
- on stock: [`several-pairs-stock.txt`](../../../../ksp-auto-tests/docking/docking-snap/checking/several-pairs/several-pairs-stock.txt), [`several-pairs-stock.log.gz`](../../../../ksp-auto-tests/docking/docking-snap/checking/several-pairs/several-pairs-stock.log.gz);
- this mod as installed: [`several-pairs-fix.txt`](../../../../ksp-auto-tests/docking/docking-snap/checking/several-pairs/several-pairs-fix.txt), [`several-pairs-fix.log.gz`](../../../../ksp-auto-tests/docking/docking-snap/checking/several-pairs/several-pairs-fix.log.gz).
