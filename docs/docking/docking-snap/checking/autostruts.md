# Checking Docking Snap: autostruts across the ports

Part of [No More Workarounds](../../../../README.md#docking), [Docking Snap](../README.md#checked): a lander docking to
a station around the Mun, its autostruts set to the heaviest part, to the root, then to the grandparent, on stock and
with this mod.

Once two vessels dock, they are one, and the game builds the autostruts of every part again over the whole of it: a
part of the lander set to the heaviest part, or to the root, now holds on to a part of the station, across the ports.
With this mod, the ports dock where they stand, a few centimetres apart, and close the gap afterwards, here when the player turns
*Align ports* on. Autostruts built across that gap would hold the two vessels where they stand: this page checks that
they are not, and that they are once the ports are aligned.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so every run on this page is played in an install that has it: KSP 1.12.5 with Harmony, ModuleManager,
KSP Community Fixes 1.41.1, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the
protocol — and this mod as installed, or not. The game ran in French: the parts bear their French names.

## The protocol

Four saves of the same station in orbit around the Mun, 359 parts, and of a lander of 54 parts. In the first three,
`docking-snap-heaviest-mun`, `docking-snap-root-mun` and `docking-snap-grandparent-mun`, the lander is about 70 cm from
a port of the station and comes at 5 cm/s: it docks a few seconds after the load. The ten parts of the lander that have
an autostrut have it set to *Heaviest Part*, to *Root*, then to *Grandparent*. The fourth, `docking-snap-aligning-mun`,
holds the two docked in place by this mod, the alignment stopped 30 % through its course, the lander's parts on
*Heaviest Part*. In a sandbox game, autostruts shown (*Show Autostruts*, page *Physics* of the debug menu, `Alt+F12`):

1. **Load the save**. With this mod, set the **Alignment** of the lander's port to *Manual* at once, in its window (right
   click on it), so that the ports do not align before they are read: the lander docks about 3 seconds after the load, and the ports
   wait up to 3 seconds more before they align. Watch the lander dock. Note the parts whose autostrut goes from the lander to the station.
2. **With this mod, open the window of the lander's port**: its **Ports aligned** tells how well the
   ports stand in line once captured. Turn **Align ports** on, at its default speed of 10 % per second. Watch the
   alignment rise, and the autostruts, until the switch goes away: the ports are aligned. Note the autostruts again.

## On stock

| save | lander's port | docked in place (KSP.log) | parts strutted across the ports | lander's parts with an autostrut |
|---|---|---|---|---|
| heaviest | Docked (docker) | none | 10 | 10 |
| root | Docked (docker) | none | 10 | 10 |
| grandparent | Docked (docker) | none | 2 | 10 |

| save | part | mode | goes to |
|---|---|---|---|
| heaviest | Port d'amarrage Chop-O-Tron | Heaviest | Réservoir Rockomax Jumbo-64 |
| heaviest | Réservoir FL-TX440 | Heaviest | Réservoir Rockomax Jumbo-64 |
| heaviest | Conserve d'atterrissage Mk2 | Heaviest | Réservoir Rockomax Jumbo-64 |
| heaviest | Jambe d'atterrissage LT-2 | Heaviest | Réservoir Rockomax Jumbo-64 |
| heaviest | Jambe d'atterrissage LT-2 | Heaviest | Réservoir Rockomax Jumbo-64 |
| heaviest | Jambe d'atterrissage LT-2 | Heaviest | Réservoir Rockomax Jumbo-64 |
| heaviest | Jambe d'atterrissage LT-2 | Heaviest | Réservoir Rockomax Jumbo-64 |
| heaviest | Réservoir FL-TX440 | Heaviest | Réservoir Rockomax Jumbo-64 |
| heaviest | Module de guidage à distance RC-001S | Heaviest | Réservoir Rockomax Jumbo-64 |
| heaviest | Port d'amarrage Chop-O-Tron | Heaviest | Réservoir Rockomax Jumbo-64 |
| root | Port d'amarrage Chop-O-Tron | Root | Habitacle à autostoppeur PPD-10 |
| root | Réservoir FL-TX440 | Root | Habitacle à autostoppeur PPD-10 |
| root | Conserve d'atterrissage Mk2 | Root | Habitacle à autostoppeur PPD-10 |
| root | Jambe d'atterrissage LT-2 | Root | Habitacle à autostoppeur PPD-10 |
| root | Jambe d'atterrissage LT-2 | Root | Habitacle à autostoppeur PPD-10 |
| root | Jambe d'atterrissage LT-2 | Root | Habitacle à autostoppeur PPD-10 |
| root | Jambe d'atterrissage LT-2 | Root | Habitacle à autostoppeur PPD-10 |
| root | Réservoir FL-TX440 | Root | Habitacle à autostoppeur PPD-10 |
| root | Module de guidage à distance RC-001S | Root | Habitacle à autostoppeur PPD-10 |
| root | Port d'amarrage Chop-O-Tron | Root | Habitacle à autostoppeur PPD-10 |
| grandparent | Port d'amarrage Chop-O-Tron | Grandparent | Réservoir Rockomax X200-32 |
| grandparent | Réservoir FL-TX440 | Grandparent | Port d'amarrage Chop-O-Tron |

