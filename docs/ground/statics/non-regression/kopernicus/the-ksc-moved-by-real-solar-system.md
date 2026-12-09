# Kopernicus: the KSC moved by Real Solar System

Part of [No More Workarounds](../../../../../README.md#ground), [Statics](../../README.md#non-regression-tests): one
non-regression test, on Kopernicus.

**Status: checked, no problem — the KSC is taken out of its sphere where Kopernicus puts it, and put
back.** Kopernicus can move the KSC to another place on the home body. Real Solar System has it
do so, to Cape Canaveral, with a `SpaceCenter` node in its configuration of Earth. Kopernicus does it
through the KSC's own `PQSCity`, as the game loads, before any flight, and this fix places a static from where its
`PQSCity` says it is.

## Where Kopernicus puts the KSC

In the sources of [Real Solar System](https://github.com/KSP-RO/RealSolarSystem) 20.2.0.0 and
[Kopernicus](https://github.com/Kopernicus/Kopernicus) 257, the latest versions CKAN offers:

- `GameData/RealSolarSystem/RSSKopernicus/Earth/Earth.cfg`, the `SpaceCenter` node of Earth: the KSC's `PQSCity` at
  `latitude = 28.608389`, `longitude = -80.604333`, with its own `repositionRadiusOffset` and `reorientFinalAngle`;
- `src/Kopernicus/Configuration/SpaceCenterLoader.cs`: as the game loads the bodies, the node becomes a `KSC`
  component of the home body;
- `src/Kopernicus/Components/KSC.cs`, `Start()`: it takes the `PQSCity` named `KSC` among the children of the home
  body's terrain sphere, sets its `repositionRadial` from the latitude and longitude of the node, and the other
  fields the node gives; then puts the `SpaceCenter` of KSP on it.

From then on, KSP places the KSC as it places any `PQSCity`, from those fields. This fix takes the KSC out of its sphere
from the position its `PQSCity` holds at that moment, in double precision (`Src/Ground/Statics/StaticsFix.cs`,
`MoveOut` and `PlanetRelativePosition`): the one Kopernicus gave it. Kopernicus also looks the KSC up under the home
body's terrain sphere when the main menu, the space centre, the tracking station or an editor opens, where this fix has
put it back (see [The flag fix](../../limits/kopernicus/the-flag-fix.md#where-kopernicus-looks-for-the-ksc)).

## Checked on Earth

The Earth runs of [Scene changes](../stock/scene-changes.md) check it, Real Solar System 20.2.0.0 on Kopernicus
1.0.257: a craft on the launchpad at Cape Canaveral, through every way of leaving the flight and coming back, a trip
to the Moon included. In the run with this fix (`rss-career-fix`):

- at each of its eleven arrivals on the launchpad, the craft lies within 1.1 m of the first spawn point of the
  launchpad, where the KSC puts it (28.608386, −80.599746, as KSP-Util-MCPServer reads it in the launch sites of the
  game, and as Waypoint Manager shows the point "Launch Pad"), 448 m east of the `SpaceCenter` node of Real Solar
  System; it lies there in the run without this fix too;
- the KSC is taken out of its sphere once in each of the twelve flights, corrected each time by a different amount,
  from 0.00 to 901.39 mm, and put back under it before every scene change, and as soon as the rover reaches the Moon;
- the launchpad comes back to the same place every time, within 0.079 mm, and a craft launched from the SPH stands
  on the runway;
- the space centre opens each time, and every building in it, without an error or an exception with this mod in its
  stack. The errors of the log are those of the run without this fix
  ([Scene changes](../stock/scene-changes.md#what-the-results-show)).

## Played by a script

This page has no script of its own: what it says is checked by those of [Scene changes](../stock/scene-changes.md),
on the installs `rss-career-stock` and `rss-career-fix` (see its section "Played by a script"), and its raw logs and
`KSP.log` are those of that page. The claims that hold it there: every arrival on the launchpad within a kilometre of
the KSC of the home body; with this fix, the KSC taken out of its sphere once in every flight and put back under it
before each scene change, already back once the rover reached the other body, and the launchpad within half a
millimetre over its arrivals; no error or exception with this mod in its stack. `extract.py` of that page also gives
how far the KSC was moved each time, and the versions of Real Solar System and Kopernicus the run loaded.
