# Integration: a rover on a truck

Part of [No More Workarounds](../../../README.md#integration-tests): a small rover parked on the deck of a truck that
drives, brakes and turns, every fix of this mod at work at once.

<img src="imgs/rover-on-a-truck.jpg" width="640" alt="A truck on six wheels on the grass near the space centre, a small four-wheeled rover parked on its flat deck, behind the cabin">

*The rover parked on the truck, as the save loads.*

Each fix has its own pages, played on a vessel built to show its bug. This page shows the fixes holding together on
two vessels, one carrying the other: a rover parked on a deck, brakes on, held by nothing else. Its wheels do not touch
the ground but a vessel that moves, and what holds them there is what holds any wheel: their tyres
([Terrain Grip](../../wheels/terrain-grip/README.md)), their springs
([Fixed Tuning](../../wheels/fixed-tuning/README.md)) and, when they are pushed all the way in, their end-stops
([End-Stop Slide](../../wheels/end-stop-slide/README.md)), which must then follow the deck, not the ground.

Unlike [the base](mun-base.md) and [the crane](mun-crane.md), it is played in stock KSP too, for comparison. Both
installs hold KSP 1.12.5, Harmony, ModuleManager, KSP Community Fixes 1.41.1 and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol; the second holds this
mod, as installed. Its scripts guard the whole mod against a regression, a new version of KSP or of this mod.

## The truck and the rover

[`integration-rover-on-a-truck.sfs.zip`](../../../ksp-auto-tests/common/integration/rover-on-a-truck/integration-rover-on-a-truck.sfs.zip):
unzip it into the folder of a sandbox game and load it from that game.

`Truck`, 42 parts and 6 t on six TR-2L wheels, stands on flat grass, south of the runway of the space centre.
`Light Rover`, 8 parts and 0.26 t on four RoveMax Model S2 wheels, is parked on its deck, brakes on. The rover was put
down there with this mod, and the settings of this mod were then taken out of the save: in stock KSP, both have the
springs the game gives them; with this mod, those Fixed Tuning gives them as they load.

## The protocol

1. **Parked**: load the save, and leave the truck alone for 20 s, brakes on.
2. **After time warp**: warp an hour on rails, and leave it alone for 20 s more.
3. **Straight on, then braking**: load the save again, drive 150 m at 12 m/s, and brake to a stop.
4. **Turning**: load the save again, full throttle up to 10 m/s, then throttle off and the truck turned left for 5 s,
   on the same circle in both installs, and brake to a stop.

At every other physics step, where the rover stands in the frame of the truck, how far it leans, the speed of the truck
and the parts of each are read.

## What it shows

| | stock KSP | with this mod |
|---|---|---|
| parked, 20 s: the rover slides | 0.4 cm | 0.0 cm |
| after time warp, 20 s: it slides | 0.3 cm | 0.0 cm |
| straight on: it slides back as the truck sets off | 21.1 cm | 8.3 cm |
| straight on: once the truck has stopped, it is off its place by | 1.0 cm | 2.7 cm |
| turning: the circle, the push aside | 26.6 m, 4.1 m/s² | 29.3 m, 3.8 m/s² |
| turning: it slides out | 76.9 cm | 95.8 cm |
| on the deck, whole, at the end of every scene | yes | yes |

**The rover rides the truck, in stock KSP and with this mod.** With this mod it does not creep on a truck at rest, and it
slides back less than half as far as the truck sets off. As the truck brakes, it comes back almost to its place in both.

**In the turn, there is no difference.** Pushed aside alike, the rover slides alike. Played again, it slid 76.4 cm
in stock KSP, and 62.9 and 100.1 cm with this mod: the two overlap.

**The truck itself turns wider with this mod**, for the same steering: at half of it and 10 m/s, on a circle of 55 m
instead of 23 m. [Steering Scrub](../../wheels/steering-scrub/README.md) gives its wheels the angles geometry asks
for. The protocol steers it to the full with this mod and to a quarter in stock KSP, for about the same circle.

**What this page leaves alone.** Nothing ties the rover to the deck. Turning on for 8 s instead of 5, it fell off with this
mod, and was still sliding in stock KSP. To carry a rover on a journey, dock it.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/common/integration/automation/`](../../../ksp-auto-tests/common/integration/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `integration`, and the saves put into it | `_setup` | `python setup.py` |
| The install, without this mod | `rover-on-a-truck` | `python setup.py --install stock` |
| The protocol | `rover-on-a-truck` | `python run.py --install stock --log rover-on-a-truck-stock.log.gz > rover-on-a-truck-stock.txt` |
| The install, with this mod | `rover-on-a-truck` | `python setup.py --install fix` |
| The protocol | `rover-on-a-truck` | `python run.py --install fix --log rover-on-a-truck-fix.log.gz > rover-on-a-truck-fix.txt` |

`run.py` prints a raw log: a section per scene, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the table the figures above come from, and `validate.py --install <install>` checks what
this page says of them, one PASS or FAIL per claim: this mod running with it only, three flights started, no
exception; the truck whole, as fast as asked, and turning on a circle of 24 to 33 m; the rover still on the deck,
whole, at every scene; and how far it slid, less than 2 cm at rest, 15 cm straight on, 150 cm turning. The claim marked
`(fix)`, the 15 cm straight on, is what this mod promises: in stock KSP, it fails, and no other. Each script tells how to run it.

The raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/common/integration/rover-on-a-truck/`](../../../ksp-auto-tests/common/integration/rover-on-a-truck/):

- stock KSP: [`rover-on-a-truck-stock.txt`](../../../ksp-auto-tests/common/integration/rover-on-a-truck/rover-on-a-truck-stock.txt),
  [`rover-on-a-truck-stock.log.gz`](../../../ksp-auto-tests/common/integration/rover-on-a-truck/rover-on-a-truck-stock.log.gz);
- with this mod: [`rover-on-a-truck-fix.txt`](../../../ksp-auto-tests/common/integration/rover-on-a-truck/rover-on-a-truck-fix.txt),
  [`rover-on-a-truck-fix.log.gz`](../../../ksp-auto-tests/common/integration/rover-on-a-truck/rover-on-a-truck-fix.log.gz).
