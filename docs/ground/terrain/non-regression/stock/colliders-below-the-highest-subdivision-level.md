# Colliders below the highest subdivision level

Part of [No More Workarounds](../../../../../README.md#ground), [Terrain](../../README.md#non-regression-tests): one
non-regression test, on stock.

**Status: not a regression, and not corrected either — read in the code, nothing in KSP makes such a
collider.** This fix only corrects the quads of the highest subdivision level. A quad of a lower level that had a
collider would be left exactly as stock builds it: a craft resting on it would jump at every load, as it does
without this fix.

## Where colliders are

`PQSMod_QuadMeshColliders` gives a collider to every quad whose subdivision is at least
`maxLevel - |maxLevelOffset|` (KSP 1.12.5):

```csharp
// PQSMod_QuadMeshColliders.OnSetup
minLevel = sphere.maxLevel - Mathf.Abs(maxLevelOffset);
// PQSMod_QuadMeshColliders.OnQuadBuilt
if (quad.subdivision < minLevel)
    return;
```

With an offset of 0, only the highest level has colliders, and those are the quads this fix corrects.

## The offset of the stock bodies

`maxLevelOffset` is 0 by default (`PQSMod_QuadMeshColliders.Reset`), and no code of KSP writes it: the value of
each stock body is the one stored with its terrain in the game's data, and the game never changes it. `maxLevel`
follows the player's terrain preset; the offset does not: with an offset of 0, the colliders stay on the highest
level whatever the preset.

## Kopernicus

Kopernicus cannot change this offset either. Its configs have no node for `PQSMod_QuadMeshColliders`;
the `maxLevelOffset` a config can set belongs to the scatter (`Configuration/ModLoader/LandControl.cs`),
not to the colliders. On a sphere it creates without a template, it sets the offset to 0
(`Configuration/PQSLoader.cs`); with a template, the stock value of that template comes along, unchanged.

## A craft flying very fast over a landed one

One stock case remains, read in the code and not measured. Above a certain speed of the craft it
follows, the game stops subdividing the terrain up to the highest level:

```csharp
// PQS.UpdateVisual: the highest level allowed at the target's angular speed, per frame
if (angularTargetSpeed < 1.5707963f / Mathf.Pow(2f, itr) * maxQuadLenghtsPerFrame)   // 0.03
{
    maxLevelAtCurrentTgtSpeed = itr;
    break;
}

// PQ.UpdateSubdivision: a quad only splits below that level
if (subdivision < sphereRoot.maxLevelAtCurrentTgtSpeed)
```

That is no more than 3 % of a quad's width per frame: on Kerbin, with the preset High, some 830 m/s at
30 frames per second, and twice that at 60. A game slowed down by a large base does not bring it much
lower: below 25 frames per second, each frame moves the game on by no more than *Max Physics Delta-Time
per Frame* (0.04 s by default), so the speed never falls under some 690 m/s on Kerbin. Terrain that was not at the highest level already stays
below it, without any collider. A landed craft that the fast one passes within 200 m of still leaves the
rails: `OrbitPhysicsManager.LateUpdate` only compares its distance with the `unpack` range of its
situation. It could find no ground under it.

If it is real, it is a stock bug, the same with this fix and without it, and outside what this fix
fixes.
