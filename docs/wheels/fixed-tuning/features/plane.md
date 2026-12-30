# Features: a plane, on the runway and landed

Part of [No More Workarounds](../../../../README.md#wheels), [Fixed Tuning](../README.md#features): the
landing gears of a plane do not carry the same load, and its tanks empty as it flies. The default setting sets them once, at the
launch, and they sink alike before take-off and after landing.

A *Features* page checks what this mod adds to the game. Stock has nothing of it to compare with: it is played with
this mod only, as installed, in KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1, MechJeb 2.14.3,
which lands the plane, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the
protocol. Its scripts guard what it shows against a regression, a new version of KSP or of this mod.

## The protocol

The game's *Aeris 3A*, on three *LY-10 Small Landing Gear*: two main gears a little behind its centre of mass, a nose gear
far ahead of it.

1. Launch it onto the runway, its tanks full, and set its brakes. Once it is still, read its gears in the Suspensions
   window. Save the game.
2. Fly it until its tanks are at 15 %, and line it up with the runway, 13 km away and 850 m up.
3. In MechJeb's *Aircraft Approach & Autoland*, choose the runway 09, and press *Autoland*.
4. Once it has stopped, read its gears again.

The script skips the flight: it takes the same plane, already on its approach, from the save of
[a plane loaded in the air](../checking/loaded-in-flight.md), gives each gear the setting saved on the runway, and leaves
15 % in the tanks.

## What it shows

| | mass | nose gear | main gears |
|---|---|---|---|
| spring, set at the launch | | 333 kN/m | 708 kN/m |
| tanks full, before take-off | 5.55 t | 30 % | 38 % |
| nearly empty, landed | 4.52 t | 32 % | 32 % |

The percentages are the compression, of the travel of the gear. The target is 33 %.

**The nose gear carries half of what a main gear does, and gets half its spring.** The default setting shares the mass by the
centre of mass, and the three gears sink nearly alike.

**One setting serves the whole flight.** It is made for the plane halfway between empty and full: the main gears sink a
little past the target at take-off, a little short of it after landing. No spring changes in between.

**The landing.** The plane touches at 60 m/s, sinking at 1.5 m/s. It does not bounce, and keeps its 18 parts.

| pushed in, at most | nose gear | main gears |
|---|---|---|
| at the touch | 39 % | 60 % |
| after it, braking to a stop | 101 % | 41 % |

**The nose gear reaches its end-stop as the plane brakes**, almost stopped, at 2.7 m/s: braking throws the weight of the
plane onto it, and its spring is set for what it carries at rest. Nothing breaks, and it comes back to 32 %.
That is what to expect of the default setting; a player who wants more stiffens the nose gear by hand, with the slider
([Default or manual](../README.md#default-or-manual)).

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. The autoland has no key: they write MechJeb's
settings file anew and click the button, so leave the mouse and the window of KSP alone meanwhile. In
[`ksp-auto-tests/wheels/fixed-tuning/automation/`](../../../../ksp-auto-tests/wheels/fixed-tuning/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `fixed-tuning`, and the save of the approach put into it | `_setup` | `python setup.py --step 1` |
| The install, with this mod | `plane` | `python setup.py --install mechjeb-fix` |
| The protocol | `plane` | `python run.py --install mechjeb-fix --log plane-mechjeb-fix.log.gz > plane-mechjeb-fix.txt` |

`run.py` prints a raw log: a section per scene, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables the figures above come from, and `validate.py --install mechjeb-fix` checks what this
page says of them, one PASS or FAIL per claim: this mod running, no part exploded; the three gears on the default setting, set once;
each between 30 and 42 % of its travel with the tanks full, between 27 and 36 % once landed, and within 10 points of the
others; the springs the same before and after; the plane lighter by about a ton; touching at 58 to 62 m/s and sinking at
less than 2 m/s, back in the air for less than half a second, its 18 parts kept; its main gears never past 90 %. Each script tells how to run it.

The raw log and the `KSP.log` of the run on this page, in
[`ksp-auto-tests/wheels/fixed-tuning/features/plane/`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/plane/):
[`plane-mechjeb-fix.txt`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/plane/plane-mechjeb-fix.txt),
[`plane-mechjeb-fix.log.gz`](../../../../ksp-auto-tests/wheels/fixed-tuning/features/plane/plane-mechjeb-fix.log.gz).
