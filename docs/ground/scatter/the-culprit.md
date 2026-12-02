# The culprit: the scatter

Part of [No More Workarounds](../../../README.md#ground), [Scatter](README.md#the-culprit): the stock code that
places the terrain scatter on the ground, and why it draws it somewhere else at every load.

Here it is straight away.

The objects of a terrain quad — the rocks, and around the KSC the grass and the trees — are built from the
quad's own vertices, in the quad's own coordinates, in
`PQSLandControl.LandClassScatter.CreateScatterMesh`, KSP 1.12.5:

```csharp
scatterPos = Vector3.Lerp(q.quad.verts[num3], q.quad.verts[num2], UnityEngine.Random.value);
```

That position is written as it is into the mesh of a *holder*, a `PQSMod_LandClassScatterQuad` taken
from a pool, one per kind of scatter on the quad. So the objects stand on the ground only if the holder
is drawn with the same origin as the quad.

One value in that method does use the long vector: the local vertical of each object, along which the
object is then sunk into the ground and around which it is turned. It is the direction from the centre of
the body to the object:

```csharp
scatterUp = (scatterPos + q.quad.positionPlanet).normalized;
scatterPos += scatterUp * verticalOffset;
```

That line needs no patch. A vertical is a direction, and the vector it is drawn from is the same double at
every load, but for the few centimetres the vertices of the quad move: 10 cm over 600 km turns it by less
than two ten-millionths of a radian, which moves the top of a tree 20 m tall by a few micrometres. An
object comes back leaning the same way at every load
([measured](checking/loading.md#the-objects-over-twelve-loads)).

Both are placed from the same double precision vector, the origin of the quad relative to the centre of
the body, hundreds of kilometres long, stored in a float `localPosition` under the terrain sphere, whose
origin is the centre of the body:

```csharp
// PQ.SetupQuad — positionPlanet is a Vector3d
quadTransform.localPosition = positionPlanet;
// PQSMod_LandClassScatterQuad.Setup
base.transform.localPosition = quad.positionPlanet;
```

Then they part ways. The quads of the highest subdivision level, the only ones that carry scatter, are
moved to a container of their own, `sphere.LocalSpacePQStorage`, outside the body's hierarchy, keeping
the world position Unity computed for them. The holder stays under the sphere, with its 600 km local
position, and Unity draws it with its local to world matrix.

**That is the error.** Unity keeps both the position of an object and its matrix, and computes them
separately. A float holding 600 km can only change in steps of 62.5 mm, and for a local position that
long, the two computations need not round the same way: the translation of the holder's matrix can stand
whole steps away from its position, along the world axes. The quad, now hanging close to the world
origin, is drawn where its position says; the holder is drawn where its matrix says, and its objects that
much above or below the ground.

## Why it is different at every load

A rounding depends on the frame the vector is converted into: the world matrix of the terrain sphere,
whose rotation and translation change from one load to the next, and whose translation changes again every
time the floating origin moves, every 500 m a craft drives. It is the same frame, and the same reason, as
for the ground itself, set out in
[A frame that moves: the floating origin](../how-ksp-builds-the-ground/README.md#a-frame-that-moves-the-floating-origin). On stock, the quad and
its holder go through it together, and draw their roundings together.
As there, it is a hypothesis read from the stock code, and the fix does not need it to hold: it removes
the long vector the rounding is drawn from.

## With the terrain fix

The terrain fix places the quads of the highest level in double precision. It moves the quad, not its
holder. The holder is still placed and drawn from a 600 km float, so it no longer shares even its
position with the quad: the rounding of the quad's origin, which the terrain fix removed from the
ground, is still in the holder, on top of the rounding of its matrix. On Kerbin, the gap between the scatter and the ground gets wider, and while a craft drives, the holder draws a new rounding at every move
of the floating origin while the ground no longer does: that is a limit of the terrain fix,
[The scatter](limits/stock/the-scatter.md).

Both come from a transform holding a vector hundreds of kilometres long. The fix follows from that: hang
the holder from its quad, so that no transform in its chain holds one. How exactly is in
[The fix: the scatter](the-fix.md).

That the scatter comes back somewhere else at every load, on stock and with the terrain fix alone, is
checked in [Checking the scatter: loading the same save](checking/loading.md);
what a move of the floating origin does to it, in
[Checking the scatter: driving on while the world moves](checking/driving.md);
and along a flight, in [Checking the scatter: in flight](checking/flight.md).
