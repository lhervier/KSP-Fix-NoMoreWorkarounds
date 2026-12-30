# Integration: planes landing

Part of [No More Workarounds](../../../README.md#integration-tests): two planes of the game, one of 5.5 t and one of 49 t,
landed on the runway by the autopilot of [MechJeb](https://github.com/MuMech/MechJeb2), every fix of this mod at work at
once.

<img src="imgs/planes-landing.jpg" width="640" alt="An airliner, its landing gears out, a few metres above the start of the runway of the space centre, its shadow on the markings">

*The Stearwing A300 coming in over the start of the runway.*

Each fix has its own pages, played on a vessel built to show its bug. A landing calls on several at once: the springs of
the landing gears ([Fixed Tuning](../../wheels/fixed-tuning/README.md)), how they take a shock
([Damper Bounce](../../wheels/damper-bounce/README.md)), and what happens when they are pushed all the way in at
60 m/s ([End-Stop Slide](../../wheels/end-stop-slide/README.md)). An autopilot flies the same approach every time, so
that the landings can be compared.

It is played in stock KSP too. Both installs hold KSP 1.12.5, Harmony, ModuleManager, KSP Community Fixes 1.41.1,
MechJeb 2.14.3.0 and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol; the
second holds this mod, as installed. Its scripts guard the whole mod against a regression, a new version of KSP or of
this mod.

## The planes

Two planes that come with the game, full of fuel, a pilot aboard. Each save holds one, already in the air, 13 km west of
the runway of the space centre and 850 m up, gears out, SAS on. They were made in stock KSP: no setting of this mod is in
them.

| Plane | Save | Mass | Parts | Landing gears |
|---|---|---|---|---|
| Aeris 3A | [`integration-aeris-3a.sfs.zip`](../../../ksp-auto-tests/common/integration/planes-landing/integration-aeris-3a.sfs.zip) | 5.5 t | 18 | three LY-10 |
| Stearwing A300 | [`integration-stearwing-a300.sfs.zip`](../../../ksp-auto-tests/common/integration/planes-landing/integration-stearwing-a300.sfs.zip) | 49 t | 56 | two LY-60, an LY-35 at the nose |

Unzip them into the folder of a sandbox game, and load them from that game.

## The protocol

MechJeb shares the work between two windows, both opened from its menu, at the top of the screen:

- **Aircraft Approach & Autoland** chooses the path: the runway, the speeds, when to brake;
- **Aircraft Autopilot** holds the stick and the throttle to follow it. Leave its "Engage autopilot" alone: the first
  window calls on it.

For each plane:

1. **Load the save, and pause** (Escape). SAS holds the plane for ten seconds or so, no more.
2. **Choose the runway.** In *Aircraft Approach & Autoland*, choose `KSC Runway 09`. The window opens on a runway of
   the desert, 680 km away, and as soon as it opens, the plane heads for the runway it shows.
3. **Set the landing**, in the same window. MechJeb brings back what was typed last, whatever the save holds:

   | | Approach speed | Touchdown speed | Brake as soon as landed |
   |---|---|---|---|
   | Aeris 3A | 80 m/s | 60 m/s | no |
   | Stearwing A300 | 120 m/s | 85 m/s | yes |

4. **For the Stearwing, check the gains.** In *Aircraft Autopilot*, click "PID", at the bottom. The line "Pitch" must read
   Kp 15, i 2, d 0. The save holds them.
5. **Land.** Click "Autoland", resume the game, and turn SAS off (T). Touch nothing until the plane has stopped, about three
   minutes later.

**Why these gains.** With MechJeb's own (2, 1 and 0.005), the Stearwing rocks up and down all along the approach, and
hits the ground kilometres before the runway, with or without this mod. The first gain answers to how far the
plane is from its path now, the second to how far it has been so far. Under a heavy plane, the first is too weak, and the
second always late.

From 100 m of altitude down, at every physics step, the scripts read the speeds, the place and the parts of the plane,
whether each landing gear touches, how far it is pushed in, and its spring.

## What it shows

| | stock KSP | with this mod |
|---|---|---|
| **Aeris 3A**: touches at, sinking at | 60.0 m/s, 1.5 m/s | 60.0 m/s, 1.5 m/s |
| back in the air after the touch | **5.4 s** | **never** |
| main gears pushed in, at most | 103 % | 69 % |
| nose gear pushed in, at most | 100 % | 100 %, braking |
| stops, past the start of the runway | 1224 m | 1280 m |
| parts left, of 18 | 18 | 18 |
| **Stearwing A300**: touches at, sinking at | 85.0 m/s, 1.4 m/s | 85.0 m/s, 1.4 m/s |
| back in the air after the touch | never | never |
| main gears pushed in, at most | 70 % | 41 % |
| nose gear pushed in, at most | 93 % | 87 %, braking |
| stops, past the start of the runway | 1247 m | 1220 m |
| parts left, of 56 | 56 | 56 |

**Both planes land whole, in stock KSP and with this mod**, at the same speed and the same place.

**It is the same every time.** The Aeris was landed four times in each install: back in the air for 4.8 to 5.4 s in stock
KSP, never with this mod. The Stearwing was landed three times in each, without a bounce.

**In stock KSP, the Aeris bounces.** Its three gears reach the end of their travel, and throw the plane back up. It flies
on for five seconds, climbs nine metres, and comes down again. With this mod, the main gears stop short of
their end, and the wheels stay on the runway.

**With this mod, the nose gears are pushed in by the braking, not by the touch.** At the touch, that of the Aeris goes to
31 %. Ten seconds later, as the plane brakes to a stop, all its weight comes onto it: it is at its end-stop for a fifth
of a second, at 4 m/s, and the plane neither bounces nor breaks. Its spring is set for what it carries at rest
([Automatic or manual](../../wheels/fixed-tuning/README.md#automatic-or-manual)).

**It bounces because it was loaded in the air.** KSP does not save the springs of the gears, and works them out again only
once a wheel is on the ground: the plane touches without any. A plane that has just taken off still has them, and does not
bounce. [Fixed Tuning](../../wheels/fixed-tuning/README.md) sets them in the air too:
[a plane loaded in the air](../../wheels/fixed-tuning/checking/loaded-in-flight.md).

**The Stearwing does not bounce in either.** In stock KSP, its nose gear is pushed almost to its end as it
touches; with this mod, close to it too, but as it brakes.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. The autoland has no key: they write MechJeb's
settings file anew and click the button, so leave the mouse and the window of KSP alone meanwhile. In
[`ksp-auto-tests/common/integration/automation/`](../../../ksp-auto-tests/common/integration/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `integration`, and the saves put into it | `_setup` | `python setup.py` |
| The install, without this mod | `planes-landing` | `python setup.py --install mechjeb-stock` |
| The protocol | `planes-landing` | `python run.py --install mechjeb-stock --log planes-landing-mechjeb-stock.log.gz > planes-landing-mechjeb-stock.txt` |
| The install, with this mod | `planes-landing` | `python setup.py --install mechjeb-fix` |
| The protocol | `planes-landing` | `python run.py --install mechjeb-fix --log planes-landing-mechjeb-fix.log.gz > planes-landing-mechjeb-fix.txt` |

`run.py` prints a raw log: a section per plane, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the tables the figures above come from, and `validate.py --install <install>` checks what
this page says of them, one PASS or FAIL per claim: this mod running with it only, no part exploded, no exception; each
plane on the runway, at its speed, stopped on it and whole; its gears' springs before the touch, how
long it goes back in the air, and how far its gears are pushed in. The claims marked `(fix)` are what this mod promises: for both planes, a spring before the touch; for the Aeris,
the last two. In stock KSP, they fail, and no other. Each script tells how to run it.

The raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/common/integration/planes-landing/`](../../../ksp-auto-tests/common/integration/planes-landing/):

- stock KSP: [`planes-landing-mechjeb-stock.txt`](../../../ksp-auto-tests/common/integration/planes-landing/planes-landing-mechjeb-stock.txt),
  [`planes-landing-mechjeb-stock.log.gz`](../../../ksp-auto-tests/common/integration/planes-landing/planes-landing-mechjeb-stock.log.gz);
- with this mod: [`planes-landing-mechjeb-fix.txt`](../../../ksp-auto-tests/common/integration/planes-landing/planes-landing-mechjeb-fix.txt),
  [`planes-landing-mechjeb-fix.log.gz`](../../../ksp-auto-tests/common/integration/planes-landing/planes-landing-mechjeb-fix.log.gz).
