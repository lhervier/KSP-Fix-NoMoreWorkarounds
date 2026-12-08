# Destroyed buildings

Part of [No More Workarounds](../../../../../README.md#ground), [Statics](../../README.md#non-regression-tests): one
non-regression test, on stock.

**Status: checked on Kerbin.** The VAB, brought down in flight while this fix has the KSC out of its terrain
sphere, collapses, shows as destroyed at the space centre, stays in ruins in the next flight and through a quickload,
and stands again once repaired, as without this fix. Through it all, the launchpad and the runway stay within
0.122 mm; without this fix, the launchpad moves by 42 to 127 mm over its arrivals.

*Why.* KSP finds a destructible building of the KSC by its path from the `SpaceCenter` object of the KSC down
to it (`HierarchyUtil.CompileID`), and saves its state under that path. This fix changes the parent of the
KSC in flight, not what hangs below it ([The fix: the statics](../../the-fix.md)). The test checks
that nothing else depends on where the KSC hangs: a building hit while the KSC is out of its sphere, its
collapse cut short by the KSC going back under it, and its state carried to the space centre, through a
quickload, and through its repairs.

## The test

KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1 and [KSP Diag - Terrain
Height](https://github.com/lhervier/KSP-Diag-TerrainHeight), which reads, under a craft, the first surface a ray
pointed straight down meets, here the launchpad or the runway, and the height KSP computes for the ground at the same
spot. Every figure below is one of its lines: *Difference*, the first minus the second, in millimetres.

A career at the Custom difficulty: the largest starting funds and science (500 000 and 5 000), funds penalties at
10 %, *Bypass Entry Purchase After Research* on, and the largest building impact damage multiplier, 1 (at the Normal
difficulty, a craft dropped onto the VAB does not bring it down); the Research and Development at its last level and
the nodes the craft below need researched, every other facility at its first level:
[`career-with-the-parts.sfs.zip`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/destroyed-buildings/career-with-the-parts.sfs.zip),
to copy as `persistent.sfs` into a new folder of `saves`. Then:

1. the menu of the VAB, at the space centre: no repairs needed;
2. [`VAB-Fairing.craft`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/destroyed-buildings/VAB-Fairing.craft),
   an empty clamshell fairing of 13 m on its AE-FF2 base, a probe on top, 3.06 t, launched from the VAB onto the
   launchpad, then moved 350 m above the middle of the roof of the VAB (`Alt+F12 → Cheats → Set Position`, latitude
   −0.0964°, longitude −74.6237°): it falls onto the roof. A second after the VAB starts collapsing, *Revert to
   Launch*;
3. the same drop, the VAB left to collapse; then the space centre, and the menu of the VAB;
4. the VAB being out of use, the Space Plane Hangar entered through its building, and
   [`Diag3-Rover.craft`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/destroyed-buildings/Diag3-Rover.craft)
   launched onto the runway, its brakes put on at once; a quicksave (F5), then a quickload of it (F9); *Recover*;
5. the VAB repaired from its menu (*Repair*), the VAB entered through its building, and
   [`Diag3-Rocket.craft`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/destroyed-buildings/Diag3-Rocket.craft)
   launched onto the launchpad.

At each arrival, once the craft lies still and the digits of Diag Terrain Height have stopped moving, Diag Terrain
Height records the launchpad or the runway under it, and the state of the VAB is read as the player sees it: intact,
collapsing, destroyed (in ruins). That is played without this mod, then with it, its Statics fix at
`logLevel = Debug` (the `Statics` node of [the settings](../../../../common/settings.md)): at that level, `KSP.log`
says each time this fix takes a static out of its sphere or puts it back under it.

*The fairing.* At some 74 m/s, the base of the fairing explodes on the roof, and its three panels, of 0.96 t each,
are jettisoned onto it at full speed: the VAB comes down at every drop. A part hitting a building counts for its
speed once the hit is solved (`DestructibleBuilding.OnCollisionEnter`), next to nothing when the roof stops it, where
a jettisoned panel, with no part above it, counts for the square of its speed. The craft of tanks the test dropped
before, three full Rockomax X200-32 under a probe, often bounced off the roof as its lowest tank exploded, and brought
the VAB down a few times in ten (in October 2026, once was enough). A drop that leaves the VAB standing is followed by
*Revert to Launch* and another drop, three at most: how many it took is read, not judged.

## Without this mod

| arrival | on | *Difference* | the VAB |
|---|---|---|---|
| the fairing launched | launchpad | +2,720.936 | intact |
| reverted to launch | launchpad | +2,848.125 | intact |
| the rover launched | runway | +4,186.913 | destroyed |
| the quickload | runway | +4,190.112 | destroyed |
| the rocket launched | launchpad | +2,799.627 | intact |

| on | arrivals | *Difference*, lowest | *Difference*, highest | spread |
|---|---|---|---|---|
| launchpad | 3 | +2,720.936 | +2,848.125 | 127.190 mm |
| runway | 2 | +4,186.913 | +4,190.112 | 3.199 mm |

| step | the VAB | what it reads |
|---|---|---|
| its menu, at the start | — | level 1 of 3, damage 0 %, 285,900 funds left |
| a second after the first drop brings it down | collapsing | drop 1 of at most 3: collapsing 10.2 s after *Set Position* |
| reverted to launch | intact | — |
| once the second drop has brought it down | destroyed | drop 1 of at most 3: collapsing 10.1 s after *Set Position*, in ruins 18.3 s later |
| its menu, back at the space centre | — | level 1 of 3, damage 100 %, repairs 2,396.4 funds, 293,311 funds left |
| the rover launched | destroyed | — |
| the quickload | destroyed | — |
| repaired from its menu | — | level 1 of 3, damage 0 %, 290,915 funds left |
| its menu, once repaired | — | level 1 of 3, damage 0 %, 290,915 funds left |
| the rocket launched | intact | — |

Without this mod, how far the launchpad and the runway move changes from one run to the next. Played three times,
the fairing bringing the VAB down at the first drop each time: the launchpad by 127.190, 41.941 and 84.487 mm over its
three arrivals, more than a tenth of a float step (62.5 mm at that distance from the centre of Kerbin) every time; the
runway by 3.199, 22.242 and 129.757 mm over its two. The runs above are the first.

## With this mod

| arrival | on | *Difference* | the VAB |
|---|---|---|---|
| the fairing launched | launchpad | +2,747.244 | intact |
| reverted to launch | launchpad | +2,747.138 | intact |
| the rover launched | runway | +4,063.915 | destroyed |
| the quickload | runway | +4,063.793 | destroyed |
| the rocket launched | launchpad | +2,747.181 | intact |

| on | arrivals | *Difference*, lowest | *Difference*, highest | spread |
|---|---|---|---|---|
| launchpad | 3 | +2,747.138 | +2,747.244 | 0.106 mm |
| runway | 2 | +4,063.793 | +4,063.915 | 0.122 mm |

| step | the VAB | what it reads |
|---|---|---|
| its menu, at the start | — | level 1 of 3, damage 0 %, 285,900 funds left |
| a second after the first drop brings it down | collapsing | drop 1 of at most 3: collapsing 10.1 s after *Set Position* |
| reverted to launch | intact | — |
| once the second drop has brought it down | destroyed | drop 1 of at most 3: collapsing 10.1 s after *Set Position*, in ruins 17.6 s later |
| its menu, back at the space centre | — | level 1 of 3, damage 100 %, repairs 2,396.4 funds, 291,711 funds left |
| the rover launched | destroyed | — |
| the quickload | destroyed | — |
| repaired from its menu | — | level 1 of 3, damage 0 %, 289,315 funds left |
| its menu, once repaired | — | level 1 of 3, damage 0 %, 289,315 funds left |
| the rocket launched | intact | — |

In `KSP.log`, this fix takes the KSC out of its sphere at every arrival in flight, and puts it back under it as each
flight ends. The fairing hits the roof while the KSC is out of its sphere, and the KSC goes back under it for *Revert
to Launch*, the VAB still collapsing. The first two flights, stripped of the rest:

```
[HighLogic]: =========================== Scene Change : From EDITOR to FLIGHT =====================
[NMW/Statics] Kerbin: statics placed in double precision (first one, 'KSC', corrected by 45.93 mm)
[NMW/Statics] [DEBUG] Kerbin static 'KSC': out of its sphere, corrected by 45.93 mm
[Collision Enhancer] EXPLODE on "fairingSize2" (vel: 74)
fairingSize2 Exploded!! - blast awesomeness: 0.5
[NMW/Statics] [DEBUG] Kerbin static 'KSC': back under its sphere
[HighLogic]: =========================== Scene Change : From FLIGHT to FLIGHT =====================
[NMW/Statics] [DEBUG] Kerbin static 'KSC': out of its sphere, corrected by 112.07 mm
[Collision Enhancer] EXPLODE on "fairingSize2" (vel: 74)
fairingSize2 (VAB-Fairing) Exploded!! - blast awesomeness: 0.5
[NMW/Statics] [DEBUG] Kerbin static 'KSC': back under its sphere
[HighLogic]: =========================== Scene Change : From FLIGHT to SPACECENTER =====================
```

## What the results show

**Nothing in the life of a destructible building depends on where the KSC hangs.** With this fix as without it, the
VAB collapses under the fairing, stands again after a *Revert to Launch* made while it collapses, shows as destroyed
in its menu at the space centre (2 396.4 funds of repairs at these funds penalties), stays in ruins in the next flight
and through the quickload, and stands again once repaired. With this fix, the KSC is out of its sphere every time the
fairing hits the roof, and goes back under it as each flight ends; the launchpad stays within 0.106 mm over its three
arrivals and the runway within 0.122 mm over its two. Without this mod, the launchpad moves by 42 to 127 mm over its
arrivals, the runway by 3 to 130 mm. While the test plays, both logs show no error and the same one exception, as
KSP starts: `Terminating stock loader coroutine, this is intended and not an error`, of KSP Community Fixes. As KSP
quits from the flight, the log without this mod shows an exception of the game's interface being torn down
(`CrewHatchController.OnDestroy`).

## Played by a script

The test is played by scripts, through [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): no AI,
nothing but Python 3 and the command line of [CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They
change the KSP install the environment variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under
`saves/`), and ask first: a clean stock install, kept for the tests, is best. They start KSP and quit it themselves.
In [`ksp-auto-tests/ground/statics/automation/`](../../../../../ksp-auto-tests/ground/statics/automation/):

| Step | Folder | Script |
|---|---|---|
| The career game `statics-career`, from `career-with-the-parts`, the fairing and the rocket put into its `Ships/VAB`, the rover into its `Ships/SPH` | `_setup` | `python setup.py --step 1` |
| The install: without this mod, or with it, its Statics fix at `logLevel = Debug`; the `persistent.sfs` of the game written anew | `destroyed-buildings` | `python setup.py --install career-stock` (or `career-fix`) |
| The test, on the same install | `destroyed-buildings` | `python run.py --install career-stock --log career-stock.log.gz > career-stock.txt` |

`career-stock` and `career-fix` hold the mods of the other pages' `stock` and `fix`, for a game of their own.
`run.py` drops the fairing, launches the craft, reads the VAB through `list_buildings` of KSP-Util-MCPServer and
prints a raw log: one section per step, one line per reading of the game. From it and the `KSP.log` of the session,
`extract.py` writes the tables of this page, and `validate.py --install career-stock` (or `career-fix`) checks what
this page says of them, one PASS or FAIL per claim: the VAB undamaged at the start, collapsing after the first drop,
standing after the revert, in ruins after the second drop, in the next flight and through the quickload, standing once
repaired; its menu at damage 100 % with repairs to pay, then at 0 %; five arrivals, on the launchpad or the runway,
the craft landed and at rest; a flight in `KSP.log` for each launch, revert and quickload, parts exploding in the
flights of the drops alone; no warning of this fix, and no error or exception with it in its stack; without this mod, the launchpad moving by
more than a tenth of a float step over its arrivals (the runway is read, not judged); and,
with this mod, the KSC taken out of its sphere once in every flight and put back under it as each flight ends, out of
its sphere when each drop hits, and the launchpad and the runway within half a millimetre over their arrivals. Each
script tells how to run it.

The craft, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/statics/non-regression/stock/destroyed-buildings/`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/destroyed-buildings/):

- the craft: [`VAB-Fairing.craft`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/destroyed-buildings/VAB-Fairing.craft),
  [`Diag3-Rover.craft`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/destroyed-buildings/Diag3-Rover.craft),
  [`Diag3-Rocket.craft`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/destroyed-buildings/Diag3-Rocket.craft);
- without this mod: [`career-stock.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/destroyed-buildings/career-stock.txt),
  [`career-stock.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/destroyed-buildings/career-stock.log.gz);
- with this mod: [`career-fix.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/destroyed-buildings/career-fix.txt),
  [`career-fix.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/destroyed-buildings/career-fix.log.gz).
