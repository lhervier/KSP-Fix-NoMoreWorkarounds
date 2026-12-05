# Checking the ground: in flight

Part of [No More Workarounds](../../../../README.md#ground), [Terrain](../README.md#checked): the measurements that
check [the culprit](../the-culprit.md) in flight, where the quads of the highest level are built and dropped all the
time as the craft goes. A rocket is launched from the launchpad and flies into the sea, while the quads under it are
written about once a second: one flight on Kerbin, one on Earth in Real Solar System, on stock, then with this mod.

[KSP Diag - Terrain Quads](https://github.com/lhervier/KSP-Diag-TerrainQuads) takes the readings: at each press of
its *Log* button, it writes, for every quad of the highest level, the distance from the centre of the body to each of
its vertices, and, in a second file, the craft, its speed and how many times the world moved since the previous *Log*.
The files and their columns are told in
[its page](https://github.com/lhervier/KSP-Diag-TerrainQuads/blob/main/docs/what-it-shows.md#the-log-button).

This fix is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so every run on this page is played in an install that has it: KSP 1.12.5 with Harmony, ModuleManager, KSP
Community Fixes 1.41.1, the instrument, and [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which
plays the protocol — and this mod, or not; on Earth, [Real Solar System](https://github.com/KSP-RO/RealSolarSystem),
what it requires, and its textures at 2048, at the latest version CKAN offered on the day of the runs (Real Solar System
20.1.3.0).

Each quad is rounded once, when it is built, through the frame of the moment
([A frame that moves: the floating origin](../../how-ksp-builds-the-ground/README.md#a-frame-that-moves-the-floating-origin)).
On the ground, the quads under a craft are built together. In flight, they are built one after the other as the
craft goes, each through the frame of its own moment, while the floating origin moves every 500 m the craft travels,
and every frame once it goes fast.

## The craft

[`Quad-Rocket`](../../../../ksp-auto-tests/ground/terrain/checking/flight/Quad-Rocket.craft): a command pod on two
fuel tanks and a single engine, with two fins and a parachute that is never opened, held on the launchpad by a launch
clamp, and built leaning about 49° from the vertical, towards the east, so that it flies a low curve over the sea
rather than straight up. Copy it into the `Ships/VAB` folder of a sandbox game: on Kerbin, it is launched from the
launchpad of the Space Center; in Real Solar System, from the one of Cape Canaveral.

Launch it from the Vehicle Assembly Building, not from a save made on the launchpad: loaded from such a save, the
same craft flew a lower curve, and on Earth hit the coast in three flights out of eight, before any quad was built
on the way.

## The protocol

1. Launch the craft from the Vehicle Assembly Building onto the launchpad, a kerbal aboard: the pod has no probe
   core, and empty it can neither throttle up nor steer. Every flight ends in the sea and leaves its kerbal missing,
   so a game runs out of crew after a few flights. Open the cheats (`Alt+F12`, *Cheats*) and turn on *Infinite
   Propellant* and *Infinite Electricity*. Turn SAS on (`T`) and the throttle to full (`Z`).
2. Press the space bar once: the engine lights, and the launch clamp still holds the craft. A second later, press
   *Log*.
3. Press the space bar again: the clamp lets go, and the craft lifts off.
4. From then on, touch nothing but the *Log* button: press it about once a second, by the mission clock, until the
   craft falls into the sea.

The two files are in `GameData/KSPDiagTerrainQuads/PluginData/`; KSP starts a new pair at the first *Log* after it
starts.

Where two quads of the highest level share an edge, their vertices along it should be at the same distance from the
centre of the body; the **step** between them is how far apart they are, in the same *Log*. *Siblings* are two quads
split from the same quad, at the same moment; *cousins* any other two, split again into those both there from the
first *Log*, built together as the scene opened, and those of which one at least was built during the flight. For each
quad, from one *Log* to the next it appears in, **how much it moved** is the largest change of the distance of one of
its vertices, split by the speed of the craft at the second *Log*, under or over 100 m/s: under it, stock places the
quads again at each move of the world (`FloatingOrigin.FixedUpdate`).

The files hold no neighbours, only names and distances. Two edges are taken as one shared edge when the distances
along them rise and fall the same way, to within 20 mm between each pair of vertices, and are apart by the same amount
all along, to within 1 mm. An edge along which the ground rises and falls by less than a metre in all is left out:
flat ground would match any other flat ground.

If nothing were wrong, two quads that share an edge would meet there, whenever each was built.

## On Kerbin

From the launchpad of the Space Center, 599.9 km from the centre of Kerbin, where the step of a float is 62.5 mm; the
highest subdivision level of Kerbin is 10.

**On stock**, 70 *Logs* over 69 seconds of game time: the first on the launchpad, the engine lit and the clamp still
holding; the craft then rose to 920 m and reached 635 m/s, and the last *Log* was taken 54 m above the sea. The world
moved once as the scene opened, never while the craft was slower than 100 m/s, then 2,283 times, every frame from
about 235 m/s on. 336 quads of level 10 were written, most of them in several *Logs*.

**This mod as installed**, the only difference: 68 *Logs*, up to 855 m and 617 m/s, the world moved 2,171 times,
every frame from about 237 m/s on; 328 quads of level 10. No two flights follow exactly the same curve: this one went
65 m less high.

For the quads of level 10, in millimetres, the median, the 90th percentile and the largest value:

| | on stock | with this mod |
|---|---|---|
| the same quad, from one *Log* to the next, over 100 m/s | 0.056 / 0.247 / 0.613 | 0.046 / 0.226 / 0.839 |
| the step between siblings | 0.012 / 0.051 / 0.455 | 0.060 / 0.225 / 0.819 |
| the step between cousins both there from the first *Log*, built as the scene opened | 0.013 / 0.057 / 0.389 | 0.069 / 0.218 / 0.908 |
| **the step between cousins, one at least built during the flight** | **6.740 / 19.981 / 33.585** | **0.057 / 0.190 / 0.691** |

Each line compares 3,566 to 10,859 pairs of *Logs* or shared edges, about as many on stock as with this mod. Under
100 m/s, nothing moved either way, to the thousandth of a millimetre: the world did not move in that time.

## On Earth

From the launchpad of Cape Canaveral, 6,371.0 km from the centre of Earth, where the step of a float is 500 mm; the
highest subdivision level of Earth is 11. The same craft flies a lower and shorter curve there than on Kerbin.

**On stock**, 54 *Logs* over 53 seconds of game time, up to 597 m and 494 m/s, the last *Log* taken 23 m above the
sea. The world moved once as the scene opened, never under 100 m/s, then 1,447 times, every frame from about 237 m/s
on. 228 quads of level 11 were written.

**This mod as installed**: 53 *Logs*, up to 566 m and 487 m/s, the world moved 1,384 times, every frame from about
238 m/s on; 224 quads of level 11.

For the quads of level 11, in millimetres, the median, the 90th percentile and the largest value:

| | on stock | with this mod |
|---|---|---|
| the same quad, from one *Log* to the next, over 100 m/s | 0.154 / 0.810 / 2.296 | 0.143 / 0.751 / 2.439 |
| the step between siblings | 0.048 / 0.292 / 1.432 | 0.278 / 0.861 / 2.390 |
| the step between cousins both there from the first *Log*, built as the scene opened | 0.046 / 0.342 / 1.331 | 0.259 / 0.784 / 2.317 |
| **the step between cousins, one at least built during the flight** | **46.406 / 290.533 / 423.818** | **0.334 / 0.821 / 1.555** |

Each line compares 717 to 9,844 pairs, about as many on stock as with this mod. The quads of Earth are larger than
those of Kerbin, and the flight shorter: far fewer are built on the way, some 700 shared edges between cousins built
in flight, against 3,600 on Kerbin. Under 100 m/s, nothing moved either way.

The `KSP.log` of both sessions with this mod has `[NMW/Terrain] Terrain fix installed`, and no warning or error of
the fix: it refused no correction.

## What the measurements say

- **On stock, in flight, the ground is not one surface.** Two quads of the highest level built at different moments
  of the flight step up or down where they meet: by 6.7 mm in the median and up to 33.6 mm on Kerbin, by 46 mm in the
  median and up to 424 mm on Earth, where the step of a float is eight times larger. Two quads built at the same
  moment meet within 0.46 mm on Kerbin and 1.4 mm on Earth.
- **The step stays as long as the two quads do.** Faster than 100 m/s, each quad keeps the height it was built at:
  from one *Log* to the next, a vertex moved by 0.84 mm at most on Kerbin and 2.4 mm on Earth, through thousands of
  moves of the world.
- **With this mod, the steps are gone.** Cousins built during the flight meet within 0.691 mm on Kerbin and
  1.555 mm on Earth, no worse than those built together or than siblings: when a quad was built no longer matters.
  Siblings meet a little less closely than on stock (0.060 mm against 0.012 in the median on Kerbin, 0.278 mm against
  0.048 on Earth): on stock, two siblings carry the same rounding, with this mod each is placed on its own. Where
  those remainders come from has not been checked on its own.
- **These flights say nothing of a move of the world at low speed.** Stock places the quads again after a move only
  when the active craft is landed or slower than 100 m/s (`FloatingOrigin.FixedUpdate`), and the world did not move
  while these craft were that slow; [driving on while the world moves](driving.md) covers that case. Nor do they say
  anything of the statics, or of a gap along the ground beside an edge: the *Log* writes distances from the centre of
  the body, so a step up or down shows, a gap or an overlap does not.
- **Two bodies are enough.** Kerbin and Earth are the two ends of what a player lands on: a float's step of 62.5 mm
  and of 500 mm, a stock body and one made by Kopernicus. The code that places a quad is the same on every body, and
  the steps grow with the float's step.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods, those of other authors at the latest version it
offers on the day of the run. They change the KSP install the environment variable `KSPDIR` points at (its mods, its
`settings.cfg`, a game under `saves/`), and ask first: a clean stock install, kept for the tests, is best. They start
KSP and quit it themselves. In
[`ksp-auto-tests/ground/terrain/automation/`](../../../../ksp-auto-tests/ground/terrain/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox games `terrain` and `terrain-rss`, and the craft put into them | `_setup` | `python setup.py` |
| The install, on stock or with this mod | `flight` | `python setup.py --install stock` (or `fix`, `rss-stock`, `rss-fix`) |
| The protocol, on the same install | `flight` | `python run.py --install stock --log flight-kerbin-stock.log.gz > flight-kerbin-stock.txt` |

`setup.py` writes the game's `persistent.sfs` anew, as `_setup` made it, so that the craft is launched with a kerbal
whatever the flights before left. `run.py` takes a *Log* every second, on a clock of its own, until the craft is no
longer flying. The quads the *Logs*
write fill some 40 MB a flight: right after it, `run.py` reads the two files with `quads.py`, which finds the shared
edges as told above, and prints what it finds into its raw log, with the answer of each *Log* (`--keep-quads` copies
the two files too). From that log and the `KSP.log` of the session, `extract.py` writes the tables of this page, and
`validate.py --install stock` (or `fix`, `rss-stock`, `rss-fix`) checks what this page says of them, one PASS or FAIL
per claim. Each script tells how to run it. A run takes about two and a half minutes, KSP started and quit included.

The craft, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/terrain/checking/flight/`](../../../../ksp-auto-tests/ground/terrain/checking/flight/):

- the craft: [`Quad-Rocket.craft`](../../../../ksp-auto-tests/ground/terrain/checking/flight/Quad-Rocket.craft);
- on Kerbin, on stock: [`flight-kerbin-stock.txt`](../../../../ksp-auto-tests/ground/terrain/checking/flight/flight-kerbin-stock.txt),
  [`flight-kerbin-stock.log.gz`](../../../../ksp-auto-tests/ground/terrain/checking/flight/flight-kerbin-stock.log.gz);
- on Kerbin, this mod as installed: [`flight-kerbin-fix.txt`](../../../../ksp-auto-tests/ground/terrain/checking/flight/flight-kerbin-fix.txt),
  [`flight-kerbin-fix.log.gz`](../../../../ksp-auto-tests/ground/terrain/checking/flight/flight-kerbin-fix.log.gz);
- on Earth, on stock: [`flight-earth-rss-stock.txt`](../../../../ksp-auto-tests/ground/terrain/checking/flight/flight-earth-rss-stock.txt),
  [`flight-earth-rss-stock.log.gz`](../../../../ksp-auto-tests/ground/terrain/checking/flight/flight-earth-rss-stock.log.gz);
- on Earth, this mod as installed: [`flight-earth-rss-fix.txt`](../../../../ksp-auto-tests/ground/terrain/checking/flight/flight-earth-rss-fix.txt),
  [`flight-earth-rss-fix.log.gz`](../../../../ksp-auto-tests/ground/terrain/checking/flight/flight-earth-rss-fix.log.gz).
