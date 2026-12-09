# A static turning with its body

Part of [No More Workarounds](../../../../../README.md#ground), [Statics](../../README.md#non-regression-tests): one
non-regression test, on stock, in Real Solar System and with Outer Planets Mod.

**Status: cannot happen on stock, in Real Solar System or with Outer Planets Mod.** Read body by body, KSP never turns
a body below 99.6 km, far above any craft near a static this fix has taken out; and with this fix, no static is out of
its sphere at any reading while KSP turns its body.

*Why.* Low over a body, KSP turns the world around the craft, and the body stays still in the game's
world (`OrbitPhysicsManager.checkReferenceFrame`). Above an altitude set for each body, KSP turns the body instead.
A static under its sphere turns with it on its own; a static this fix has taken out of its sphere does
not, and this fix has to turn it
([Keeping a static out of its sphere in place](../../the-fix.md#keeping-a-static-out-of-its-sphere-in-place)).
If it failed to, the static would slide over the ground, by some 9 m every second at the Mun's equator.

*When it could be tested.* Two conditions at once: a static out of its sphere, so within 27.5 km of the
craft, where this fix takes it out, and no farther than 30.25 km, where it puts it back
([The fix: the statics](../../the-fix.md)); and the craft above the altitude where KSP turns the
body. A test needs a body that KSP turns from less than 30.25 km up.

## The test

KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1 and
[KSP Diag - Floating Origin](https://github.com/lhervier/KSP-Diag-FloatingOrigin), whose *Frame* column says whether
KSP turns the world (*Rotating*) or the body (*Inertial*); on the stock system, then with Real Solar System, then with
Outer Planets Mod, each with what it requires, at the latest version CKAN offers (in these runs: Real Solar System
20.2.0.0, Outer Planets Mod 2.2.12, Kopernicus 1.0.257).

A rover is launched onto the runway, then put in a circular equatorial orbit with `Alt+F12 → Cheats → Set Orbit`,
body by body, the home body first: first above the body's relief and, where it has an atmosphere, 2 km above its
top; then twice as high until the frame is inertial, never past the body's sphere of influence; then halving the
interval down to 500 m. At each orbit, the frame is read after two seconds of flight. The gas giants and the Sun,
where nothing stands, are not read; with Outer Planets Mod, its own bodies only, Kerbin first.

## Without this mod

On the stock system:

| body | readings | highest read *Rotating* | lowest read *Inertial* | KSP turns the body from |
|---|---|---|---|---|
| Kerbin | 10 | 99.84 km | 100.12 km | between 99.84 km and 100.12 km |
| Mun | 11 | 100.00 km | 100.31 km | between 100.00 km and 100.31 km |
| Minmus | 11 | 100.00 km | 100.31 km | between 100.00 km and 100.31 km |
| Moho | 11 | 100.00 km | 100.31 km | between 100.00 km and 100.31 km |
| Eve | 10 | 99.91 km | 100.27 km | between 99.91 km and 100.27 km |
| Gilly | 10 | 100.00 km | 100.31 km | between 100.00 km and 100.31 km |
| Duna | 9 | 99.94 km | 100.34 km | between 99.94 km and 100.34 km |
| Ike | 11 | 100.00 km | 100.31 km | between 100.00 km and 100.31 km |
| Dres | 11 | 100.00 km | 100.31 km | between 100.00 km and 100.31 km |
| Laythe | 9 | 99.94 km | 100.34 km | between 99.94 km and 100.34 km |
| Vall | 11 | 100.00 km | 100.31 km | between 100.00 km and 100.31 km |
| Tylo | 11 | 100.00 km | 100.31 km | between 100.00 km and 100.31 km |
| Bop | 11 | 100.00 km | 100.31 km | between 100.00 km and 100.31 km |
| Pol | 11 | 100.00 km | 100.31 km | between 100.00 km and 100.31 km |
| Eeloo | 11 | 100.00 km | 100.31 km | between 100.00 km and 100.31 km |

In Real Solar System:

| body | readings | highest read *Rotating* | lowest read *Inertial* | KSP turns the body from |
|---|---|---|---|---|
| Earth | 11 | 144.77 km | 145.05 km | between 144.77 km and 145.05 km |
| Moon | 11 | 99.69 km | 100.00 km | between 99.69 km and 100.00 km |
| Mercury | 11 | 99.69 km | 100.00 km | between 99.69 km and 100.00 km |
| Venus | 1 | none | 147.00 km | at 147.00 km already, its lowest reading |
| Mars | 1 | none | 127.00 km | at 127.00 km already, its lowest reading |
| Phobos | 2 | 38.00 km | none | never: still rotating at 38.00 km |
| Deimos | 2 | 38.00 km | none | never: still rotating at 38.00 km |
| Vesta | 9 | 99.84 km | 100.31 km | between 99.84 km and 100.31 km |
| Ceres | 11 | 99.69 km | 100.00 km | between 99.69 km and 100.00 km |
| Io | 11 | 99.69 km | 100.00 km | between 99.69 km and 100.00 km |
| Europa | 11 | 99.69 km | 100.00 km | between 99.69 km and 100.00 km |
| Ganymede | 11 | 99.69 km | 100.00 km | between 99.69 km and 100.00 km |
| Callisto | 11 | 99.69 km | 100.00 km | between 99.69 km and 100.00 km |
| Mimas | 11 | 99.69 km | 100.00 km | between 99.69 km and 100.00 km |
| Enceladus | 11 | 99.69 km | 100.00 km | between 99.69 km and 100.00 km |
| Tethys | 11 | 99.69 km | 100.00 km | between 99.69 km and 100.00 km |
| Dione | 11 | 99.69 km | 100.00 km | between 99.69 km and 100.00 km |
| Rhea | 11 | 99.69 km | 100.00 km | between 99.69 km and 100.00 km |
| Titan | 1 | none | 602.00 km | at 602.00 km already, its lowest reading |
| Iapetus | 11 | 99.69 km | 100.00 km | between 99.69 km and 100.00 km |
| Miranda | 11 | 99.69 km | 100.00 km | between 99.69 km and 100.00 km |
| Ariel | 11 | 99.69 km | 100.00 km | between 99.69 km and 100.00 km |
| Umbriel | 11 | 99.69 km | 100.00 km | between 99.69 km and 100.00 km |
| Titania | 11 | 99.69 km | 100.00 km | between 99.69 km and 100.00 km |
| Oberon | 11 | 99.69 km | 100.00 km | between 99.69 km and 100.00 km |
| Triton | 1 | none | 112.00 km | at 112.00 km already, its lowest reading |
| Pluto | 1 | none | 112.00 km | at 112.00 km already, its lowest reading |
| Charon | 11 | 99.69 km | 100.00 km | between 99.69 km and 100.00 km |

With Outer Planets Mod:

| body | readings | highest read *Rotating* | lowest read *Inertial* | KSP turns the body from |
|---|---|---|---|---|
| Kerbin | 10 | 99.84 km | 100.12 km | between 99.84 km and 100.12 km |
| Hale | 3 | 33.00 km | none | never: still rotating at 33.00 km |
| Ovok | 3 | 65.00 km | none | never: still rotating at 65.00 km |
| Eeloo | 11 | 100.00 km | 100.31 km | between 100.00 km and 100.31 km |
| Slate | 11 | 100.00 km | 100.31 km | between 100.00 km and 100.31 km |
| Tekto | 10 | 99.65 km | 100.03 km | between 99.65 km and 100.03 km |
| Polta | 11 | 100.00 km | 100.39 km | between 100.00 km and 100.39 km |
| Priax | 11 | 100.00 km | 100.39 km | between 100.00 km and 100.39 km |
| Wal | 11 | 100.00 km | 100.31 km | between 100.00 km and 100.31 km |
| Tal | 9 | 99.69 km | 100.16 km | between 99.69 km and 100.16 km |
| Thatmo | 11 | 99.73 km | 100.02 km | between 99.73 km and 100.02 km |
| Nissee | 11 | 100.00 km | 100.31 km | between 100.00 km and 100.31 km |
| Plock | 11 | 100.00 km | 100.31 km | between 100.00 km and 100.31 km |
| Karen | 11 | 100.00 km | 100.31 km | between 100.00 km and 100.31 km |

- **no body turns lower than about 100 km.** Every solid body without an atmosphere turns from about 100 km, and so
  do Kerbin, Eve, Duna, Laythe and Tekto, whose atmosphere ends lower; Earth in Real Solar System turns from 145 km;
- **a body with an atmosphere never turns below its top**: KSP does not let that altitude go lower
  (`CelestialBody.SetupConstants`). Venus, Mars, Titan, Triton and Pluto in Real Solar System, whose atmosphere ends
  at 145, 125, 600 and 110 km, were already inertial at their first reading, 2 km above it;
- **the smallest moons never turn while a craft is around them**: on Phobos and Deimos in Real Solar System, Hale and
  Ovok in Outer Planets Mod, the world still turns at the edge of their sphere of influence, past which the craft is
  around their planet.

Real Solar System loads asteroids from farther away than stock, craft by craft (its `Harmony/Vessel.cs`); the ranges
every other craft gets, which this fix reads, stay as they are.

## With this mod

This fix at `logLevel = Debug` for its Statics fix, so that `KSP.log` says each time it takes a static out of its
sphere or puts it back. The three tables are the same as without it, to the line. On the runway, this fix takes the
KSC out of its sphere (on Earth, the KSC and the tracking station of Cape Canaveral); the first orbit, 72 km over
Kerbin or 142 km over Earth, takes the rover out of their reach, and they are back under their sphere before KSP
turns a body. With Outer Planets Mod, the rover put 15 km over Hale has the Randolith within reach, which this fix takes
out while KSP turns the world with Hale, and puts back once the rover is around Ovok.

Every *Set Orbit* writes `setting new dominant body` in `KSP.log`, then `Reference Frame: Rotating` when the craft is
below the altitude where KSP turns the body (`FlightGlobals.PrepForOrbitSet`, `PostOrbitSet`): read with the lines of
this fix, they give, at each reading, the frame and the statics out of their sphere. At no reading, on any of the
three systems, is a static out of its sphere while KSP turns its body, whether the frame is inertial or the craft is
around another body; and no static is taken out while it does.

## What the results show

No craft that brings a static within this fix's reach is ever high enough for KSP to turn the body: the lowest
altitude where it does, some 100 km, is more than three times the 30.25 km where this fix puts a static back. The code
of this fix that turns a static with its body never runs on stock, in Real Solar System or with Outer Planets Mod.

## Why that altitude is so high

It has to be: KSP never turns the terrain quads of the highest level. It keeps them out of the sphere, as this fix
does with a static, and only ever moves them along (`PQ.FastUpdateSubQuadsPosition`), or places them again without
touching how they are turned (`PQ.PreciseUpdateSubQuadsPosition`). Were KSP to turn the body while they are there,
they would stay as they were while the rest of the body turned, and the ground would tear apart. KSP keeps the world
turning with the body as long as the craft is low enough for them to exist. A body set to turn lower is therefore no
way to test this fix: stock breaks first. Kopernicus can set that altitude for a body; with it installed, this
ModuleManager patch makes KSP turn the Mun from 5 km up:

```
@Kopernicus:AFTER[Kopernicus]
{
	@Body[Mun]
	{
		@Properties
		{
			inverseRotThresholdAltitude = 5000
		}
	}
}
```

![The ground of the Mun torn apart between two quads](../../imgs/non-regression/stock/a-static-turning-with-its-body/the-mun-turning-from-5-km.jpg)

*Played by hand, an illustration the scripts below do not play: KSP 1.12.5 with Harmony, ModuleManager, KSP
Community Fixes 1.41.1, Kopernicus 248 and the patch above, KSP Diag - Floating Origin at the top, without this fix: a
craft moved from orbit to orbit of the Mun with Set Orbit, 8, 5.2 and 5.05 km up for a few seconds each, where KSP
turns the Mun, then 4.95 and 4.8 km up, where it turns the world again; the game paused at 4.8 km.*

## Played by a script

The test is played by scripts, through [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer): no AI,
nothing but Python 3 and the command line of [CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They
change the KSP install the environment variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under
`saves/`), and ask first: a clean stock install, kept for the tests, is best. They start KSP and quit it themselves.
In [`ksp-auto-tests/ground/statics/automation/`](../../../../../ksp-auto-tests/ground/statics/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox games `statics`, `statics-rss` and `statics-opm`, with no craft in them, and the rover put into their `Ships/VAB` | `_setup` | `python setup.py --step 1` |
| The install: on the stock system, in Real Solar System or with Outer Planets Mod, without this mod, or with it, its Statics fix at `logLevel = Debug`; the `persistent.sfs` of the game written anew | `a-static-turning-with-its-body` | `python setup.py --install stock` (or `fix`, `rss-stock`, `rss-fix`, `opm-stock`, `opm-fix`) |
| The test, on the same install | `a-static-turning-with-its-body` | `python run.py --install stock --log stock.log.gz > stock.txt` |

`opm-stock` and `opm-fix` hold the mods of the other pages' `stock` and `fix`, Outer Planets Mod and what it
requires, for a sandbox game of their own. `run.py` launches the rover, moves it from orbit to orbit and reads the
frame through KSP-Util-MCPServer, and prints a raw log: one section per body, one line per reading of the game. From
it and the `KSP.log` of the session, `extract.py` writes the table of this page for the system of the install, and
`validate.py --install stock` (or the other five) checks what this page says of it, one PASS or FAIL per claim: the
rover landed on the runway, every body of the system read in order, each reading around its body with the frame read;
on each body, KSP never turning the body below 30.25 km, and the search down to half a kilometre; a *Set Orbit* in
`KSP.log` for each reading, giving the frame KSP Diag - Floating Origin read; no warning of this fix, and no error or
exception with it in its stack; and, with this mod, the statics within reach of the runway taken out as the flight
begins, no static out of its sphere at any reading while KSP turns its body, and none taken out while it does. The
altitude where KSP turns each body is shown, not judged. Each script tells how to run it.

The rover, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/statics/non-regression/stock/a-static-turning-with-its-body/`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/a-static-turning-with-its-body/):

- the rover: [`Diag2-Rover.craft`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/a-static-turning-with-its-body/Diag2-Rover.craft);
- on the stock system, without this mod: [`stock.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/a-static-turning-with-its-body/stock.txt),
  [`stock.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/a-static-turning-with-its-body/stock.log.gz);
- on the stock system, with this mod: [`fix.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/a-static-turning-with-its-body/fix.txt),
  [`fix.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/a-static-turning-with-its-body/fix.log.gz);
- in Real Solar System, without this mod: [`rss-stock.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/a-static-turning-with-its-body/rss-stock.txt),
  [`rss-stock.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/a-static-turning-with-its-body/rss-stock.log.gz);
- in Real Solar System, with this mod: [`rss-fix.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/a-static-turning-with-its-body/rss-fix.txt),
  [`rss-fix.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/a-static-turning-with-its-body/rss-fix.log.gz);
- with Outer Planets Mod, without this mod: [`opm-stock.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/a-static-turning-with-its-body/opm-stock.txt),
  [`opm-stock.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/a-static-turning-with-its-body/opm-stock.log.gz);
- with Outer Planets Mod, with this mod: [`opm-fix.txt`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/a-static-turning-with-its-body/opm-fix.txt),
  [`opm-fix.log.gz`](../../../../../ksp-auto-tests/ground/statics/non-regression/stock/a-static-turning-with-its-body/opm-fix.log.gz).
