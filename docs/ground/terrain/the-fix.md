# The fix: the ground

Part of [No More Workarounds](../../../README.md#ground), [Terrain](README.md#the-fix): what the patches do for the
ground, where they do it, and what they leave alone.

## Two ways out, one taken

The culprit leaves two ways out: make the roundings come out the same on every load, or stop rounding
at planet scale.

**Freezing the frame** would mean giving the world frame the same orientation and the same position
relative to the body every time the ground is built. It was set aside, for reasons that
[KSP Diag - Floating Origin](https://github.com/lhervier/KSP-Diag-FloatingOrigin) measures:

- the frame moves with nothing loaded. Its orientation, `CelestialBody.directRotAngle`, follows the
  clock whenever the body is in the inertial frame — above 100 km on Kerbin — so a craft coming down
  from orbit finds it wherever its trajectory left it. Its position moves at every floating origin
  shift, so a craft driven away and back finds the terrain sphere elsewhere than where it left it
  (measured [out of the rotating frame and back](https://github.com/lhervier/KSP-Diag-FloatingOrigin/blob/main/docs/the-measurements-rotating-frame.md), and
  [on a rover driven 2 km and back](https://github.com/lhervier/KSP-Diag-FloatingOrigin/blob/main/docs/the-measurements-driving.md)). According to the stock code, landed quads are placed again,
  the same way, at every such shift (`CelestialBody.PreciseUpdateQuadPositions`), so the ground would
  be rounded anew without any reload. Pinning the position would mean removing the floating origin,
  which is what lets KSP run in float at all;
- pinning the frame when a save is loaded would not be enough anyway. The game builds and subdivides
  quads under a craft as it approaches, not only when a save is loaded, and by then the frame is
  whatever the flight made of it; it cannot be reset in mid-flight without moving everything else that
  lives in it. The same quad would be rounded one way when built on approach, and another when built
  at load;
- and a rounding that repeats is still a rounding: the ground would come back to the same place, but
  that place would still be off the height the game computes by as much as a few centimetres, as the
  stock readings above show.

**Doing the arithmetic in double** removes the error instead of freezing it, at the place where the
precision is actually lost. That is what this fix does.

## Doing the arithmetic in double

The two stock placements that go through a float at planet scale are redone in double:

- **The origin of each quad.** After `PQ.SetupQuad` and `PQ.PreciseUpdateSubQuadsPosition`, the quad
  is moved to `body.rotation * positionPlanet + body.position`, computed with `QuaternionD` and
  `Vector3d`. The result is a world position, relative to the floating origin: near the craft it is a
  short vector, which a float holds precisely.
- **Each vertex, inside its quad.** `PQS.BuildVertexSurfaceRelative` is replaced by the same
  computation with the subtraction done first: the vertex minus the quad origin, both doubles relative
  to the centre of the body, then rotated into the quad's frame.

A double holding 600 km changes in steps of about a tenth of a nanometre, so nothing is lost while the
long vectors are handled. What finally reaches a float is a distance within the quad, a couple of
kilometres at most, where a float step is about a tenth of a millimetre instead of 62.5 mm. That float
is still there, and its rounding may well still differ from one load to the next — but at that scale.
It is the order of what the tables above still show with the fix.

This is not a new way of placing the terrain. It is the stock placement, evaluated in an order that
does not throw away its own significant digits.

Two frames look like more obvious choices, and both are wrong. `PQS.GetWorldPosition` does not give a
position in the frame the quads hang in. The rotation of the body's transform is the same rotation as
`body.rotation`, but held in float: applied to a 600 km vector, it brings back the very rounding being
removed.

## Once per quad, not once per vertex

`PQS.BuildVertexSurfaceRelative` runs for every vertex of every quad the game builds, 225 per quad, and
the game builds quads all the time while flying low. Stock already asks Unity for two `Transform`s on
every one of those vertices, and calls into them twice.

The replacement needs more than that, and all of it depends on the quad rather than on the vertex:
whether the fix applies to it at all, the frame it hangs in, the inverse of its rotation. Worked out
again for every vertex, that would cost more than the placement it is part of. So it is worked out
once, on the first vertex of a quad, and kept for the others; it is forgotten whenever `PQS.BuildQuad`
starts, since a quad can be rebuilt after having moved. What is left per vertex is a `Vector3d`
subtraction, a rotation in double, a rotation in float and two writes.

What that saves, and how much of it comes from the double-precision arithmetic rather than from the
work done once per quad, is measured in [Performance](../../common/performance.md).

## Only where a craft can stand

Only the quads of the highest subdivision level are corrected. Those are the ones craft stand on, the
only ones with a collider on every stock body, where `PQSMod_QuadMeshColliders.maxLevelOffset` is 0 by
default and no code of KSP changes it (see [Colliders below the highest subdivision level](non-regression/stock/colliders-below-the-highest-subdivision-level.md)), and the only ones that can keep a precise
position: stock moves them to a container of their own, outside the body's hierarchy. Every other quad
hangs from the body's terrain sphere, whose origin is the centre of the body, so Unity would store any
position given to it as a 600 km float again. Those are left exactly as stock builds them.

The game only builds that level close to the ground: below 6 250 m over the Mun and 9 375 m over
Kerbin, read in flight from each sphere's own `subdivisionThresholds` and written to the log by
[PQS Bench](https://github.com/lhervier/KSP-Util-PQSBench), once per sphere, in every
run of [Performance](../../common/performance.md). Higher up, the patched code decides once per quad that it does not
apply, and each vertex is left with a reference comparison before stock runs untouched.

## Safeguards

- a correction larger than sixteen float steps is refused, quad by quad, and that quad is left as stock
  builds it: if the frame is ever not the expected one, the terrain stays where KSP puts it instead of
  going somewhere else. The step is taken at the distance of the quad from the centre of the body, so
  the limit is 1 m on Kerbin and grows with the body as the rounding does — 8 m on Earth in Real Solar
  System — while a wrong frame misses by kilometres. The largest correction measured so far is 4.4
  steps, 2 182 mm on Earth in Real Solar System (3.6 steps on Venus and on the Moon, about one on
  Mars and Mercury; 3.5 to 3.9 on Kerbin, the Mun, Minmus and Gilly), a quarter of the limit:
  [This mod's safeguard](../../common/planet-frame/safeguard.md) on Real Solar System,
  [on stock](../../common/planet-frame/safeguard.md);
- the ground fix is installed on its own, apart from [the statics fix](../statics/the-fix.md), and can be
  turned off in the settings. If any of its patches fails to install, none of them does anything.