**Every autostrut of the lander set to the heaviest part or to the root goes to the station once docked**: the
Rockomax Jumbo-64 tank, its heaviest part, or its root, the PPD-10 hitchhiker can. Set to the grandparent, the port of
the lander and the tank under it reach across the ports too. On stock this does no harm: the game has snapped the
lander against the port first, and the autostruts are built on ports already together.

## This mod as installed

| save | lander's port | docked in place (KSP.log) | parts strutted across the ports | lander's parts with an autostrut |
|---|---|---|---|---|
| heaviest | Docked (docker) | 28.9 mm, 0.20°, 52 % aligned | 0 | 10 |
| root | Docked (docker) | 40.9 mm, 2.92°, 19 % aligned | 0 | 4 |
| grandparent | Docked (docker) | 41.2 mm, 2.91°, 20 % aligned | 0 | 9 |
| aligning | Docked (docker) | saved, its course 30 % done | 0 | 10 |

| save | first shown | last shown | end | parts strutted across, halfway | parts strutted across, at the end | ports aligned (KSP.log) |
|---|---|---|---|---|---|---|
| heaviest | Ports aligned: 51 % | Ports aligned: 99 % | switch gone: aligned | 0 | 10 | 0.0 mm, 0.01°, 10 cycled |
| root | Ports aligned: 19 % | Ports aligned: 99 % | switch gone: aligned | 0 | 10 | 0.0 mm, 0.01°, 10 cycled |
| grandparent | Ports aligned: 19 % | Ports aligned: 99 % | switch gone: aligned | 0 | 2 | 0.0 mm, 0.01°, 2 cycled |
| aligning | Ports aligned: 59 % | Ports aligned: 99 % | switch gone: aligned | 0 | 10 | 0.0 mm, 0.00°, 10 cycled |

**No autostrut goes across the ports until they are aligned.** The lander's parts keep the autostruts they had before
the docking: to its own heaviest part, to its own root, the Mk2 lander can (the legs on it, set to leave out their
parent, and the can itself have none, as before the docking), or for the grandparent, to the lander's port. The ports
close at the pace of the window's share, and once the switch is gone, the autostruts go across the ports as on stock,
built on aligned ports. Each alignment starts where the capture left the ports: 52 % for the lander captured
29 mm off, 19 or 20 % for those captured with their axes 2.9° apart. The fourth save goes on from where it was saved the
same way.

## What the measurements say

**On stock, the autostruts of a docked vessel go across its ports at once; with this mod, they wait for the ports to be
aligned.** Built across ports still apart, they would hold the two vessels at the gap of the capture: the alignment
would stall, then the vessel jump when the game builds them again at the end. With this mod each vessel stays as stiff
as it was before the docking, and only the joint between the ports brings them together.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/docking/docking-snap/automation/`](../../../../ksp-auto-tests/docking/docking-snap/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `docking-snap`, and the saves made by hand put into it | `_setup` | `python setup.py` |
| The install: on stock, or with this mod | `autostruts` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `autostruts` | `python run.py --install stock --log autostruts-stock.log.gz > autostruts-stock.txt` |

`run.py` loads each save in turn, waits for the lander to dock, and reads the ports and the autostruts; with this mod it
sets the lander's port to *Manual* before it docks, then turns *Align ports* on and reads the window of the lander's port every half second until the switch is gone, the
autostruts halfway through, then the ports and the autostruts again. It prints a raw log, one section per save and step.
From it and the `KSP.log` of the session, `extract.py` writes the tables of this page, and `validate.py --install stock`
(or `fix`) checks what this page says of them, one PASS or FAIL per claim: the lander docked in every save; on stock,
the ports snapped together and autostruts across them; with this mod, docked in place, the window starting at the
alignment of the capture, no autostrut across the ports once docked nor halfway through, the lander's parts keeping
theirs, every alignment going to its end without stopping, the ports closing step by step with no jump and within 2 mm
at the end, and the autostruts across the ports back once aligned. Each script tells how to run it. A run takes about
two minutes.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/docking/docking-snap/checking/autostruts/`](../../../../ksp-auto-tests/docking/docking-snap/checking/autostruts/):

- the saves: [`docking-snap-heaviest-mun.sfs.zip`](../../../../ksp-auto-tests/docking/docking-snap/checking/autostruts/docking-snap-heaviest-mun.sfs.zip),
  [`docking-snap-root-mun.sfs.zip`](../../../../ksp-auto-tests/docking/docking-snap/checking/autostruts/docking-snap-root-mun.sfs.zip),
  [`docking-snap-grandparent-mun.sfs.zip`](../../../../ksp-auto-tests/docking/docking-snap/checking/autostruts/docking-snap-grandparent-mun.sfs.zip),
  [`docking-snap-aligning-mun.sfs.zip`](../../../../ksp-auto-tests/docking/docking-snap/checking/autostruts/docking-snap-aligning-mun.sfs.zip);
- on stock: [`autostruts-stock.txt`](../../../../ksp-auto-tests/docking/docking-snap/checking/autostruts/autostruts-stock.txt), [`autostruts-stock.log.gz`](../../../../ksp-auto-tests/docking/docking-snap/checking/autostruts/autostruts-stock.log.gz);
- this mod as installed: [`autostruts-fix.txt`](../../../../ksp-auto-tests/docking/docking-snap/checking/autostruts/autostruts-fix.txt), [`autostruts-fix.log.gz`](../../../../ksp-auto-tests/docking/docking-snap/checking/autostruts/autostruts-fix.log.gz).
