# The scatter

Part of [No More Workarounds](../../../../../README.md#ground), [Scatter](../../README.md#limits-and-solutions): one
limit, on stock.

**Status: checked on Kerbin and on the Mun, a stock gap the terrain fix widens on Kerbin at loading, and a
jump it adds while you drive, both closed by the scatter fix of this mod, on by default — visual only on a
stock install.** Terrain scatter — the rocks, and around the KSC the grass and the trees — is
already drawn off the ground in stock, differently at every load. The terrain fix does not move it, so it
does not open that gap, but the scatter does not share the ground's correction: on Kerbin the gap gets
wider, and while you drive, the scatter now jumps against the ground every time the world moves, where in
stock it moves with the ground. The scatter fix closes both; turned off (`enabled = false` in the `Scatter` node), both come back.

## What goes wrong

The objects of a quad are built from its vertices, in the quad's own coordinates, and hang from a
*holder* that stays under the terrain sphere, placed and drawn from a 600 km vector in a float
([The culprit: the scatter](../../the-culprit.md)). In stock, the quad is placed from the same
vector, and the two often round the same way: the holder is drawn exactly on its quad about a third of
the time on Kerbin, and within a tenth of a millimetre of it three times out of four on the Mun. When the
world moves under a rover, every 500 m, stock places the quad again and Unity draws the holder anew,
through the same frame: the two move together.

The terrain fix places the quad in double precision and leaves the holder as stock placed it, so the two
never agree any more. The ground stops moving; the scatter does not, and all of what moves it against the
ground now comes from its holder: at every load, and at every move of the world while you drive.

## Measured

[KSP Diag - Scatter](https://github.com/lhervier/KSP-Diag-Scatter) measured it, on stock and with the terrain fix
alone — this mod with its scatter fix turned off —, in the same campaigns, played by scripts through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer) with the protocols of the checking pages. These
records are kept as published, without a script to play them again: the tests play this mod whole, as installed, and
its checking pages compare stock with this mod alone.

- **Loading the same save**, twelve times on Kerbin and on the Mun
  ([the records](../../../../../ksp-auto-tests/ground/scatter/limits/stock/the-scatter/loading/), one file per load): the
  height of a measured point of an object above the ground under it comes back 61 mm apart for half of
  those points on Kerbin on stock, and 178 mm with the terrain fix alone; on the Mun, 31 mm and 23 mm.
- **Driving on while the world moves**, a rover on the grass south of the runway of the KSC, one move of
  the world per load, six loads
  ([the records](../../../../../ksp-auto-tests/ground/scatter/limits/stock/the-scatter/driving/), three files per load: before the move, after it, and as far on again):
  on stock, the ground jumps by up to 49.5 mm and the scatter with it, within 0.13 mm; with the terrain fix alone, the ground holds and the scatter jumps against it, every holder at once, by −54 to +19 mm depending on the
  load.

- **Scatter with colliders**, under [Kopernicus](https://github.com/Kopernicus/Kopernicus) 1.12.1-247 with the
  [Stock Scatter Collider Enabler Patch](https://github.com/Poodmund/Stock-Scatter-Collider-Enabler-Patch) 1.0.1, a
  kerbal on a boulder of a desert of Kerbin, the save of
  [the non-regression test under Kopernicus](../../non-regression/kopernicus/scatter-with-colliders.md) under its
  name then, `ref-kerbin-scatter-collider-eva`, loaded six times
  ([the records](../../../../../ksp-auto-tests/ground/scatter/limits/stock/the-scatter/colliders/), one file per load,
  *Record the rocks*; six objects with a collider on the nearest quad, one `boulder` and five `cactus`): where the
  physics engine holds the collider of an object against where the object is drawn, over 36 readings, *up* from
  −71.3 to +59.9 mm on stock (root mean square 36.8 mm, *across* up to 63.9 mm), from −58.6 to +54.5 mm with the
  terrain fix alone (30.4 mm, 49.0 mm). Narrowed a little, not closed: the holder still hangs from the sphere. In
  three of the stock loads, that holder sat exactly on its quad, and its colliders still stood up to 71 mm off their
  objects: what separates them happens below the holder, where each object carries its own position.

Stock scatter has no collider, so on a stock install this is visual only. A mod that gives the scatter
colliders makes it a physical gap, between the rock a craft hits and the rock its pilot sees (the last series above):
what that changes, and when to turn the scatter fix off, is in
[On by default: when to turn it off](../../the-fix.md#on-by-default-when-to-turn-it-off)

## Seen in the game

The jump while you drive, filmed on a cactus in a desert of Kerbin, with this mod and its scatter fix turned off. A rover
stops a metre short of the cactus, 495.8 m from the origin, then creeps on at 0.15 m/s until the origin
moves: slowly, so that the camera, which follows the rover, keeps the scene still. Below, the frame just
before the move and the frame just after it, in turn, cropped around the foot of the cactus and enlarged
three times; inlaid in the corner, *Origin distance* from the window of
[KSP Diag - Floating Origin](https://github.com/lhervier/KSP-Diag-FloatingOrigin), which drops from 500.0 m
to 0.1 m at the move.

![The foot of a cactus, before and after a move of the world, in turn: the cactus sinks into the sand and shifts sideways, while the sand and the rover behind it stay put](../../imgs/limits/stock/the-scatter/cactus-fix-no-scatter.gif)

*Watch the foot of the cactus, where it meets the sand, and its shadow: at each switch, the cactus sinks
into the sand by almost 5 cm and shifts sideways, while the sand around it and the rover behind it do not
move. Nothing else changed between the two frames, a sixth of a second apart: the rover crept on by about
2 cm.*

[KSP Diag - Scatter](https://github.com/lhervier/KSP-Diag-Scatter) recorded the scatter right before and
right after this move: the 148 holders around the rover jumped by −47.2 to −48.1 mm, and the 50 vertices
measured on the 5 cactus of the nearest quad by −44.9 to −46.7 mm against the ground, which moved by
0.3 mm at most
([`cactus-fix-no-scatter-before.log.gz`](../../../../../ksp-auto-tests/ground/scatter/limits/stock/the-scatter/film/cactus-fix-no-scatter-before.log.gz),
[`cactus-fix-no-scatter-after.log.gz`](../../../../../ksp-auto-tests/ground/scatter/limits/stock/the-scatter/film/cactus-fix-no-scatter-after.log.gz)). Each load
draws its own jump, small or large; this take was kept for being one of the largest. How it was filmed is
in [Filming it](#filming-it).

### Filming it

The grass is too small to see a jump of a few centimetres. The film above was taken on a cactus in a desert of Kerbin, with
[`cactus-kerbin.sfs.zip`](../../../../../ksp-auto-tests/ground/scatter/limits/stock/the-scatter/film/cactus-kerbin.sfs.zip): the same rover,
497 m north of a cactus, facing it. The jump to film is the one the terrain fix alone makes, so this mod
is installed with its scatter fix turned off, `enabled = false` in the `Scatter` node in its settings. Diag FloatingOrigin is
installed as well, its window at the bottom of the screen, so that *Origin distance* shows in the film.

It was played through KSP-Util-MCPServer, by a script that is not part of the tests: it loaded the save, drove to a
metre short of the cactus, on the straight line from where the rover starts, 495.8 m from the origin, showed the window
of Diag FloatingOrigin, hid the interface and set the camera; then, take after take, it crept on at 0.15 m/s until the
origin moved, held still for 3 s, recorded the rocks before and after, and loaded the save again for the next take,
while [ScreenToGif](https://www.screentogif.com/) recorded each take.

Creeping matters: the camera follows the rover, and at 1 m/s the whole scene slides by about 3 cm a frame
at 30 frames per second, as much as the scatter jumps.

## The solution: the scatter fix

The scatter fix of this mod, on by default, hangs each holder from its own terrain quad, so that the objects are drawn in
the frame they were built in: [The fix: the scatter](../../the-fix.md). With it, an object of scatter followed comes
back at the same place against its ground within 0.013 mm over twelve loads
([Checking the scatter: loading the same save](../../checking/loading.md)), stays there within 0.030 mm across a move
of the world ([Checking the scatter: driving on while the world moves](../../checking/driving.md)), and within
0.123 mm along a flight ([Checking the scatter: in flight](../../checking/flight.md)).

Parallax's own scatter is not stock scatter, and is checked on its own:
[Checking the scatter: a rock of Parallax](../../checking/parallax-rocks.md).
