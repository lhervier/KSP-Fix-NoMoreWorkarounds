# Checking Docking Snap: ports that align by themselves

Part of [No More Workarounds](../../../../README.md#docking), [Docking Snap](../README.md#checked): a lander docking to
a station around the Mun, then a rover docking to a base on the runway, and nothing touched afterwards, on stock and
with this mod.

With this mod, two ports dock where they stand, then align by themselves, unless one of them is set to *Manual*. This
page checks that they do, to the end, without throwing a vessel on wheels, and that the camera shows it, then goes back.

Every run on this page is played in an install that has
[KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes): KSP 1.12.5 with Harmony, ModuleManager, KSP
Community Fixes 1.41.1, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the
protocol, and this mod as installed, or not.

## The protocol

In a sandbox game, the camera 25 m away:

1. **Load `docking-snap-heaviest-mun`**: a lander of 54 parts, 70 cm from a port of a station of 359 parts around the Mun,
   comes at 5 cm/s. Let it dock, and watch.
2. **Load `docking-snap-rover-runway`**: a rover of 1.17 t on four wheels, on the runway, 11 m from the port of a base
   standing on girders. Drive it straight ahead at 0.8 m/s until it docks, and leave its brakes off.

## On stock

| scene | gap once docked (mm) | aligned at the capture (KSP.log) | started after (KSP.log) | end | aligned after | gap at the end (mm) | top vertical speed |
|---|---|---|---|---|---|---|---|
| lander in orbit | 0.1 | none | none | no switch | none | 0.1 | 1.221 m/s |
| rover on the runway | 3.7 | none | none | no switch | none | 28.8 | 0.142 m/s |

| scene | nearest | aimed at, then | at the end | aimed at, at the end |
|---|---|---|---|---|
| lander in orbit | 25.0 m | Vessel | 25.0 m | Vessel |
| rover on the runway | 25.0 m | Vessel | 75.0 m | Vessel |

**The ports are together at once.** The lander is snapped against its port. The rover's ports are too, then come apart
again; the speeds of the lander up or down are those of its orbit.

## This mod as installed

| scene | gap once docked (mm) | aligned at the capture (KSP.log) | started after (KSP.log) | end | aligned after | gap at the end (mm) | top vertical speed |
|---|---|---|---|---|---|---|---|
| lander in orbit | 29.2 | 52 % | 3.02 s | aligned | 9 s | 0.0 | 1.451 m/s |
| rover on the runway | 59.6 | 0 % | 2.12 s | aligned | 13 s | 4.2 | 0.002 m/s |

| scene | nearest | aimed at, then | at the end | aimed at, at the end |
|---|---|---|---|---|
| lander in orbit | 5.2 m | Part | 25.0 m | Vessel |
| rover on the runway | 3.0 m | Part | 25.0 m | Vessel |

**The ports align by themselves, to the end, and the rover is not thrown.** They start as soon as they are still, or
after 3 seconds: the lander's never are before. The rover's weight on the joint between its ports holds them 4.2 mm apart
for good. The camera comes to 5.2 m from the lander's ports and 3 m, the nearest the game allows, from the rover's
smaller ones; once they are aligned, it is back on the vessel, 25 m away.

## With the brakes on

Tried by hand, not by the scripts: the same rover, its brakes put on once docked. In five tries out of six,
the tyres hold it, the ports stop 17 to 40 mm apart, and the screen says why. In the last of them, **Align ports** clicked
again brought them from 34.5 to 30 mm in three clicks, then no nearer: nothing breaks, and the ports stay docked as they are.

## A base on landing legs, on the Mun

Played by hand, not by the scripts: a base standing on its landing legs on the Mun, five modules of about 20 parts docked
to it one after the other, some of them standing on their wheels, up to 128 parts and 24 legs. On stock, this is where a base jumps.

| docking | gap once docked (mm) | angle once docked | gap at the end (mm) |
|---|---|---|---|
| 1 | 42.2 | 3.57° | 1.2 |
| 2 | 41.5 | 0.70° | 0.3 |
| 3 | 30.2 | 1.83° | 1.0 |
| 4 | 40.1 | 2.43° | 1.6 |
| 5 | 25.4 | 1.05° | 0.9 |

**Nothing jumps, and every alignment goes to its end**: the new module and the base move smoothly towards each other.

## The docking ports of other mods

Played by hand, not by the scripts: the first scene, with other ports on the lander and on the station.

| lander's port | station's port | gap once docked (mm) | gap at the end (mm) | the camera, nearest |
|---|---|---|---|---|
| [Kerbal Planetary Base Systems](https://github.com/Nils277/KerbalPlanetaryBaseSystems), habitat | the same | 33.9 | 0.05 | 10.8 m |
| Kerbal Planetary Base Systems, gangway | stock, Clamp-O-Tron | 59.8 | 0.05 | 5.2 m |
| Infernal Robotics, Utilitron | the same | 30.1 | 0.02 | 4.0 m |
| htRobotics, end effector | htRobotics, grapple fixture | 58.7 | 0.05 | 2.1 m |
| a fuel tank with a port built in | the same | 47.4 | 0.03 | 10.7 m |

**They all dock in place and align by themselves**, and the camera shows them, nearer to a small one than to a large one.

## The camera, moved by the player

Played by hand, the first scene again: the camera zoomed out from 5 to 8 m while the ports align stays at 8 m on the ports
once they are aligned, and so does a camera turned. Left alone, it goes back to the vessel.

## Played by a script

The protocol is played by scripts, as told in [the page on autostruts](autostruts.md#played-by-a-script), from
[`ksp-auto-tests/docking/docking-snap/automation/`](../../../../ksp-auto-tests/docking/docking-snap/automation/), folder `auto-align`:
`setup.py`, `run.py`, `extract.py`, `validate.py`. A run takes about two minutes.

The save, the raw logs and the `KSP.log` of the runs on this page:

- the saves: [`docking-snap-heaviest-mun.sfs.zip`](../../../../ksp-auto-tests/docking/docking-snap/checking/autostruts/docking-snap-heaviest-mun.sfs.zip),
  [`docking-snap-rover-runway.sfs.zip`](../../../../ksp-auto-tests/docking/docking-snap/checking/auto-align/docking-snap-rover-runway.sfs.zip);
- on stock: [`auto-align-stock.txt`](../../../../ksp-auto-tests/docking/docking-snap/checking/auto-align/auto-align-stock.txt), [`auto-align-stock.log.gz`](../../../../ksp-auto-tests/docking/docking-snap/checking/auto-align/auto-align-stock.log.gz);
- this mod as installed: [`auto-align-fix.txt`](../../../../ksp-auto-tests/docking/docking-snap/checking/auto-align/auto-align-fix.txt), [`auto-align-fix.log.gz`](../../../../ksp-auto-tests/docking/docking-snap/checking/auto-align/auto-align-fix.log.gz).
