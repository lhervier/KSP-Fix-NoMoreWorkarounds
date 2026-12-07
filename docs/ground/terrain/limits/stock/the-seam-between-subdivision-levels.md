# The seam between subdivision levels

Part of [No More Workarounds](../../../../../README.md#ground), [Terrain](../../README.md#limits-and-solutions): one
limit, on stock.

**Status: checked on Earth under Real Solar System and on Kerbin, a stock crack this fix widens, visual only;
BurstPQS closes it on the bodies it builds — this fix does not open the seam, but the crack gets wider.** Where a quad of the highest subdivision level meets a
coarser one, the vertices the two are supposed to share are already apart in stock, by up to two and a
half metres on Earth and a third of a metre on Kerbin, and the crack along the seam can be seen. This
fix corrects the finer side only, and the gap gets wider: for the median of the largest gap of a load,
about 1.9 m instead of 1.3 m on Earth, about 225 mm instead of 157 mm on Kerbin. Visual only, since the
coarser quads have no collider. [BurstPQS](https://github.com/Phantomical/BurstPQS) closes it, on the bodies it
builds (see [BurstPQS closes it](#burstpqs-closes-it)); elsewhere, a fix of its own could, the crack stock leaves as
well as the wider one (see [A possible solution](#a-possible-solution)).

## What goes wrong

The quads of the highest subdivision level cover the ground around the craft, and they are the only
ones this fix corrects (see [Only where a craft can stand](../../the-fix.md#only-where-a-craft-can-stand)).
Further away, the terrain is made of coarser quads, which stock builds and places as it always has.
Where the two meet, the edge of the finer quad is meant to run along the edge of the coarser one (see
[The seam in stock](#the-seam-in-stock)).

It does not quite: the vertices the two quads share are not at the same place, in stock already, and
the terrain has a crack along the seam. This fix places the finer side where the ground is and leaves
the coarser side where stock puts it, so it adds its own correction to that gap.

It stays visual: the quads below the highest level have no collider (see
[Colliders below the highest subdivision level](../../non-regression/stock/colliders-below-the-highest-subdivision-level.md)), so
a craft never stands on that edge. It is seen from the craft, some distance away, never under it (see
[What a player sees](#what-a-player-sees)).

## The seam in stock

Where a quad of the highest level meets a coarser one, the finer quad leaves out every other vertex of
the edge they share, and takes triangles that rest on the vertices both quads share, so that its edge
runs along the same segments as the coarser one. [KSP Diag - Terrain Quads](https://github.com/lhervier/KSP-Diag-TerrainQuads) draws those
triangles, on both sides of the seam; how stock picks them is in
[its page](https://github.com/lhervier/KSP-Diag-TerrainQuads/blob/main/docs/what-it-shows.md#the-seam).

That join holds only as long as the vertices both quads share land on the same point. They do not, even
in stock. Where they do not, the edge of the finer quad runs a little above or below the edge of the
coarser one, and nothing joins the two: the terrain has a step, and a crack along the seam.

![A side view across the edge between a coarser quad and a quad of the highest level: the two lines of terrain do not meet at the edge, leaving a step between them](../../imgs/limits/stock/the-seam-between-subdivision-levels/step.svg)

### Why the shared vertices do not meet

The game places every terrain vertex in two steps, in `PQS.BuildVertexSurfaceRelative`:

```csharp
planetRel = base.transform.TransformPoint(vertRel);
buildQuad.verts[vertexIndex] = buildQuad.transform.InverseTransformPoint(planetRel);
```

The first line takes the vertex from the centre of the body to the world, through the matrix of the
terrain sphere: its result depends on `vertRel` and on that matrix, not on the quad's `Transform`. The
second line expresses that world position relative to the quad's own `Transform`, as rounded. Read
alone, this says that two quads built in the same frame of the sphere put a vertex they share on the
same point. [The measurements](#measured-without-this-fix) say they do not: the vertices are apart at
every load.

Part of the gap comes before those two lines, from `vertRel` itself. Its direction from the centre of
the body is computed in `PQS.BuildQuad`, in float, through the matrix of the quad being built:

```csharp
vbData.globalV = buildQuad.quadMatrix.MultiplyPoint3x4(cacheVerts[vertexIndex]);
vbData.directionFromCenter = vbData.globalV.normalized;
```

The two quads of a seam reach a vertex they share through two different matrices, and the two
directions can differ by the precision of a float, about 6 × 10⁻⁸: some 0.4 m along the ground at the
radius of Earth, some 40 mm at the radius of Kerbin. That is the order of what the measurements give
beside the coarser vertex. Most of the gap is vertical, though, the finer quad above or below the
coarser one: about twice what it is beside on Earth, and several times more on Kerbin. Where that part
comes from has not been traced.

The matrix of the terrain sphere does not stay put either. Its position and rotation are held in float
numbers, far from the origin of the world, and it changes when the origin of the world moves, or when
the sphere turns; two quads built before and after such a change do not round the vertex they share
the same way. That matrix keeps changing, at every load and during a flight, and is never put back
where it was: [KSP Diag - Floating Origin](https://github.com/lhervier/KSP-Diag-FloatingOrigin) records it
([at every load](https://github.com/lhervier/KSP-Diag-FloatingOrigin/blob/main/docs/what-the-measurements-show-loading.md),
[during a flight](https://github.com/lhervier/KSP-Diag-FloatingOrigin/blob/main/docs/what-the-measurements-show-rotating-frame.md)).

### Measured without this fix

The two cases of [the protocol](the-seam-between-subdivision-levels/the-protocol.md), played by its
script, `run-revert.py`, through [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), with
KSP Diag - Terrain Quads; the craft is `Diag3-Rocket`, a small rocket that comes with
[KSP Diag - Floating Origin](https://github.com/lhervier/KSP-Diag-FloatingOrigin/tree/main/craft).
Each table gives the last line of the log of KSP Diag - Terrain Quads after each load, the first load
being the launch itself. A load is worth looking at when the finer quad is above the coarser one at the
largest gap, on land: the script took its two screenshots there, at the size of the window, 1280 × 720,
the game's interface hidden. On Kerbin it stopped at the first such load. On Earth the crack does not
show at every such load, so it went on to the eighth (`--candidates 8`), and the pair shown is the one
where the crack shows best. The logs, what the script printed and every reading are in
[the runs](../../../../../ksp-auto-tests/ground/terrain/README.md#the-seam-between-subdivision-levels).

**→ Full chapter: [The protocol: the seam between subdivision levels](the-seam-between-subdivision-levels/the-protocol.md)**

**On Earth**, Real Solar System 20.1.3.0 as released, with what it requires (Kopernicus 248, Modular
Flight Integrator, KSPTextureLoader, the RSS textures), on KSP 1.12.5 with Harmony, ModuleManager and
KSP Community Fixes 1.41.1; the craft on the launchpad at Cape Canaveral, launched at UT 64,800 s for
daylight, then reverted to launch 78 times: 79 loads. On Earth the highest level is 11, and every load
ended with 60 seams between 49 quads of level 11 and 23 quads of level 10, 480 shared vertices.

Over the 79 loads, the largest gap of a load went from 0.76 m to 2.82 m, and the mean over all shared
vertices from 0.28 m to 2.08 m. At the largest gap, the finer quad was above the coarser one at 24 loads,
and on land at 8 of them, each time by more than 0.5 m. The two screenshots were taken at each of those
8 loads. In metres:

| Load | Gap, mean | Gap, max | Finer quad at the largest gap | Beside | From the craft | Largest gap |
|---:|---:|---:|---|---:|---:|---|
| 11 | 0.41 | 1.18 | 1.04 above | 0.56 | 39.7 km | on land |
| 12 | 0.65 | 1.46 | 1.26 above | 0.74 | 35.9 km | on land |
| 16 | 0.72 | 1.58 | 1.39 above | 0.75 | 38.5 km | on land |
| 19 | 0.62 | 1.42 | 1.24 above | 0.68 | 42.8 km | on land |
| 46 | 0.46 | 1.03 | 0.85 above | 0.60 | 36.0 km | on land |
| 53 | 0.60 | 1.49 | 1.30 above | 0.71 | 39.2 km | on land |
| 67 | 0.35 | 1.03 | 0.84 above | 0.59 | 36.0 km | on land |
| 79 | 0.31 | 0.89 | 0.78 above | 0.43 | 42.6 km | on land |

At load 12, a dark line runs through the foot of the yellow line and along the seam; at loads 11, 16
and 19 it shows as a dashed line, at loads 46, 53 and 67 as a dotted one, and at load 79 it can barely
be seen. The step is not what decides: load 16 had the largest one, 1.39 m. An earlier session of 17
loads, which stopped at the first load worth looking at, showed no crack that could be seen on its
screenshot.

<details>
<summary>The 79 loads</summary>

| Load | Gap, mean | Gap, max | Finer quad at the largest gap | Beside | From the craft | Largest gap |
|---:|---:|---:|---|---:|---:|---|
| 1 | 0.50 | 1.28 | 1.12 above | 0.61 | 36.7 km | under the sea |
| 2 | 0.52 | 1.46 | 1.27 above | 0.71 | 38.8 km | under the sea |
| 3 | 0.57 | 1.34 | 1.17 below | 0.65 | 40.3 km | under the sea |
| 4 | 0.37 | 1.00 | 0.87 above | 0.49 | 37.7 km | under the sea |
| 5 | 0.39 | 1.07 | 0.93 below | 0.52 | 40.3 km | on land |
| 6 | 0.32 | 1.03 | 0.82 below | 0.63 | 35.5 km | on land |
| 7 | 1.03 | 1.83 | 1.61 below | 0.87 | 38.4 km | on land |
| 8 | 1.09 | 1.74 | 1.53 below | 0.83 | 40.2 km | on land |
| 9 | 1.91 | 2.66 | 2.33 below | 1.29 | 38.8 km | under the sea |
| 10 | 0.32 | 0.97 | 0.84 above | 0.47 | 33.1 km | under the sea |
| 11 | 0.41 | 1.18 | 1.04 above | 0.56 | 39.7 km | on land |
| 12 | 0.65 | 1.46 | 1.26 above | 0.74 | 35.9 km | on land |
| 13 | 1.24 | 2.00 | 1.75 below | 0.97 | 39.5 km | under the sea |
| 14 | 0.36 | 1.12 | 0.98 below | 0.54 | 37.9 km | on land |
| 15 | 0.41 | 1.08 | 0.91 below | 0.59 | 38.4 km | on land |
| 16 | 0.72 | 1.58 | 1.39 above | 0.75 | 38.5 km | on land |
| 17 | 0.41 | 1.27 | 1.05 below | 0.72 | 43.0 km | on land |
| 18 | 0.37 | 1.07 | 0.88 above | 0.62 | 41.5 km | under the sea |
| 19 | 0.62 | 1.42 | 1.24 above | 0.68 | 42.8 km | on land |
| 20 | 0.32 | 0.99 | 0.83 above | 0.54 | 41.5 km | under the sea |
| 21 | 0.30 | 0.86 | 0.75 below | 0.42 | 43.0 km | under the sea |
| 22 | 0.32 | 1.23 | 1.07 above | 0.60 | 40.0 km | under the sea |
| 23 | 0.33 | 1.02 | 0.87 below | 0.54 | 40.2 km | on land |
| 24 | 0.33 | 0.98 | 0.78 below | 0.60 | 38.8 km | on land |
| 25 | 0.42 | 1.26 | 1.06 below | 0.68 | 39.2 km | under the sea |
| 26 | 1.26 | 2.07 | 1.82 below | 0.99 | 43.3 km | on land |
| 27 | 0.35 | 1.04 | 0.87 above | 0.56 | 38.8 km | under the sea |
| 28 | 0.41 | 1.07 | 0.88 above | 0.61 | 35.3 km | under the sea |
| 29 | 0.54 | 1.30 | 1.13 below | 0.66 | 35.8 km | under the sea |
| 30 | 0.38 | 1.14 | 0.93 above | 0.67 | 37.4 km | under the sea |
| 31 | 1.11 | 1.90 | 1.67 below | 0.91 | 40.1 km | on land |
| 32 | 0.46 | 1.11 | 0.97 below | 0.53 | 40.9 km | on land |
| 33 | 1.63 | 2.48 | 2.17 below | 1.19 | 37.2 km | on land |
| 34 | 0.70 | 1.53 | 1.29 below | 0.81 | 37.2 km | under the sea |
| 35 | 0.57 | 1.38 | 1.19 below | 0.69 | 35.1 km | under the sea |
| 36 | 1.22 | 1.88 | 1.66 below | 0.89 | 35.9 km | under the sea |
| 37 | 1.12 | 1.93 | 1.65 below | 1.00 | 35.3 km | under the sea |
| 38 | 1.72 | 2.68 | 2.36 below | 1.28 | 40.3 km | under the sea |
| 39 | 0.34 | 0.96 | 0.81 below | 0.51 | 39.7 km | under the sea |
| 40 | 0.69 | 1.40 | 1.23 below | 0.68 | 38.1 km | under the sea |
| 41 | 0.40 | 1.21 | 1.04 above | 0.62 | 32.7 km | under the sea |
| 42 | 0.34 | 0.91 | 0.74 below | 0.53 | 34.3 km | under the sea |
| 43 | 0.52 | 1.35 | 1.18 below | 0.64 | 34.8 km | under the sea |
| 44 | 0.38 | 1.07 | 0.93 below | 0.52 | 38.0 km | under the sea |
| 45 | 0.72 | 1.64 | 1.44 below | 0.80 | 39.7 km | under the sea |
| 46 | 0.46 | 1.03 | 0.85 above | 0.60 | 36.0 km | on land |
| 47 | 0.28 | 0.81 | 0.62 below | 0.52 | 41.5 km | on land |
| 48 | 0.54 | 1.25 | 1.01 below | 0.73 | 38.8 km | on land |
| 49 | 0.49 | 1.14 | 1.00 below | 0.54 | 39.7 km | on land |
| 50 | 0.41 | 1.21 | 1.03 below | 0.63 | 38.8 km | under the sea |
| 51 | 0.57 | 1.32 | 1.11 above | 0.72 | 35.2 km | under the sea |
| 52 | 0.34 | 0.92 | 0.71 above | 0.58 | 33.2 km | under the sea |
| 53 | 0.60 | 1.49 | 1.30 above | 0.71 | 39.2 km | on land |
| 54 | 1.50 | 2.12 | 1.83 below | 1.06 | 35.7 km | under the sea |
| 55 | 0.74 | 1.60 | 1.34 below | 0.86 | 38.8 km | on land |
| 56 | 1.52 | 2.25 | 1.95 below | 1.13 | 34.6 km | under the sea |
| 57 | 0.87 | 1.67 | 1.46 below | 0.82 | 37.2 km | under the sea |
| 58 | 1.78 | 2.53 | 2.22 below | 1.20 | 35.5 km | on land |
| 59 | 0.52 | 1.29 | 1.07 below | 0.72 | 38.7 km | on land |
| 60 | 0.77 | 1.43 | 1.25 below | 0.69 | 40.1 km | on land |
| 61 | 0.82 | 1.58 | 1.37 above | 0.79 | 33.8 km | under the sea |
| 62 | 0.64 | 1.38 | 1.21 below | 0.66 | 36.7 km | under the sea |
| 63 | 2.08 | 2.82 | 2.47 below | 1.37 | 38.6 km | under the sea |
| 64 | 0.33 | 0.88 | 0.72 above | 0.51 | 37.5 km | under the sea |
| 65 | 0.29 | 0.76 | 0.66 below | 0.37 | 37.6 km | under the sea |
| 66 | 0.53 | 1.37 | 1.14 below | 0.76 | 37.3 km | under the sea |
| 67 | 0.35 | 1.03 | 0.84 above | 0.59 | 36.0 km | on land |
| 68 | 0.57 | 1.21 | 1.05 below | 0.61 | 37.7 km | under the sea |
| 69 | 0.36 | 1.01 | 0.86 below | 0.52 | 39.0 km | under the sea |
| 70 | 1.66 | 2.57 | 2.26 below | 1.22 | 40.9 km | under the sea |
| 71 | 0.58 | 1.43 | 1.23 below | 0.74 | 38.9 km | under the sea |
| 72 | 0.42 | 1.23 | 1.08 below | 0.59 | 34.5 km | on land |
| 73 | 0.98 | 1.68 | 1.47 below | 0.81 | 37.7 km | under the sea |
| 74 | 0.80 | 1.52 | 1.25 below | 0.85 | 32.5 km | on land |
| 75 | 0.28 | 0.90 | 0.75 below | 0.50 | 41.2 km | under the sea |
| 76 | 0.29 | 0.98 | 0.74 below | 0.63 | 39.2 km | on land |
| 77 | 0.36 | 1.14 | 0.99 above | 0.56 | 35.4 km | under the sea |
| 78 | 0.35 | 1.02 | 0.89 below | 0.49 | 42.7 km | under the sea |
| 79 | 0.31 | 0.89 | 0.78 above | 0.43 | 42.6 km | on land |

</details>

**Load 12, the finer quad 1.26 m above**, the camera 37.0 km from the craft:

![Without this fix, on Earth, load 12: grassland under a blue sky, the yellow line standing in the middle, a thin dark line running from its foot down to the right](../../imgs/limits/stock/the-seam-between-subdivision-levels/earth-stock-largest-gap.jpg)

![The same place, the same camera, with the triangles: a red area on the left, a green band on the right, meeting along the dark line](../../imgs/limits/stock/the-seam-between-subdivision-levels/earth-stock-seams.jpg)

*Without this fix, on Real Solar System as released: the craft on the launchpad at Cape Canaveral, load
12, the camera beyond the seam and looking back towards the craft; KSP Diag - Terrain Quads drawing the
yellow line only, then the triangles of the coarser quad in red and of the finer one in green.*

**On Kerbin**, stock KSP 1.12.5 with Harmony, ModuleManager and KSP Community Fixes 1.41.1; the craft on
the launchpad at the Space Center, launched at UT 3,600 s for daylight, reverted to launch until a step
of at least 50 mm. On Kerbin the highest level is 10, and every load ended with 56 seams between 44
quads of level 10 and 20 quads of level 9, 448 shared vertices. In millimetres:

| Load | Gap, mean | Gap, max | Finer quad at the largest gap | Beside | From the craft | Largest gap |
|---:|---:|---:|---|---:|---:|---|
| 1 | 45.5 | 117.7 | 115.6 below | 22.3 | 6.7 km | under the sea |
| 2 | 62.6 | 141.2 | 134.6 below | 42.7 | 6.7 km | under the sea |
| 3 | 151.3 | 237.0 | 237.0 below | 1.3 | 8.1 km | on land |
| 4 | 224.5 | 312.1 | 310.2 below | 33.9 | 7.1 km | under the sea |
| 5 | 71.1 | 156.5 | 156.0 below | 11.4 | 6.6 km | on land |
| 6 | 67.9 | 168.6 | 167.2 below | 21.1 | 6.3 km | on land |
| 7 | 64.2 | 140.0 | 131.2 above | 48.9 | 8.1 km | on land |

**Load 7, the finer quad 131 mm above**, the camera 8.4 km from the craft:

![Without this fix, on Kerbin, load 7: green hills, the yellow line standing in the middle](../../imgs/limits/stock/the-seam-between-subdivision-levels/kerbin-stock-largest-gap.jpg)

![The same place, the same camera, with the triangles: a green band on the left, a red one on the right, meeting at the foot of the line](../../imgs/limits/stock/the-seam-between-subdivision-levels/kerbin-stock-seams.jpg)

*Without this fix, on stock KSP: the craft on the launchpad at the Space Center, load 7, the same way.*

**The seam is open.** On Earth, over seventy-nine loads, the largest gap of a load went from 0.76 m to
2.82 m, and the mean over all shared vertices from 0.28 m to 2.08 m. On Kerbin, over seven loads, the
largest gap went from 118 mm to 312 mm, and the mean from 46 mm to 225 mm: much smaller, as the
precision of a float is finer on a smaller body, but there as well. The gap changes from one load to the
next, and so does its direction: at the largest gap, the finer quad was above the coarser one in 24
loads of 79 on Earth, and in one of seven on Kerbin.

**It can be seen, but it takes looking for.** On Kerbin, the first load where the finer quad was above,
on land, showed a straight dark line through the foot of the yellow line. On Earth, it took more: of
the eight such loads among 79, one showed a clear dark line, six a dashed or dotted one, and one barely
anything. In both cases, the screenshot taken right after, with the triangles drawn, puts the line on
the edge between the coarser quad and the finer one.

**Where to look from.** The seam is looked at from beyond it, the camera on the side of the coarser
quad, at loads where the finer quad was above at the largest gap — 131 mm above on Kerbin, 0.78 m to
1.39 m on Earth — the camera some 50 m beyond the foot of the yellow line and 20 m above it. Which side
is higher is only a hint: how close the camera stands, and how the seam runs across the view, matter at
least as much. A crack can also show elsewhere along the seam than at the largest gap: the log only
describes that one vertex.

## What this fix changes

This fix places each vertex of the highest level from double-precision values, without going through
the matrix of the sphere (see [Doing the arithmetic in double](../../the-fix.md#doing-the-arithmetic-in-double)).
Its coarser neighbour is left to stock: the vertices it shares with the corrected quad are still where
the matrix of the sphere puts them.

Part of the stock rounding is common to every quad of the body: it comes from the rotation and the
position of the sphere, held in float, which are what change at every load (see
[A frame that moves: the floating origin](../../../how-ksp-builds-the-ground/README.md#a-frame-that-moves-the-floating-origin)). Between two
stock quads built in the same frame, that part cancels out; between a corrected quad and a stock one,
it does not, and it adds to whatever gap stock already leaves.

The coarser quads cannot be corrected the same way: they hang from the terrain sphere, whose origin is
the centre of the body, and Unity would store any precise position given to them as a 600 km float
again (see [Only where a craft can stand](../../the-fix.md#only-where-a-craft-can-stand)).

How much wider the seam gets is measured in [The seam with this fix](#the-seam-with-this-fix).

## The seam with this fix

The same measurement as without this fix, with this fix installed: the two cases of
[the protocol](the-seam-between-subdivision-levels/the-protocol.md), played by its script,
`run-revert.py`, through [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), in the installs of
[Measured without this fix](#measured-without-this-fix), this fix added; the craft is `Diag3-Rocket`. The
script reverts to launch until the first load where the finer quad is above the coarser one at the
largest gap, on land, with a step of at least 0.5 m on Earth and 50 mm on Kerbin, and takes two
screenshots there, at the size of the window, 1280 × 720, the camera some 50 m beyond the foot of the
yellow line and 20 m above it, looking back towards the craft: the yellow line only, then everything.
The last line of the log of KSP Diag - Terrain Quads after each load, the first load being the launch
itself. The logs, what the script printed and every reading are in
[the runs](../../../../../ksp-auto-tests/ground/terrain/README.md#the-seam-between-subdivision-levels).

**On Earth**, Real Solar System 20.1.3.0 as released, launched at UT 64,800 s for daylight. Every load
ended with 60 seams between 49 quads of level 11 and 23 quads of level 10, 480 shared vertices. In
metres:

| Load | Gap, mean | Gap, max | Finer quad at the largest gap | Beside | From the craft | Largest gap |
|---:|---:|---:|---|---:|---:|---|
| 1 | 0.89 | 1.87 | 1.52 above | 1.09 | 36.7 km | under the sea |
| 2 | 2.68 | 3.92 | 3.43 below | 1.89 | 41.0 km | on land |
| 3 | 1.13 | 2.30 | 1.98 below | 1.16 | 34.4 km | under the sea |
| 4 | 0.81 | 1.91 | 1.61 below | 1.04 | 34.6 km | under the sea |
| 5 | 0.61 | 1.57 | 1.41 above | 0.68 | 38.8 km | under the sea |
| 6 | 0.89 | 1.95 | 1.74 above | 0.89 | 36.0 km | under the sea |
| 7 | 0.81 | 1.88 | 1.60 below | 0.99 | 34.6 km | under the sea |
| 8 | 1.60 | 2.63 | 2.28 below | 1.32 | 37.3 km | under the sea |
| 9 | 0.65 | 1.65 | 1.51 above | 0.67 | 32.3 km | on land |

**Load 9, the finer quad 1.51 m above**, the camera 33.3 km from the craft:

![With this fix, on Earth, load 9: grassland under a blue sky, the yellow line standing in the middle](../../imgs/limits/stock/the-seam-between-subdivision-levels/earth-fix-largest-gap.jpg)

![The same place, the same camera, with the triangles of the two quads drawn](../../imgs/limits/stock/the-seam-between-subdivision-levels/earth-fix-seams.jpg)

*With this fix, on Real Solar System as released: the craft on the launchpad at Cape Canaveral, load 9,
the camera beyond the seam and looking back towards the craft; KSP Diag - Terrain Quads drawing the yellow
line only, then the triangles of the coarser quad in red and of the finer one in green.*

**On Kerbin**, stock KSP, launched at UT 3,600 s for daylight. Every load ended with 56 seams between
44 quads of level 10 and 20 quads of level 9, 448 shared vertices. In millimetres:

| Load | Gap, mean | Gap, max | Finer quad at the largest gap | Beside | From the craft | Largest gap |
|---:|---:|---:|---|---:|---:|---|
| 1 | 80.9 | 202.7 | 150.5 below | 135.8 | 6.5 km | under the sea |
| 2 | 261.8 | 393.5 | 392.0 below | 34.7 | 6.6 km | on land |
| 3 | 52.5 | 189.0 | 179.1 below | 60.4 | 7.9 km | on land |
| 4 | 124.5 | 233.9 | 222.9 below | 71.0 | 7.5 km | under the sea |
| 5 | 65.4 | 165.5 | 160.4 below | 40.8 | 7.2 km | under the sea |
| 6 | 290.7 | 395.1 | 388.1 below | 74.2 | 7.8 km | under the sea |
| 7 | 51.6 | 161.0 | 142.7 below | 74.5 | 8.3 km | under the sea |
| 8 | 121.2 | 219.8 | 216.1 below | 40.2 | 6.1 km | on land |
| 9 | 211.2 | 318.2 | 300.6 below | 104.3 | 7.7 km | under the sea |
| 10 | 114.4 | 229.2 | 193.0 above | 123.8 | 8.1 km | on land |

**Load 10, the finer quad 193 mm above**, the camera 8.4 km from the craft:

![With this fix, on Kerbin, load 10: a beach between the sea and green hills, the yellow line standing in the middle](../../imgs/limits/stock/the-seam-between-subdivision-levels/kerbin-fix-largest-gap.jpg)

![The same place, the same camera, with the triangles of the two quads drawn](../../imgs/limits/stock/the-seam-between-subdivision-levels/kerbin-fix-seams.jpg)

*With this fix, on stock KSP: the craft on the launchpad at the Space Center, load 10, the same way.*

Next to the same measurements without this fix ([Measured without this fix](#measured-without-this-fix)):

| | Loads | Gap, max | Median of the gap max | Gap, mean | Finer quad above |
|---|---:|---|---:|---|---:|
| Earth, without this fix | 79 | 0.76 to 2.82 m | about 1.3 m | 0.28 to 2.08 m | 24 of 79 |
| Earth, with this fix | 9 | 1.57 to 3.92 m | about 1.9 m | 0.61 to 2.68 m | 4 of 9 |
| Kerbin, without this fix | 7 | 118 to 312 mm | about 157 mm | 46 to 225 mm | 1 of 7 |
| Kerbin, with this fix | 10 | 161 to 395 mm | about 225 mm | 52 to 291 mm | 1 of 10 |

The ranges overlap: a load with this fix can leave a smaller gap than a load without it, but on the
whole the seam is wider, on both bodies. Where the finer quad was above, on land, the screenshot shows
a crack at the foot of the yellow line: on Earth without this fix, clearly at one load of the eight such
loads among 79, for a step of 1.26 m, and less clearly at the others; with it, clearly at the first such
load, for 1.51 m; on Kerbin, clearly at the first such load both times, for 131 and 193 mm.

## What a player sees

The seam runs along the edge of the zone of the highest level, which follows the active craft: it is
always some distance away from the camera, never under the craft. In the loads above, the largest gap
stood 32 to 43 km from the craft on Earth, 6 to 8 km on Kerbin. Seen from the craft, a gap of a metre or two
that far away is a fraction of a pixel.

The camera can be brought close to the seam, though: pulled back from the craft far enough to stand
just beyond it, and turned back towards the craft. From there, the gap shows as a thin dark line along
the seam, where the terrain is open and what lies behind it shows through; best when the finer quad,
the one further from the camera, is the higher. In stock, the two screenshots of load 12 in
[Measured without this fix](#measured-without-this-fix) show it, the camera 37.0 km from the craft.

It takes looking for: without this fix, of the eight loads among 79 where the finer quad was above, on
land, the crack showed clearly at that one only, for a step of 1.26 m, and as a dashed or dotted line at
most others;
with this fix, wider, it shows more readily (see [The seam with this fix](#the-seam-with-this-fix)).

## BurstPQS closes it

[BurstPQS](https://github.com/Phantomical/BurstPQS) builds the terrain in place of stock, and works out the
direction of every vertex from the centre of the body in double precision, where stock does it in float (see
[Why the shared vertices do not meet](#why-the-shared-vertices-do-not-meet)): a vertex two quads share gets the
same direction and the same height on both sides, and the seam closes, at every level. On Kerbin, with
BurstPQS 1.0.30, the protocol of this page found no step of 50 mm or more between two subdivision levels in 300
reverts, the largest 1.0 mm (see [BurstPQS: the campaigns](../burst-pqs/the-campaigns.md#the-ground)), where
stock leaves a median of 157 mm. With this fix, nothing changes there: its terrain fix steps back by itself on
the bodies BurstPQS builds.

On the bodies BurstPQS leaves to stock, the seam stays, and this fix widens it as above: with Real Solar System
20.2.0.0, the Earth (see [BurstPQS: the bodies it leaves to stock](../burst-pqs/the-bodies-it-leaves-to-stock.md)).
Not measured on the Moon or Mars, which BurstPQS builds with that release.

## A possible solution

Not written, not tried: ideas to close the seam on the bodies BurstPQS leaves to stock, or without BurstPQS. They are read in the code of the
game, of KSP Community Fixes, of Kopernicus and of Parallax; what reading cannot tell is listed with
each. Three ways were looked at. The third one, moving the vertices of the coarser quad, is the one this
page leans to, and comes first; the two others leave every vertex where it is and change the triangles
instead.

### Move the vertices of the coarser quad

The corrected quad is left exactly as this fix builds it, collider included. Along each seam, the
vertices the coarser quad shares with it are moved onto the corrected ones, each expressed in the frame
of the coarser quad:

```csharp
coarseVertex = coarse.transform.InverseTransformPoint(corrected.transform.TransformPoint(correctedVertex));
```

Only the edge moves. The rest of the coarser quad stays where stock puts it, so its first row of cells
leans by the size of the step over the width of a cell: a metre or two over several hundred metres on
Earth. The step becomes a slope nobody can see, and the crack along the seam closes.

**Why the coarser side.** Below the highest level, a quad has no collider where the offset of the
colliders is 0 (see [Colliders below the highest subdivision level](../../non-regression/stock/colliders-below-the-highest-subdivision-level.md)):
moving its vertices changes what is drawn, and nothing a craft can touch. The corrected quad, on the
other side, is the one a craft stands on: its vertices and its collider are never touched.

**Precision.** The vertices of a quad are stored relative to the quad's own position, a few kilometres at
most, where a float is precise to a fraction of a millimetre: the two edges meet to that precision,
without the rounding of a position hundreds of kilometres from the origin of the world.

**Nothing changes size.** The mesh keeps its 225 vertices and stock's lists of triangles: none of the
writes listed in [Who writes the mesh of a quad](#who-writes-the-mesh-of-a-quad) fails. The vertices of a
quad are only written when it is built (`PQS.BuildQuad`); after a move, they are given
back to the mesh, and its bounds recomputed.

**When to move them again.** A moved vertex stays right only as long as nothing around it changes:

- when the coarser quad is built again, stock gives it its own vertices back;
- when the corrected quad is built again, its correction changes;
- when the zone of the highest level moves, a side that is no longer a seam has to get its stock
  vertices back, or it opens a crack with its new neighbour: the stock vertices have to be kept;
- at every floating origin shift, the coarser quad follows the new rounding of the matrix of the sphere,
  while the corrected quad keeps its own (`PQ.PreciseUpdateSubQuadsPosition`, which this fix patches
  already): the step changes, and KSP Diag - Terrain Quads shows it changing at every
  shift.

The simplest answer to all four is not to follow each event, but to reconcile: a few times a second,
and right after every shift, find the seams the way KSP Diag - Terrain Quads does, move
the shared vertices, give their stock vertices back to the sides that are no longer seams, and hand the
changed vertices to the meshes. A few dozen quads are concerned; at worst, a crack shows for one frame
after a shift.

**The corners.** A corner of the coarser quad is also the corner of the coarser quads around it, some of
which only touch it there, at the corners of the zone. Moving that vertex alone would open a crack between
two stock quads: every quad that holds the point has to move with it. Where the zone turns inwards, the
two corrected quads that meet the coarser one at a corner do not put that corner at quite the same place,
but only by millimetres: either will do.

**One fix more.** This would be a fix of its own, as [the scatter fix](../../../scatter/the-fix.md)
is for the rocks. It closes the seam whatever its size, so it would close the crack stock already leaves
as well as the wider one this fix leaves, and it reads nothing this fix does not already rely on.

**To check, if this solution is taken:**

- that the coarser quads have no collider on the bodies it is meant for, Earth under Real Solar System
  first (the offset of the colliders is read as 0 on every stock body, not yet on Earth);
- the edge normals: stock computes them from the vertices of both neighbours (`PQS.UpdateEdgeNormals`),
  after a neighbour changes level, and a moved edge could shade a little differently from the rest;
- that no mod reads the vertices of a coarser quad for anything else: Parallax copies the meshes of the
  quads near the camera only, and the coarser ones are far from it;
- with KSP Diag - Terrain Quads: the gaps down to a fraction of a millimetre, and staying
  there across a floating origin shift, a move of the zone, and the reverts of a craft on the launchpad.

### Leave the vertices, change what the edge triangles rest on

Moving the vertices of the corrected quad along the edge, to where stock would put them, would close the
step, but those vertices are also the ones of its collider, which would get the stock rounding back.
The idea goes the other way: the vertices of the corrected quad are never touched, and only the
triangles along a marked side — the ones stock rebuilds already — rest on the vertices of the coarser
neighbour instead of its own.

A triangle can only point to vertices of its own mesh, and the neighbour is another object, with its
own mesh and its own `Transform`. So the edge vertices of the neighbour have to be copied into the
corrected quad, expressed in its own frame, and the edge triangles point to the copies. Two places can
hold them:

- **A. The quad's own mesh**, as extra vertices after its 225. The lists of triangles can stay shared
  and precomputed, like stock's sixteen, if each copy has a fixed index.
- **B. A small mesh of its own**, one per marked side: a strip of triangles from the second row of
  vertices of the corrected quad to the copies, the first row of the quad being left out by lists of
  triangles of this fix. The quad's mesh keeps its 225 vertices, but each marked side adds an object,
  drawn with the quad's material, that Parallax would not know about where it replaces the meshes and
  materials of the quads near the camera.

A is the cleaner of the two, and the one this chapter looks at. Either way, the step does not vanish,
it is spread out: the first row of cells goes from the corrected vertices, a cell in, to the copies on
the edge — a slope over a fourteenth of the quad's width, in place of a step.

### Who writes the mesh of a quad

Unity refuses any array of vertex data whose size is not the vertex count of the mesh, and the mesh of a
quad is written with arrays of 225:

| When | Who | Writes |
|---|---|---|
| building the quad | `PQS.BuildQuad`, and what it calls through `Mod_OnMeshBuild` | `vertices`, `triangles`, `normals`, `tangents`, `colors`, `uv` to `uv4` |
| at the end of the build | `PQSMod_QuadMeshColliders.OnQuadBuilt` | the collider: `sharedMesh = quad.mesh`, with 225 vertices and every triangle |
| when a neighbour changes level | `PQ.UpdateVisibility` | `triangles` only, then it queues the quad for its normals |
| right after | `PQS.UpdateEdgeNormals` | `normals`, then `tangents` through `PQS.BuildTangents` |
| in that same call, with KSP Community Fixes | its prefix on `PQS.BuildTangents` | reads `normals`, writes `tangents` |

Kopernicus and Parallax never write the mesh of a quad; Parallax copies it, for the quads near the
camera only.

So the mesh cannot stay larger than 225 vertices: every one of these writes would fail, and a rebuild
too, since `mesh.vertices` cannot shrink below the vertices its triangles point to. But the writes
always come in the same order, and the copies are only needed in between:

- **after `UpdateEdgeNormals`**, grow the mesh: append the copies, extend every vertex array (a copy
  takes the normal, colour, UVs and tangent of the edge vertex it stands for), and set the triangles of
  this fix;
- **before `UpdateEdgeNormals` and before `BuildQuad`**, shrink it back, stock triangles first, then the
  225 vertices and their arrays, so that stock and KSP Community Fixes find the mesh they expect;
- `UpdateVisibility` needs neither: triangles that point below 225 are valid on a larger mesh.

The mesh is rewritten when a neighbour changes level, which is rare next to the building of quads, not
at every frame. What else it takes:

- **Finding the neighbour's vertices.** Two neighbours can belong to two faces of the cube the sphere is
  built from, with grids turned relative to each other; stock matches them already for its edge normals
  (`PQ.GetEdge`, `PQ.GetEdgeQuads`).
- **Keeping the copies fresh.** On a floating origin shift, the coarser neighbour is rounded again by the
  new matrix of the sphere, and the copies have to follow, from `PQ.PreciseUpdateSubQuadsPosition`,
  which this fix patches already.
- **A larger fix.** Four more patches, the matching of edges and the refresh: this fix would grow well
  beyond what it is today.

### The collider

The collider is given the mesh once, at the end of the build, when it has its 225 vertices and every
triangle, and those vertices are never moved. Whether it stays fully corrected then depends on one thing
the code of the game cannot show: that Unity does not rebuild a `MeshCollider` when its mesh changes
without being assigned again. If it holds, only the drawn surface differs from the collider, along the
first row of cells of a marked side. If it does not, the collider takes the edge triangles, and the stock
rounding along that row.

Either way, it should not matter to a landed craft. A landed craft only gets physics within 200 m of the
active craft: it is loaded at 2 250 m, but held in place without physics ("packed") until 200 m
(`VesselRanges` in `Physics.cfg`). The highest level reaches much further. A quad is built at that level
when its distance to the active craft, counted along the ground and multiplied by 1.3
(`PQ.UpdateTargetRelativity`), plus the height of the craft above the ground, falls below the threshold
given in [Only where a craft can stand](../../the-fix.md#only-where-a-craft-can-stand):
at ground level, the zone reaches about 4.8 km around the craft on the Mun and 7.2 km on Kerbin. It
follows the active craft, so a landed craft that gets physics is always well inside it.

The exception is a craft that lands while another one is active. In flight, a craft gets physics from
2 000 m and keeps it up to 25 000 m, so a dropped stage, or a capsule under parachutes while the player
flies something else, can touch down on a quad at the edge of the zone:

- with the collider left corrected, it rests on the corrected ground, and only looks a little above or
  below the drawn one until the zone comes over it;
- with a collider that took the edge triangles, it rests on the stock rounding, as it does in stock,
  and is saved there; the next time the player comes close, the ground under it is corrected, and it
  moves once by that rounding, as in [Existing saves](../../../../common/existing-saves.md): a few centimetres on Kerbin,
  up to about two metres on Earth under Real Solar System.

Beyond the zone, stock gives such a craft no terrain collider at all.

### The corners of the zone

Where the corrected zone turns inwards, a coarser quad meets two corrected quads of the same level, and
their common corner cannot be at the stock position and at the corrected one at once. A small crack,
one cell long, would stay there, in place of a step along the whole edge.

### To check, if this solution is taken

- First, since it costs almost nothing and decides between A and moving the vertices: that changing the
  mesh of a quad leaves its collider as it is — a raycast onto the quad, before and after.
- That no mod beyond those read here writes the mesh of a quad at other times.
- The reach of the zone on the smallest stock body, Gilly, and on the bodies of a planet pack; with the
  lower terrain presets, since the thresholds come from the player's terrain settings.
- A craft landing near the edge of the zone while another one is active.
- The cracks at the corners of the zone, and the cost of rewriting the mesh.

## Parallax

Parallax draws the terrain with shaders of its own, on the meshes stock builds. Read in its source, it
should neither create the step nor hide it. Its tessellation computes the factor of each triangle edge
from the two ends of that edge, which only avoids cracks where both sides share those ends, and it stops
a short distance from the camera. Its displacement samples a texture in world coordinates: two vertices
on the same point move the same way, two vertices apart stay apart. Not measured.
