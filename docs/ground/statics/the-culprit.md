# The culprit: the statics

Part of [No More Workarounds](../../../README.md#ground), [Statics](README.md#the-culprit): the stock code that
places the statics standing on the ground, and why it places them somewhere else at every load.

Here it is straight away.

The runway, the launchpad and the buildings of the KSC are not terrain. They are statics, placed by a
`PQSCity`, and so are the pads, runways and whole bases that a mod such as
[Kerbal Konstructs](https://github.com/KSP-RO/Kerbal-Konstructs) plants anywhere on a body. Their
placement repeats the terrain's, in `PQSCity.Orientate` (KSP 1.12.5; `planetRelativePosition` is a
`Vector3d`):

```csharp
planetRelativePosition = vector3d * (sphere.radius + repositionRadiusOffset);
base.transform.localPosition = planetRelativePosition;
```

The `Transform` of a static hangs straight from the body's terrain sphere, whose origin is the centre of
the body. So this is again a 600 km double stored in a float `localPosition`, with the same 62.5 mm
step on Kerbin, converted through the same frame as the ground, which moves as described in
[A frame that moves: the floating origin](../how-ksp-builds-the-ground/README.md#a-frame-that-moves-the-floating-origin).
`PQSCity2`, which places the launch sites of the Making History expansion, does the same.

One thing sets a static apart: it has nowhere else to go. Stock moves the quads a craft can stand on
into a container outside the body's hierarchy, where a world position given to them is kept as it is.
It gives statics no such place: a precise position given to a static under its sphere would be stored
as a 600 km float again.

That a static comes back somewhere else at every load, and not together with the ground around it, is
checked on the runway of the KSC in
[Checking the statics: loading the same save](checking/loading.md), and while a rover
drives along it in [Checking the statics: driving on while the world moves](checking/driving.md).
On a launch site of Making History, it is checked on the deck of the Desert Launch Site in
[Checking the culprit: launching from a launch pad of Making History](checking/launch-pad.md).
