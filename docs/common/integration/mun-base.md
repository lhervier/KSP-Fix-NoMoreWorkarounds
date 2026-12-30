# Integration: a base on the Mun

Part of [No More Workarounds](../../../README.md#integration-tests): a player's base of 750 parts, loaded, warped and
loaded again, every fix of this mod at work at once.

<img src="imgs/mun-base.jpg" width="640" alt="A large base on the grey ground of the Mun: trusses, rows of tanks and solar panels, a lab, an orange tanker at the end of a robotic arm on the left, a small lander at the end of another arm in front">

*With this mod: the base, loaded from its save made with this mod.*

Each fix has its own pages, played on a vessel built to show its bug. This page shows something none of them can: the
fixes holding together on a vessel nobody built for a test. This base is not pretty, and it does not do much: it grew
over a long game, module after module. But it could not stand in stock KSP:

- **Its frame was built on the spot.** The trusses the modules rest on were put together part by part by engineers
  on EVA, in the construction mode of Breaking Ground, around a ground anchor. Without the fixes of the construction
  mode and of the ground anchor ([Construction](../../../README.md#construction-eva-construction-and-the-ground-anchor)),
  it could not have been built.
- **It keeps its shape when it is loaded.** Under its weight, a base this size bends; the game saves it straight, and
  puts it back straight at every load, parts inside the ground, which throw it out of the ground as soon as physics
  starts. [Landed Shape](../../off-rails/landed-shape/README.md) brings it back in the shape it was saved in.
- **Its tanker and its lander are docked at the end of robotic arms.** Without the fixes of the robotic parts
  ([Robotics](../../../README.md#robotics)), parts that shift at each load, hinges that do not lock, locks that let go
  after time warp: none of it could even have been put together before the Kraken came by.
- **Its two vessels on legs do not carry the whole base.** In stock KSP, the legs of each are set for the weight of
  the whole vessel they belong to: the 750 parts of the base on the eight legs of the tanker and the lander, damped
  out of control, which rock until the base breaks. [Fixed Tuning](../../wheels/fixed-tuning/README.md) sets each for
  its own piece, and [Damper Bounce](../../wheels/damper-bounce/README.md) keeps their damping in hand.

There is nothing to compare with in stock KSP, so it is played with this mod only, as installed, in KSP 1.12.5 with
Harmony, ModuleManager, KSP Community Fixes 1.41.1 and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer),
which plays the protocol. Its scripts guard the whole mod against a regression, a new version of KSP or of this mod.

## The base

[`integration-mun-base.sfs.zip`](../../../ksp-auto-tests/common/integration/mun-base/integration-mun-base.sfs.zip):
unzip it into the folder of a sandbox game and load it from that game.

`Base Mu 01 - Harraud`, a base on the Mun played for a long time with this mod: 750 parts, held to the ground by a
ground anchor, its root part. Trusses, tanks, drills, converters, a lab, and 19 robotic parts (pistons, hinges,
rotors). 25 vessels are docked into it, among them a lander on four LT-05 micro landing struts and a tanker of 80 t on
four LT-2 landing legs, each docked at the end of a robotic arm; both rest on their legs.

## The protocol

1. Load the save, wait a minute, and save the game with this mod: a game as a player saves it. Loaded as it was given,
   from the game it was played in, the tanker rocks on its arm, as told under [What it shows](#what-it-shows).
2. **Loaded**: load that save.
3. **After time warp**: warp an hour on rails, until physics starts again.
4. **Loaded again**: save the game, and load that save.

At each of the three, from the moment physics starts: the base sampled for a minute (speed over the ground, vertical
speed, parts), then read once more a minute later: its shape (where each part stands against the root part), where
its root part stands on the Mun (latitude, longitude, altitude), its robotic parts, and its Suspensions window.

## What it shows

| | loaded | after time warp | loaded again |
|---|---|---|---|
| parts, parts exploded | 750, 0 | 750, 0 | 750, 0 |
| root part, since the first load | 0.0 mm | 0.0 mm | 0.0 mm |
| farthest part against the root, the minute after (but the tanker and its arm) | 0.1 mm | 0.1 mm | 0.1 mm |
| farthest part against the root, since the first load (but the tanker and its arm) | 0.0 mm | 15.0 mm | 14.7 mm |
| robotic parts, since the first load | 0.00°, 0.000 m | 0.00°, 0.000 m | 0.00°, 0.000 m |
| legs: compression | 29.7 to 47.0 % | 29.9 to 46.3 % | 29.8 to 46.5 % |
| on their end-stops, warnings | none | none | none |
| pieces in the Suspensions window, listed | 25, 3 | 25, 3 | 25, 3 |

**Nothing breaks, nothing slides, nothing jumps.** The root part does not move by a tenth of a millimetre, loaded,
after an hour of time warp, or loaded again; the robotic parts stay where they were, the legs where they stood, and
no warning comes up. The Suspensions window lists only the three pieces with something to set: the base itself, the
lander and the tanker, out of 25.

**What this page leaves alone.** The tanker is docked through a Clamp-O-Tron Jr. docking port: 20 kg held between pieces
of tens of tonnes, which the physics holds badly. The tanker and the robotic arm it is docked to, 74 parts, may rock on
it a few centimetres, about every 7 seconds, after a load or after time warp: at 34 mm/s in one run, not at all in the
one of this page, where nothing goes faster than 6 mm/s. Their shape is left out of the figures above; their robotic
parts are read all the same, and the two 1P4 pistons of the arm move with it, by up to 13 mm.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/common/integration/automation/`](../../../ksp-auto-tests/common/integration/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `integration`, and the saves put into it | `_setup` | `python setup.py` |
| The install, with this mod | `mun-base` | `python setup.py --install fix` |
| The protocol | `mun-base` | `python run.py --install fix --log mun-base-fix.log.gz > mun-base-fix.txt` |

`run.py` prints a raw log: a section per stage, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables the figures above come from, and `validate.py --install fix` checks what this
page says of them, one PASS or FAIL per claim: this mod running, three flights started, no part exploded, no
exception before KSP is asked to quit; all 750 parts kept; below 60 mm/s from 5 s on; no part farther than 60 mm from
where it stood against the root, a minute on or since the first load (but the tanker and its arm); the root part
within 1 mm of where it stood at the first load; the robotic parts within 0.01 m and 0.5° of the first load (0.03 m for
the two 1P4 pistons of the tanker's arm, which rock with it); every leg between 20 and 70 %, none on its end-stops; no
warning; 25 pieces, 3 listed. Each script tells how to run it.

The raw log and the `KSP.log` of the run on this page, in
[`ksp-auto-tests/common/integration/mun-base/`](../../../ksp-auto-tests/common/integration/mun-base/):
[`mun-base-fix.txt`](../../../ksp-auto-tests/common/integration/mun-base/mun-base-fix.txt),
[`mun-base-fix.log.gz`](../../../ksp-auto-tests/common/integration/mun-base/mun-base-fix.log.gz).
