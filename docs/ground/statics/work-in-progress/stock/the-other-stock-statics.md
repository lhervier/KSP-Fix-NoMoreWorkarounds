# The other stock statics

Part of [No More Workarounds](../../../../../README.md#ground), [Statics](../../README.md#work-in-progress): one
point of the work in progress, on stock.

**Status: planned.**

*Why.* The KSC 2, the Island Airfield, the pyramids, the monoliths and the easter eggs are placed by
`PQSCity` like the KSC, and this fix takes them out of their sphere the same way. They are not scatter:
the anomalies KerbNet shows, and the ones a craft discovers by coming close, are the
`PQSSurfaceObject`s of the body, and `PQSCity` and `PQSCity2` are the only kinds of them.

Some monoliths are placed at random, a different place on each body in each game: their `PQSCity`
(`randomizeOnSphere`) waits one frame after the sphere is set up, picks a latitude and a longitude from
the seed of the game (`PQSCity.Randomize`), then places itself with `PQSCity.Orientate`, which this fix
patches. Read in the code, they should follow the corrected ground like the others; not seen in game.

*The test.* A craft landed by each of them, loaded twice, then flown away and back. For a monolith
placed at random, the same on two bodies, in one game loaded with this fix and without it, to see that
it stands in the same place.

*What should happen.* The static should be where it was, and the craft should stand as it did.
