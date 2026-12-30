# Integration: a crane on the Mun

Part of [No More Workarounds](../../../README.md#integration-tests): a crane on wheels holding a tanker, loaded, warped
and loaded again, every fix of this mod at work at once.

<img src="imgs/mun-crane.jpg" width="640" alt="A crane on six wheels on the grey ground of the Mun, its mast holding an orange tanker on four landing legs above the ground beside it">

*With this mod: the crane, loaded from its save made with this mod, then time warped seven hours, for the light.*

Each fix has its own pages, played on a vessel built to show its bug. This page shows the fixes holding together on a
crane like the ones players build to move tanks around a base: a heavy vessel on wheels, robotic parts and docking
ports, a load heavier than itself hanging from a piston. In stock KSP, it could not do its job for long:

- **It would not stay where it was parked.** On the Mun, its wheels slide on the regolith as on ice
  ([Terrain Grip](../../wheels/terrain-grip/README.md)), and a crane parked brakes on creeps away all the same
  ([Phantom Slide](../../wheels/phantom-slide/README.md)); under its load, resting on its end-stops, it slides
  ([End-Stop Slide](../../wheels/end-stop-slide/README.md)).
- **Its mast would not stay up.** Its two hinges and its two 3PT pistons are locked. When the crane loads during a
  time warp, as a vessel warping towards it comes within range, a locked robotic part can stop holding, and nothing
  tells the player ([Robotics Loose Lock](../../robotics/robotics-loose-lock/README.md)).
- **It would be thrown about at every load.** The piston closes its gap while the vessel is still on rails, and the
  crane comes back with its wheels 12 cm in the ground ([Robotics Load Shift](../../robotics/robotics-load-shift/README.md));
  and the game puts it back straight, as it was built, not as the tanker's weight bent it
  ([Landed Shape](../../off-rails/landed-shape/README.md)): its wheels hit their stops.
- **Its suspensions would fight the load.** Set for the weight of the whole vessel, they stiffen for a tanker the
  ground may still carry and push the crane up; [Fixed Tuning](../../wheels/fixed-tuning/README.md) sets the crane's
  wheels and the tanker's legs each for its own piece.

There is nothing to compare with in stock KSP, so it is played with this mod only, as installed, in KSP 1.12.5 with
Harmony, ModuleManager, KSP Community Fixes 1.41.1 and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer),
which plays the protocol. Its scripts guard the whole mod against a regression, a new version of KSP or of this mod.

## The crane

[`integration-mun-crane.sfs.zip`](../../../ksp-auto-tests/common/integration/mun-crane/integration-mun-crane.sfs.zip):
unzip it into the folder of a sandbox game and load it from that game.

`SuspensionBounce Crane`, the crane of [Vessel Bodies](../vessel-bodies/README.md), on the Mun: 112 parts on six
TR-2L wheels, three pistons and two hinges, and a tanker of 19.5 t on four LT-2 landing legs, hanging from its 1P4
piston through two Clamp-O-Tron Jr. docking ports. Its root part is on the tanker. It was saved without this mod: its
suspensions are on the default setting.

## The protocol

1. Load the save, wait a minute, and save the game with this mod: a game as a player saves it. Loaded as it was given,
   from a game without this mod, the crane settles onto suspensions set at once.
2. **Loaded**: load that save.
3. **After time warp**: warp an hour on rails, until physics starts again.
4. **Loaded again**: save the game, and load that save.

At each of the three, from the moment physics starts: the crane sampled for a minute (speed over the ground, vertical
speed, parts), then read once more a minute later: its shape (where each part stands against the root part), where
its root part stands on the Mun (latitude, longitude, altitude), its robotic parts, and its Suspensions window.

## What it shows

| | loaded | after time warp | loaded again |
|---|---|---|---|
| parts, parts exploded | 112, 0 | 112, 0 | 112, 0 |
| top speed from 5 s on | 3.9 mm/s | 4.2 mm/s | 4.6 mm/s |
| farthest part against the root, the minute after (but the 1P4 and beyond) | 0.1 mm | 0.1 mm | 0.0 mm |
| farthest part against the root, since the first load (but the 1P4 and beyond) | 0.0 mm | 0.1 mm | 12.4 mm |
| the 1P4 piston: its extension | 0.118 m | 0.119 m | 0.120 m |
| the other robotic parts, since the first load | 0.00°, 0.000 m | 0.00°, 0.001 m | 0.00°, 0.001 m |
| root part, since the first load | 54.7 mm | 55.0 mm | 54.5 mm |
| the crane's wheels: compression | 56.1 to 82.2 % | 55.9 to 82.2 % | 55.8 to 82.4 % |
| on their end-stops, warnings | none | none | none |

**Nothing breaks, nothing jumps.** The crane comes to rest within seconds at each stage, its wheels and legs where
they stood, its hinges and its 3PT pistons where they were, and no warning comes up. Its Suspensions window lists its
two pieces, the crane and the tanker, each with its own legs or wheels.

**The crane sits low on its wheels**, up to 82 % of their travel: across a docking port, nothing tells the mod which
vessel carries the other, and the default setting sets the crane for its own mass, not for the tanker it holds. Said to carry it,
in the Suspensions window, the crane stands higher: [who carries whom](../../wheels/fixed-tuning/features/links.md).

**What this page leaves alone.** The 1P4 piston is unlocked, its target at 0, and the tanker of 19.5 t hangs from it
through two Clamp-O-Tron Jr. docking ports of 20 kg each, which the physics holds badly between pieces of tonnes. The
piston stands at 12 cm or at 3 mm from one load to another, over several runs, and the crane beyond it, 47 parts, moves
with it against the tanker, which holds the root part: the root part moves 5 to 10 cm with the tanker in the first
minute after a load. The shape of the piston and of the crane beyond it is left out of the figures above. This is not
what [Robotics Load Shift](../../robotics/robotics-load-shift/README.md) fixes: that fix keeps the piston at its saved
extension while the crane is on rails; the piston moves afterwards, at the first steps of physics, where the solver
settles the light ports between heavy pieces each time a little differently.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/common/integration/automation/`](../../../ksp-auto-tests/common/integration/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `integration`, and the saves put into it | `_setup` | `python setup.py` |
| The install, with this mod | `mun-crane` | `python setup.py --install fix` |
| The protocol | `mun-crane` | `python run.py --install fix --log mun-crane-fix.log.gz > mun-crane-fix.txt` |

`run.py` prints a raw log: a section per stage, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables the figures above come from, and `validate.py --install fix` checks what this
page says of them, one PASS or FAIL per claim: this mod running, three flights started, no part exploded, no exception
before KSP is asked to quit; all 112 parts kept; below 20 mm/s from 5 s on; no part farther than 30 mm from where it
stood against the root, a minute on or since the first load (but the 1P4 piston and the crane beyond it); the root part
within 80 mm of where it stood at the first load; the robotic parts within 0.01 m and 0.5° of the first load (but the
1P4 piston); every leg and wheel between 15 and 90 %, the bounds of the warnings, none on its end-stops; no warning; 2
pieces, 2 listed. Each script tells how to run it.

The raw log and the `KSP.log` of the run on this page, in
[`ksp-auto-tests/common/integration/mun-crane/`](../../../ksp-auto-tests/common/integration/mun-crane/):
[`mun-crane-fix.txt`](../../../ksp-auto-tests/common/integration/mun-crane/mun-crane-fix.txt),
[`mun-crane-fix.log.gz`](../../../ksp-auto-tests/common/integration/mun-crane/mun-crane-fix.log.gz).
