# The seam between subdivision levels

Part of [No More Workarounds](../../../../../README.md#ground), [Terrain](../../README.md#limits-and-solutions): one
limit, on stock.

**Status: checked on Kerbin and on Earth under Real Solar System, a stock crack this fix widens, visual only;
BurstPQS closes it on the bodies it builds — this fix does not open the seam, but the crack gets wider.** Where a
quad of the highest subdivision level meets a coarser one, the vertices the two are supposed to share are already
apart in stock, by up to 0.3 m on Kerbin and 2 m on Earth on average along the seam, and the crack along the seam can
be seen. This fix corrects the finer side only, and the gap gets wider: the mean gap of a load, over 40 loads, has a
median of 148 mm instead of 67 mm on Kerbin, 0.85 m instead of 0.52 m on Earth. On Earth, a step of some 5.7 m at the
coast, which this fix does not change, is the largest gap at nearly every load. Visual only, since the coarser quads
have no collider. [BurstPQS](https://github.com/Phantomical/BurstPQS) closes it, on the bodies it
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
coarser one: several times more than beside, on Kerbin. Where that part comes from has not been traced.

The matrix of the terrain sphere does not stay put either. Its position and rotation are held in float
numbers, far from the origin of the world, and it changes when the origin of the world moves, or when
the sphere turns; two quads built before and after such a change do not round the vertex they share
the same way. That matrix keeps changing, at every load and during a flight, and is never put back
where it was: [KSP Diag - Floating Origin](https://github.com/lhervier/KSP-Diag-FloatingOrigin) records it
([at every load](https://github.com/lhervier/KSP-Diag-FloatingOrigin/blob/main/docs/what-the-measurements-show-loading.md),
[during a flight](https://github.com/lhervier/KSP-Diag-FloatingOrigin/blob/main/docs/what-the-measurements-show-rotating-frame.md)).

### Measured without this fix

[The protocol](the-seam-between-subdivision-levels/the-protocol.md), played by its scripts through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), with KSP Diag - Terrain Quads: the craft
`Diag3-Rocket`, a small rocket that comes with
[KSP Diag - Floating Origin](https://github.com/lhervier/KSP-Diag-FloatingOrigin/tree/main/craft), launched onto the
launchpad, then reverted to launch: 40 loads, the launch being the first. At each load, the script waits for the
window of KSP Diag - Terrain Quads to stop changing and keeps what it shows. A load is worth looking at when, at the
largest gap, the finer quad is above the coarser one, on land, by at least 50 mm on Kerbin and 0.5 m on Earth: at
the first four such loads, the script takes two screenshots, at the size of the window, 1280 × 720, the game's
interface hidden; the pair shown first is the one with the largest step, the others are folded under it. The raw
logs and the `KSP.log` of each session are in
[the runs](../../../../../ksp-auto-tests/ground/terrain/README.md#the-seam-between-subdivision-levels); how to play
them again, in [Played by a script](the-seam-between-subdivision-levels/the-protocol.md#played-by-a-script).

**→ Full chapter: [The protocol: the seam between subdivision levels](the-seam-between-subdivision-levels/the-protocol.md)**

**On Kerbin**, stock KSP 1.12.5 with Harmony, ModuleManager and KSP Community Fixes 1.41.1; the craft on the
launchpad at the Space Center, launched at UT 3,600 s for daylight. The highest level is 10. Over the 40 loads, in
millimetres:

| Loads | Gap, max | Median of the gap max | Gap, mean | Median of the gap mean | Finer quad above | Worth looking at |
|---|---|---|---|---|---|---|
| 40 | 87.9 to 303.4 mm | 145.0 mm | 34.3 to 223.0 mm | 66.8 mm | 14 of 40 | 3 of 40 |

| Seams | Finer quads | Coarser quads | Shared vertices | Levels |
|---|---|---|---|---|
| 56 | 44 | 20 | 448 | 10 against 9 |

The loads worth looking at, in millimetres:

| Load | Gap, mean | Gap, max | Finer quad at the largest gap | Beside | From the craft | Largest gap |
|---|---|---|---|---|---|---|
| 22 | 46.5 | 121.7 | 121.6 above | 3.4 | 6.8 km | on land |
| 28 | 36.6 | 101.0 | 97.9 above | 24.7 | 8.0 km | on land |
| 39 | 34.6 | 87.9 | 87.6 above | 6.5 | 6.3 km | on land |

**Load 22, the finer quad 121.6 mm above**, the camera 7.1 km from the craft:

![Kerbin, without this fix, load 22: the yellow line of the largest gap](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-stock-load22-largest-gap.jpg)

![Kerbin, without this fix, load 22: the seams drawn too](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-stock-load22-seams.jpg)

*Without this fix, on stock KSP: the craft on the launchpad at the Space Center, load 22, the camera beyond the seam
and looking back towards the craft, KSP Diag - Terrain Quads drawing the yellow line only, then the triangles of the
coarser quad in red and of the finer one in green. A dotted dark line runs from the foot of the yellow line along the
edge between the two.*

<details>
<summary>The other loads worth looking at</summary>

**Load 28, the finer quad 97.9 mm above**, the camera 8.2 km from the craft:

![Kerbin, without this fix, load 28: the yellow line of the largest gap](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-stock-load28-largest-gap.jpg)

![Kerbin, without this fix, load 28: the seams drawn too](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-stock-load28-seams.jpg)

**Load 39, the finer quad 87.6 mm above**, the camera 6.6 km from the craft:

![Kerbin, without this fix, load 39: the yellow line of the largest gap](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-stock-load39-largest-gap.jpg)

![Kerbin, without this fix, load 39: the seams drawn too](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-stock-load39-seams.jpg)

</details>

<details>
<summary>The 40 loads, in millimetres</summary>

| Load | Gap, mean | Gap, max | Finer quad at the largest gap | Beside | From the craft | Largest gap |
|---|---|---|---|---|---|---|
| 1 | 45.5 | 117.7 | 115.6 below | 22.3 | 6.7 km | under the sea |
| 2 | 34.4 | 89.1 | 85.4 above | 25.3 | 8.2 km | under the sea |
| 3 | 50.1 | 132.9 | 132.4 above | 11.7 | 6.8 km | under the sea |
| 4 | 65.9 | 152.4 | 152.4 above | 3.0 | 8.0 km | under the sea |
| 5 | 223.0 | 303.4 | 300.7 below | 39.8 | 8.2 km | under the sea |
| 6 | 116.5 | 213.7 | 213.7 below | 2.7 | 7.7 km | under the sea |
| 7 | 36.5 | 96.2 | 94.2 below | 19.6 | 8.0 km | under the sea |
| 8 | 58.2 | 139.8 | 138.9 above | 16.0 | 7.8 km | under the sea |
| 9 | 51.5 | 127.4 | 126.2 below | 17.5 | 7.2 km | on land |
| 10 | 184.8 | 292.3 | 292.3 below | 0.8 | 7.6 km | under the sea |
| 11 | 70.1 | 142.1 | 139.7 below | 26.0 | 6.2 km | on land |
| 12 | 37.4 | 95.0 | 93.6 below | 16.6 | 7.1 km | under the sea |
| 13 | 79.4 | 171.1 | 167.1 below | 36.8 | 7.9 km | on land |
| 14 | 48.9 | 117.8 | 114.4 below | 27.9 | 6.3 km | under the sea |
| 15 | 49.9 | 122.7 | 120.9 below | 20.5 | 6.3 km | on land |
| 16 | 67.8 | 163.2 | 162.8 above | 10.7 | 7.4 km | under the sea |
| 17 | 39.5 | 107.1 | 95.8 above | 47.9 | 7.2 km | under the sea |
| 18 | 142.6 | 227.7 | 227.7 below | 4.4 | 7.1 km | under the sea |
| 19 | 68.6 | 147.9 | 147.4 above | 12.0 | 7.0 km | under the sea |
| 20 | 162.1 | 243.1 | 242.7 below | 12.6 | 6.6 km | under the sea |
| 21 | 117.6 | 196.3 | 187.8 below | 57.3 | 6.5 km | on land |
| 22 | 46.5 | 121.7 | 121.6 above | 3.4 | 6.8 km | on land |
| 23 | 34.3 | 89.2 | 80.2 below | 39.0 | 7.8 km | under the sea |
| 24 | 90.7 | 170.3 | 169.9 below | 11.6 | 6.4 km | on land |
| 25 | 111.6 | 188.0 | 181.5 below | 48.8 | 8.2 km | under the sea |
| 26 | 49.7 | 128.3 | 124.2 above | 32.4 | 6.3 km | under the sea |
| 27 | 45.6 | 123.5 | 109.0 below | 58.2 | 7.8 km | under the sea |
| 28 | 36.6 | 101.0 | 97.9 above | 24.7 | 8.0 km | on land |
| 29 | 69.0 | 151.5 | 151.5 below | 3.1 | 8.0 km | under the sea |
| 30 | 180.9 | 261.9 | 258.4 below | 42.6 | 8.2 km | under the sea |
| 31 | 195.6 | 279.4 | 279.4 below | 4.5 | 6.1 km | under the sea |
| 32 | 206.6 | 297.4 | 296.4 below | 24.7 | 7.1 km | under the sea |
| 33 | 37.3 | 105.9 | 97.7 above | 40.9 | 8.0 km | under the sea |
| 34 | 60.9 | 137.8 | 120.9 below | 66.2 | 7.9 km | under the sea |
| 35 | 146.7 | 232.3 | 231.9 below | 12.9 | 6.6 km | on land |
| 36 | 42.9 | 113.9 | 111.5 above | 23.6 | 7.8 km | under the sea |
| 37 | 151.5 | 234.5 | 232.3 below | 32.2 | 8.0 km | under the sea |
| 38 | 68.3 | 160.4 | 160.1 above | 11.0 | 6.7 km | under the sea |
| 39 | 34.6 | 87.9 | 87.6 above | 6.5 | 6.3 km | on land |
| 40 | 92.0 | 199.8 | 199.7 below | 8.1 | 7.2 km | under the sea |

</details>

**On Earth**, Real Solar System 20.2.0.0 with what it requires (Kopernicus 1.0.257, Modular Flight Integrator,
KSPTextureLoader, the RSS textures at 2048), on the same KSP; the craft on the launchpad at Cape Canaveral, launched at
UT 64,800 s for daylight. The highest level is 11. Over the 40 loads, in metres:

| Loads | Gap, max | Median of the gap max | Gap, mean | Median of the gap mean | Finer quad above | Worth looking at |
|---|---|---|---|---|---|---|
| 40 | 4.52 to 7.43 m | 5.82 m | 0.32 to 2.00 m | 0.52 m | 12 of 40 | 12 of 40 |

| Seams | Finer quads | Coarser quads | Shared vertices | Levels |
|---|---|---|---|---|
| 60 | 49 | 23 | 480 | 11 against 10 |

The loads worth looking at, in metres:

| Load | Gap, mean | Gap, max | Finer quad at the largest gap | Beside | From the craft | Largest gap |
|---|---|---|---|---|---|---|
| 2 | 0.32 | 5.56 | 5.54 above | 0.50 | 35.3 km | on land |
| 3 | 0.66 | 5.44 | 5.43 above | 0.32 | 35.3 km | on land |
| 6 | 0.45 | 6.14 | 6.11 above | 0.55 | 35.3 km | on land |
| 7 | 0.36 | 5.47 | 5.46 above | 0.42 | 35.3 km | on land |
| 10 | 0.46 | 5.81 | 5.79 above | 0.56 | 35.3 km | on land |
| 12 | 0.45 | 4.89 | 4.88 above | 0.27 | 35.3 km | on land |
| 13 | 0.38 | 5.09 | 5.09 above | 0.21 | 35.3 km | on land |
| 18 | 0.39 | 5.50 | 5.50 above | 0.19 | 35.3 km | on land |
| 29 | 0.39 | 5.69 | 5.67 above | 0.45 | 35.3 km | on land |
| 32 | 0.35 | 5.05 | 5.04 above | 0.18 | 35.3 km | on land |
| 36 | 0.40 | 5.34 | 5.33 above | 0.19 | 35.3 km | on land |
| 40 | 0.36 | 4.52 | 4.49 above | 0.58 | 38.5 km | on land |

**Load 6, the finer quad 6.11 m above**, the camera 36.4 km from the craft:

![Earth, without this fix, load 6: the yellow line of the largest gap](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-rss-stock-load6-largest-gap.jpg)

![Earth, without this fix, load 6: the seams drawn too](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-rss-stock-load6-seams.jpg)

*Without this fix, on Real Solar System: the craft on the launchpad at Cape Canaveral, load 6, the same way. The
largest gap lies at the coast, 15 m above the sea, and a sharp dark line runs from the foot of the yellow line along
the edge between the two quads.*

<details>
<summary>The other loads worth looking at</summary>

**Load 2, the finer quad 5.54 m above**, the camera 36.4 km from the craft:

![Earth, without this fix, load 2: the yellow line of the largest gap](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-rss-stock-load2-largest-gap.jpg)

![Earth, without this fix, load 2: the seams drawn too](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-rss-stock-load2-seams.jpg)

**Load 7, the finer quad 5.46 m above**, the camera 36.4 km from the craft:

![Earth, without this fix, load 7: the yellow line of the largest gap](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-rss-stock-load7-largest-gap.jpg)

![Earth, without this fix, load 7: the seams drawn too](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-rss-stock-load7-seams.jpg)

**Load 3, the finer quad 5.43 m above**, the camera 36.4 km from the craft:

![Earth, without this fix, load 3: the yellow line of the largest gap](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-rss-stock-load3-largest-gap.jpg)

![Earth, without this fix, load 3: the seams drawn too](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-rss-stock-load3-seams.jpg)

</details>

<details>
<summary>The 40 loads, in metres</summary>

| Load | Gap, mean | Gap, max | Finer quad at the largest gap | Beside | From the craft | Largest gap |
|---|---|---|---|---|---|---|
| 1 | 0.36 | 5.38 | 5.38 below | 0.19 | 34.8 km | under the sea |
| 2 | 0.32 | 5.56 | 5.54 above | 0.50 | 35.3 km | on land |
| 3 | 0.66 | 5.44 | 5.43 above | 0.32 | 35.3 km | on land |
| 4 | 0.67 | 5.89 | 5.84 below | 0.80 | 34.8 km | under the sea |
| 5 | 0.56 | 6.15 | 6.13 below | 0.60 | 34.8 km | under the sea |
| 6 | 0.45 | 6.14 | 6.11 above | 0.55 | 35.3 km | on land |
| 7 | 0.36 | 5.47 | 5.46 above | 0.42 | 35.3 km | on land |
| 8 | 0.36 | 5.48 | 5.48 below | 0.16 | 34.8 km | under the sea |
| 9 | 1.02 | 6.44 | 6.40 below | 0.78 | 34.8 km | under the sea |
| 10 | 0.46 | 5.81 | 5.79 above | 0.56 | 35.3 km | on land |
| 11 | 0.74 | 5.06 | 5.06 below | 0.16 | 34.8 km | under the sea |
| 12 | 0.45 | 4.89 | 4.88 above | 0.27 | 35.3 km | on land |
| 13 | 0.38 | 5.09 | 5.09 above | 0.21 | 35.3 km | on land |
| 14 | 0.74 | 5.55 | 5.54 below | 0.28 | 34.8 km | under the sea |
| 15 | 1.16 | 6.45 | 6.38 below | 0.97 | 34.8 km | under the sea |
| 16 | 0.47 | 5.32 | 5.32 below | 0.14 | 34.8 km | under the sea |
| 17 | 2.00 | 6.76 | 6.66 below | 1.15 | 34.8 km | under the sea |
| 18 | 0.39 | 5.50 | 5.50 above | 0.19 | 35.3 km | on land |
| 19 | 1.63 | 6.70 | 6.65 below | 0.83 | 34.8 km | under the sea |
| 20 | 1.60 | 7.43 | 7.34 below | 1.21 | 34.8 km | under the sea |
| 21 | 0.47 | 5.61 | 5.60 below | 0.33 | 34.8 km | under the sea |
| 22 | 1.62 | 6.89 | 6.80 below | 1.15 | 34.8 km | under the sea |
| 23 | 0.36 | 6.03 | 6.00 below | 0.58 | 34.8 km | under the sea |
| 24 | 0.42 | 5.99 | 5.91 below | 0.97 | 34.8 km | under the sea |
| 25 | 0.69 | 6.32 | 6.28 below | 0.68 | 34.8 km | under the sea |
| 26 | 1.30 | 6.91 | 6.85 below | 0.92 | 34.8 km | under the sea |
| 27 | 0.73 | 6.45 | 6.38 below | 0.90 | 34.8 km | under the sea |
| 28 | 0.40 | 5.30 | 5.29 below | 0.34 | 34.8 km | under the sea |
| 29 | 0.39 | 5.69 | 5.67 above | 0.45 | 35.3 km | on land |
| 30 | 0.40 | 5.41 | 5.36 below | 0.73 | 34.8 km | under the sea |
| 31 | 1.21 | 6.29 | 6.26 below | 0.62 | 34.8 km | under the sea |
| 32 | 0.35 | 5.05 | 5.04 above | 0.18 | 35.3 km | on land |
| 33 | 0.34 | 5.15 | 5.15 below | 0.11 | 34.8 km | under the sea |
| 34 | 1.18 | 6.25 | 6.22 below | 0.58 | 34.8 km | under the sea |
| 35 | 0.83 | 5.97 | 5.95 below | 0.48 | 34.8 km | under the sea |
| 36 | 0.40 | 5.34 | 5.33 above | 0.19 | 35.3 km | on land |
| 37 | 1.53 | 7.29 | 7.20 below | 1.17 | 34.8 km | under the sea |
| 38 | 1.85 | 7.32 | 7.23 below | 1.13 | 34.8 km | under the sea |
| 39 | 0.82 | 5.82 | 5.77 below | 0.74 | 34.8 km | under the sea |
| 40 | 0.36 | 4.52 | 4.49 above | 0.58 | 38.5 km | on land |

</details>

**The seam is open.** On Kerbin, the largest gap of a load went from 88 mm to 303 mm, a median of 145 mm, and the
mean over all shared vertices from 34 mm to 223 mm, a median of 67 mm. It changes from one load to the next, and so
does its direction: the finer quad was above at 14 loads of 40, and 3 of them were worth looking at. The first loads
after starting the game are the same from one session to the next: two sessions started anew gave the same gaps at
their first three loads.

**On Earth, a step of its own at the coast.** The largest gap of a load lies at nearly every load at the same place,
two neighbouring vertices of one seam at the coast of Florida, 35 km north-west of the launchpad, 15 m above the
sea: a step of 4.5 m to 7.4 m, a median of 5.8 m, the finer quad below at one vertex, under the sea, above at the
other, on land. That is the coast, not the rounding: this fix does not change it (see
[The seam with this fix](#the-seam-with-this-fix)), and where it comes from has not been traced. The rounding shows in
the mean over all shared vertices, from 0.32 m to 2.00 m, a median of 0.52 m. The 12 loads worth looking at all
show that step.

**It can be seen, but it takes looking for.** On Kerbin, the screenshot shows a dotted dark line through the foot of
the yellow line; on Earth, the step at the coast shows as a sharp dark line. In both, the screenshot taken right
after, with the triangles drawn, puts the line on the edge between the coarser quad and the finer one.

**Where to look from.** The seam is looked at from beyond it, the camera on the side of the coarser quad, at loads
where the finer quad was above at the largest gap, the camera some 50 m beyond the foot of the yellow line and 20 m
above it. Which side is higher is only a hint: how close the camera stands, and how the seam runs across the view,
matter at least as much. A crack can also show elsewhere along the seam than at the largest gap: the window only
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

The same protocol, played by the same scripts, in the same installs with this fix added, as it installs. On Kerbin,
in millimetres:

| Loads | Gap, max | Median of the gap max | Gap, mean | Median of the gap mean | Finer quad above | Worth looking at |
|---|---|---|---|---|---|---|
| 40 | 131.0 to 472.8 mm | 264.2 mm | 50.2 to 338.4 mm | 147.6 mm | 10 of 40 | 3 of 40 |

| Seams | Finer quads | Coarser quads | Shared vertices | Levels |
|---|---|---|---|---|
| 56 | 44 | 20 | 448 | 10 against 9 |

The loads worth looking at, in millimetres:

| Load | Gap, mean | Gap, max | Finer quad at the largest gap | Beside | From the craft | Largest gap |
|---|---|---|---|---|---|---|
| 28 | 53.8 | 168.8 | 157.3 above | 61.3 | 8.1 km | on land |
| 33 | 50.2 | 150.2 | 51.5 above | 141.1 | 8.1 km | on land |
| 37 | 83.0 | 185.9 | 179.4 above | 48.9 | 8.1 km | on land |

**Load 37, the finer quad 179.4 mm above**, the camera 8.4 km from the craft:

![Kerbin, with this fix, load 37: the yellow line of the largest gap](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-fix-load37-largest-gap.jpg)

![Kerbin, with this fix, load 37: the seams drawn too](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-fix-load37-seams.jpg)

*With this fix, on stock KSP: the craft on the launchpad at the Space Center, load 37, the same way. A dotted dark
line runs from the foot of the yellow line to the left, along the edge between the two quads, on a beach.*

<details>
<summary>The other loads worth looking at</summary>

**Load 28, the finer quad 157.3 mm above**, the camera 8.4 km from the craft:

![Kerbin, with this fix, load 28: the yellow line of the largest gap](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-fix-load28-largest-gap.jpg)

![Kerbin, with this fix, load 28: the seams drawn too](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-fix-load28-seams.jpg)

**Load 33, the finer quad 51.5 mm above**, the camera 8.4 km from the craft:

![Kerbin, with this fix, load 33: the yellow line of the largest gap](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-fix-load33-largest-gap.jpg)

![Kerbin, with this fix, load 33: the seams drawn too](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-fix-load33-seams.jpg)

</details>

<details>
<summary>The 40 loads, in millimetres</summary>

| Load | Gap, mean | Gap, max | Finer quad at the largest gap | Beside | From the craft | Largest gap |
|---|---|---|---|---|---|---|
| 1 | 61.8 | 158.2 | 101.5 below | 121.4 | 7.9 km | under the sea |
| 2 | 219.8 | 324.3 | 323.7 below | 20.4 | 7.1 km | on land |
| 3 | 314.4 | 461.4 | 455.6 below | 73.4 | 6.5 km | under the sea |
| 4 | 110.0 | 222.5 | 222.4 below | 3.7 | 7.5 km | under the sea |
| 5 | 81.4 | 193.4 | 154.3 below | 116.5 | 8.5 km | under the sea |
| 6 | 51.5 | 161.4 | 146.6 above | 67.6 | 7.6 km | under the sea |
| 7 | 101.0 | 195.3 | 188.3 above | 51.8 | 6.6 km | under the sea |
| 8 | 51.9 | 194.7 | 191.9 below | 32.8 | 6.2 km | on land |
| 9 | 199.0 | 291.2 | 289.7 below | 29.5 | 8.2 km | under the sea |
| 10 | 223.5 | 329.5 | 328.6 below | 23.8 | 8.2 km | under the sea |
| 11 | 85.8 | 195.2 | 138.1 below | 137.9 | 6.8 km | under the sea |
| 12 | 71.4 | 194.8 | 156.3 below | 116.3 | 8.2 km | under the sea |
| 13 | 195.9 | 336.7 | 335.9 below | 22.5 | 6.5 km | under the sea |
| 14 | 256.9 | 379.9 | 379.1 below | 24.7 | 7.0 km | under the sea |
| 15 | 103.5 | 210.6 | 201.5 above | 61.4 | 7.7 km | under the sea |
| 16 | 112.8 | 218.9 | 215.5 below | 38.8 | 7.9 km | under the sea |
| 17 | 66.3 | 172.5 | 158.2 above | 68.9 | 8.1 km | under the sea |
| 18 | 188.2 | 301.1 | 287.1 below | 90.8 | 7.4 km | on land |
| 19 | 205.4 | 321.2 | 309.5 below | 86.0 | 7.2 km | under the sea |
| 20 | 144.1 | 259.2 | 255.3 below | 44.9 | 6.3 km | under the sea |
| 21 | 59.3 | 172.2 | 169.5 above | 30.5 | 6.1 km | under the sea |
| 22 | 215.2 | 313.5 | 312.5 below | 24.5 | 8.1 km | under the sea |
| 23 | 58.0 | 151.2 | 105.4 above | 108.5 | 8.1 km | under the sea |
| 24 | 212.0 | 323.4 | 300.1 below | 120.7 | 8.6 km | under the sea |
| 25 | 268.3 | 399.4 | 395.7 below | 54.2 | 6.5 km | under the sea |
| 26 | 263.8 | 389.7 | 389.6 below | 7.1 | 7.5 km | on land |
| 27 | 153.2 | 277.4 | 260.7 below | 94.6 | 7.2 km | under the sea |
| 28 | 53.8 | 168.8 | 157.3 above | 61.3 | 8.1 km | on land |
| 29 | 317.7 | 469.3 | 462.6 below | 78.9 | 6.8 km | on land |
| 30 | 177.5 | 290.3 | 283.7 below | 61.6 | 6.4 km | under the sea |
| 31 | 151.1 | 269.3 | 266.8 below | 36.6 | 8.0 km | under the sea |
| 32 | 50.8 | 131.0 | 130.9 above | 4.2 | 7.3 km | under the sea |
| 33 | 50.2 | 150.2 | 51.5 above | 141.1 | 8.1 km | on land |
| 34 | 57.1 | 131.1 | 130.9 below | 6.2 | 8.1 km | on land |
| 35 | 251.0 | 371.2 | 364.7 below | 68.9 | 7.2 km | under the sea |
| 36 | 338.4 | 472.8 | 472.8 below | 1.8 | 7.8 km | on land |
| 37 | 83.0 | 185.9 | 179.4 above | 48.9 | 8.1 km | on land |
| 38 | 191.6 | 298.8 | 288.3 below | 78.6 | 6.5 km | under the sea |
| 39 | 298.5 | 405.0 | 402.0 below | 49.4 | 7.5 km | under the sea |
| 40 | 59.7 | 185.3 | 168.8 below | 76.5 | 7.0 km | under the sea |

</details>

On Earth, in metres:

| Loads | Gap, max | Median of the gap max | Gap, mean | Median of the gap mean | Finer quad above | Worth looking at |
|---|---|---|---|---|---|---|
| 40 | 5.16 to 7.99 m | 5.64 m | 0.48 to 3.20 m | 0.85 m | 10 of 40 | 10 of 40 |

| Seams | Finer quads | Coarser quads | Shared vertices | Levels |
|---|---|---|---|---|
| 60 | 49 | 23 | 480 | 11 against 10 |

The loads worth looking at, in metres:

| Load | Gap, mean | Gap, max | Finer quad at the largest gap | Beside | From the craft | Largest gap |
|---|---|---|---|---|---|---|
| 1 | 0.90 | 5.72 | 5.69 above | 0.61 | 35.3 km | on land |
| 9 | 0.90 | 5.54 | 5.53 above | 0.34 | 35.3 km | on land |
| 19 | 0.99 | 5.57 | 5.47 above | 1.01 | 35.3 km | on land |
| 20 | 0.55 | 5.64 | 5.61 above | 0.57 | 35.3 km | on land |
| 22 | 0.74 | 5.31 | 5.30 above | 0.20 | 35.3 km | on land |
| 26 | 0.51 | 5.16 | 5.15 above | 0.32 | 35.3 km | on land |
| 30 | 0.50 | 5.45 | 5.45 above | 0.29 | 35.3 km | on land |
| 36 | 0.88 | 5.75 | 5.73 above | 0.46 | 35.3 km | on land |
| 37 | 0.59 | 5.88 | 5.86 above | 0.46 | 35.3 km | on land |
| 38 | 0.48 | 5.39 | 5.39 above | 0.20 | 35.3 km | on land |

**Load 1, the finer quad 5.69 m above**, the camera 36.4 km from the craft:

![Earth, with this fix, load 1: the yellow line of the largest gap](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-rss-fix-load1-largest-gap.jpg)

![Earth, with this fix, load 1: the seams drawn too](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-rss-fix-load1-seams.jpg)

*With this fix, on Real Solar System: the craft on the launchpad at Cape Canaveral, load 1, the same way: the
same step at the coast, the same sharp dark line.*

<details>
<summary>The other loads worth looking at</summary>

**Load 20, the finer quad 5.61 m above**, the camera 36.4 km from the craft:

![Earth, with this fix, load 20: the yellow line of the largest gap](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-rss-fix-load20-largest-gap.jpg)

![Earth, with this fix, load 20: the seams drawn too](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-rss-fix-load20-seams.jpg)

**Load 9, the finer quad 5.53 m above**, the camera 36.4 km from the craft:

![Earth, with this fix, load 9: the yellow line of the largest gap](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-rss-fix-load9-largest-gap.jpg)

![Earth, with this fix, load 9: the seams drawn too](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-rss-fix-load9-seams.jpg)

**Load 19, the finer quad 5.47 m above**, the camera 36.4 km from the craft:

![Earth, with this fix, load 19: the yellow line of the largest gap](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-rss-fix-load19-largest-gap.jpg)

![Earth, with this fix, load 19: the seams drawn too](../../imgs/limits/stock/the-seam-between-subdivision-levels/seam-rss-fix-load19-seams.jpg)

</details>

<details>
<summary>The 40 loads, in metres</summary>

| Load | Gap, mean | Gap, max | Finer quad at the largest gap | Beside | From the craft | Largest gap |
|---|---|---|---|---|---|---|
| 1 | 0.90 | 5.72 | 5.69 above | 0.61 | 35.3 km | on land |
| 2 | 1.97 | 6.57 | 6.51 below | 0.88 | 34.8 km | under the sea |
| 3 | 0.73 | 5.46 | 5.42 below | 0.67 | 34.8 km | under the sea |
| 4 | 0.53 | 5.41 | 5.40 below | 0.32 | 34.8 km | under the sea |
| 5 | 0.68 | 5.24 | 5.22 below | 0.43 | 34.8 km | under the sea |
| 6 | 0.72 | 5.78 | 5.77 below | 0.44 | 34.8 km | under the sea |
| 7 | 1.64 | 6.78 | 6.72 below | 0.95 | 34.8 km | under the sea |
| 8 | 0.98 | 5.54 | 5.48 below | 0.87 | 34.8 km | under the sea |
| 9 | 0.90 | 5.54 | 5.53 above | 0.34 | 35.3 km | on land |
| 10 | 0.87 | 5.64 | 5.62 below | 0.50 | 34.8 km | under the sea |
| 11 | 0.52 | 5.29 | 5.28 below | 0.33 | 34.8 km | under the sea |
| 12 | 0.49 | 5.36 | 5.35 below | 0.38 | 34.8 km | under the sea |
| 13 | 0.70 | 5.46 | 5.44 below | 0.44 | 34.8 km | under the sea |
| 14 | 0.67 | 5.67 | 5.64 below | 0.50 | 34.8 km | under the sea |
| 15 | 2.80 | 7.28 | 7.14 below | 1.45 | 34.8 km | under the sea |
| 16 | 0.63 | 5.86 | 5.81 below | 0.80 | 34.8 km | under the sea |
| 17 | 0.90 | 5.47 | 5.44 below | 0.53 | 34.8 km | under the sea |
| 18 | 0.77 | 5.72 | 5.68 below | 0.67 | 34.8 km | under the sea |
| 19 | 0.99 | 5.57 | 5.47 above | 1.01 | 35.3 km | on land |
| 20 | 0.55 | 5.64 | 5.61 above | 0.57 | 35.3 km | on land |
| 21 | 1.42 | 6.10 | 6.04 below | 0.87 | 34.8 km | under the sea |
| 22 | 0.74 | 5.31 | 5.30 above | 0.20 | 35.3 km | on land |
| 23 | 0.85 | 5.43 | 5.42 below | 0.27 | 34.8 km | under the sea |
| 24 | 1.10 | 6.31 | 6.25 below | 0.84 | 34.8 km | under the sea |
| 25 | 1.87 | 6.82 | 6.75 below | 0.99 | 34.8 km | under the sea |
| 26 | 0.51 | 5.16 | 5.15 above | 0.32 | 35.3 km | on land |
| 27 | 0.64 | 5.49 | 5.47 below | 0.47 | 34.8 km | under the sea |
| 28 | 0.85 | 5.56 | 5.55 below | 0.35 | 34.8 km | under the sea |
| 29 | 0.76 | 5.43 | 5.43 below | 0.26 | 34.8 km | under the sea |
| 30 | 0.50 | 5.45 | 5.45 above | 0.29 | 35.3 km | on land |
| 31 | 1.46 | 6.19 | 6.16 below | 0.65 | 34.8 km | under the sea |
| 32 | 1.58 | 6.26 | 6.19 below | 0.92 | 34.8 km | under the sea |
| 33 | 0.63 | 5.51 | 5.49 below | 0.43 | 34.8 km | under the sea |
| 34 | 3.20 | 7.99 | 7.83 below | 1.62 | 34.8 km | under the sea |
| 35 | 2.10 | 6.92 | 6.79 below | 1.31 | 34.8 km | under the sea |
| 36 | 0.88 | 5.75 | 5.73 above | 0.46 | 35.3 km | on land |
| 37 | 0.59 | 5.88 | 5.86 above | 0.46 | 35.3 km | on land |
| 38 | 0.48 | 5.39 | 5.39 above | 0.20 | 35.3 km | on land |
| 39 | 1.21 | 6.71 | 6.63 below | 1.03 | 34.8 km | under the sea |
| 40 | 2.55 | 7.08 | 6.98 below | 1.21 | 34.8 km | under the sea |

</details>

Next to the same measurements without this fix ([Measured without this fix](#measured-without-this-fix)), 40 loads
each:

| | Median of the gap mean | Gap, mean | Median of the gap max | Gap, max | Finer quad above |
|---|---:|---|---:|---|---:|
| Kerbin, without this fix | 66.8 mm | 34.3 to 223.0 mm | 145.0 mm | 87.9 to 303.4 mm | 14 of 40 |
| Kerbin, with this fix | 147.6 mm | 50.2 to 338.4 mm | 264.2 mm | 131.0 to 472.8 mm | 10 of 40 |
| Earth, without this fix | 0.52 m | 0.32 to 2.00 m | 5.82 m | 4.52 to 7.43 m | 12 of 40 |
| Earth, with this fix | 0.85 m | 0.48 to 3.20 m | 5.64 m | 5.16 to 7.99 m | 10 of 40 |

**The seam is wider all along it.** The mean over all shared vertices, the median of 40 loads, goes from 67 mm to
148 mm on Kerbin, and from 0.52 m to 0.85 m on Earth. The ranges overlap: a load with this fix can leave a smaller
gap than a load without it, but on the whole the seam is wider, on both bodies. On Kerbin, the largest gap grows the
same way, its median from 145 mm to 264 mm. On Earth it does not: it is the step at the coast, some 5.7 m with this
fix and without it.

## What a player sees

The seam runs along the edge of the zone of the highest level, which follows the active craft: it is
always some distance away from the camera, never under the craft. In the loads above, the largest gap
stood 6 to 9 km from the craft on Kerbin, 35 to 39 km on Earth. Seen from the craft, a gap of a few decimetres
6 km away, or of a few metres 35 km away, is a fraction of a pixel.

The camera can be brought close to the seam, though: pulled back from the craft far enough to stand
just beyond it, and turned back towards the craft. From there, the gap shows as a thin dark line along
the seam, where the terrain is open and what lies behind it shows through; best when the finer quad,
the one further from the camera, is the higher. The screenshots of
[Measured without this fix](#measured-without-this-fix) show it, the camera 7 km from the craft on Kerbin and 36 km
on Earth.

It takes looking for: on Kerbin, without this fix, 3 loads of 40 were worth looking at, and the crack shows there as
a dotted line; with this fix, wider, it shows the same way (see [The seam with this fix](#the-seam-with-this-fix)).
On Earth, the step at the coast shows as a sharp line, with this fix and without it.

## BurstPQS closes it

[BurstPQS](https://github.com/Phantomical/BurstPQS) builds the terrain in place of stock, and works out the
direction of every vertex from the centre of the body in double precision, where stock does it in float (see
[Why the shared vertices do not meet](#why-the-shared-vertices-do-not-meet)): a vertex two quads share gets the
same direction and the same height on both sides, and the seam closes, at every level. On Kerbin, with
BurstPQS 1.0.30, the protocol of this page found no step of 50 mm or more between two subdivision levels in 300
reverts, the largest 1.0 mm (see [BurstPQS: the campaigns](../burst-pqs/the-campaigns.md#the-ground)), where
stock leaves a median of 145 mm. With this fix, nothing changes there: its terrain fix steps back by itself on
the bodies BurstPQS builds.

On the bodies BurstPQS leaves to stock, the seam stays, and this fix widens it as above: with Real Solar System
20.2.0.0, the Earth (see [BurstPQS: the bodies it leaves to stock](../burst-pqs/the-bodies-it-leaves-to-stock.md)).
Not measured on the Moon or Mars, which BurstPQS builds with that release, nor whether BurstPQS closes the step at
the coast of the Earth, whose cause has not been traced.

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
