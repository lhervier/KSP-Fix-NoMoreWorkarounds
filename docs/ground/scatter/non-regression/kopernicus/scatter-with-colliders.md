# Kopernicus: scatter with colliders

Part of [No More Workarounds](../../../../../README.md#ground), [Scatter](../../README.md#non-regression-tests): one
non-regression test, on Kopernicus.

**Status: checked with this mod as installed, no problem — the rock a craft hits is the rock its pilot sees.** Stock
scatter has no collider, but Kopernicus can give it one: Kopernicus with the
[Stock Scatter Collider Enabler Patch](https://github.com/Poodmund/Stock-Scatter-Collider-Enabler-Patch), both on
CKAN, do. The offset described in [The culprit: the scatter](../../the-culprit.md) then stops being visual: the
physics engine is handed the position of each object, while the pilot sees what is drawn from its holder's matrix, and
those are the two numbers that round differently. On stock, the collider of an object stands up to 9 cm off the
object drawn, another way at every load; with this mod, within a few hundredths of a millimetre. Kopernicus replaces
the stock scatter holder with its own subclass, `PQSMod_KopernicusLandClassScatterQuad`, which is the one measured
here.

The test is played without this mod and with it as installed, its scatter fix on, in an install with
[KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most players run: KSP 1.12.5 with
Harmony, ModuleManager, KSP Community Fixes 1.41.1, [Kopernicus](https://github.com/Kopernicus/Kopernicus) (assembly
1.0.257), ModularFlightIntegrator 1.3.0.0 and KSPTextureLoader 1.0.47, which it requires, the Stock Scatter Collider
Enabler Patch, [KSP Diag - Scatter](https://github.com/lhervier/KSP-Diag-Scatter), the instrument, and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. *On stock* means that
install without this mod. With this mod's scatter fix turned off, its terrain fix alone, the gap narrows a little and
stays: [the limit *The scatter*](../../limits/stock/the-scatter.md).

## The protocol

[KSP Diag - Scatter](https://github.com/lhervier/KSP-Diag-Scatter) lists the ten objects of scatter nearest to the
craft, each named after its terrain quad, its kind and its rank among the objects of its quad: stock grows the scatter
of a quad from a seed, so the same object comes back under the same name at every load. For an object with a collider,
its line gives where the physics engine holds that collider against where the object is drawn, the centre of the same
box on both sides: *up*, along the vertical, positive when the collider stands above the object one sees, and
*across*, what is left ([its page](https://github.com/lhervier/KSP-Diag-Scatter/blob/main/docs/what-it-measures.md#7-the-collider-of-each-object)).
It also gives its root point, where the origin of its model is drawn, from the centre of the body.

The Stock Scatter Collider Enabler Patch is a single config file that asks Kopernicus to give every stock object of
scatter a collision mesh of its own shape, on most stock bodies. Its own version file says KSP 1.8 to 1.11, but it
holds no code, and it works on 1.12.5. Kopernicus needs ModularFlightIntegrator and KSPTextureLoader: without the
second, KSP loads Kopernicus without running it (`KSP.log`: *has not met dependency 'KSPTextureLoader'*), and no
object has a collider.

The save `scatter-scatter-with-colliders`: a Mk1 command pod landed in a desert of Kerbin (latitude −5.6080°,
longitude −143.5447°), with Jebediah out on EVA, standing on a boulder next to it. It was made with the scatter at full
density, and that boulder grows at no other: *Settings → Graphics → Terrain Scatters* on, density at 100 %
(`PLANET_SCATTER_FACTOR = 1`; the other tests of the scatter play it at half). In a sandbox game, the window of Diag
Scatter open (`Alt+F6`), load the save six times; after each load, once the list of the nearest objects stops
changing, press *Pin*, then *Record*, on each object with a collider.

## The gap between an object and its collider

Six loads, the same ten objects with a collider listed at each: the boulder under Jebediah, 3 m from him, another
boulder, and eight cactus, up to 672 m away.

### On stock

#### Over every reading

| readings | *up* | *up*, root mean square | *across*, at most |
|---|---|---|---|
| 60 | -94.399 to +82.262 mm | 40.318 mm | 60.346 mm |

#### Load by load

| load | objects with a collider | *up* (mm) | largest *across* (mm) |
|---|---|---|---|
| 1 | 10 | -94.399 to +69.453 | 60.346 |
| 2 | 10 | -36.056 to +44.896 | 35.935 |
| 3 | 10 | -65.491 to +30.771 | 44.691 |
| 4 | 10 | -45.139 to +82.262 | 55.408 |
| 5 | 10 | -45.726 to +60.907 | 47.261 |
| 6 | 10 | -71.348 to +70.658 | 30.861 |

#### Object by object

| object | loads | from the kerbal, first load (m) | *up* (mm) | largest *across* (mm) | root point, range over the loads (mm) |
|---|---|---|---|---|---|
| `Kerbin Xn0131000203 / boulder #0` | 6 | 2.8 | -78.669 to +15.362 | 30.861 | 108.947 |
| `Kerbin Xn0131000203 / cactus #1` | 6 | 72.6 | -62.193 to +29.233 | 46.426 | 156.726 |
| `Kerbin Xn0131000203 / cactus #2` | 6 | 92.6 | -60.970 to +26.779 | 31.258 | 158.539 |
| `Kerbin Xn0131000203 / cactus #3` | 6 | 250.6 | -42.502 to +45.352 | 35.935 | 140.556 |
| `Kerbin Xn0131000221 / boulder #0` | 6 | 298.2 | -36.056 to +82.262 | 22.428 | 148.141 |
| `Kerbin Xn0131000203 / cactus #0` | 6 | 443.7 | -45.139 to +60.907 | 33.054 | 147.873 |
| `Kerbin Xn0131000212 / cactus #1` | 6 | 509.6 | -12.137 to +54.725 | 60.346 | 172.939 |
| `Kerbin Xn0131000212 / cactus #3` | 6 | 648.3 | -71.348 to +44.896 | 31.187 | 201.279 |
| `Kerbin Xn0131000203 / cactus #4` | 6 | 650.0 | -94.399 to +16.283 | 31.601 | 211.305 |
| `Kerbin Xn0131000202 / cactus #0` | 6 | 671.5 | -44.647 to +70.658 | 55.408 | 193.578 |

**The collider of every object stands centimetres off the object drawn, another way at every load**: *up* from −94.4
to +82.3 mm, *across* up to 60.3 mm. The boulder Jebediah stands on reads from −78.7 to +15.4 mm: his boots sink into
the rock at one load and stand clear of it at the next. Every object is drawn elsewhere at every load, its root point
109 to 211 mm apart over the six.

### This mod as installed

#### Over every reading

| readings | *up* | *up*, root mean square | *across*, at most |
|---|---|---|---|
| 60 | -0.015 to +0.029 mm | 0.010 mm | 0.032 mm |

#### Load by load

| load | objects with a collider | *up* (mm) | largest *across* (mm) |
|---|---|---|---|
| 1 | 10 | -0.015 to +0.022 | 0.032 |
| 2 | 10 | -0.015 to +0.017 | 0.030 |
| 3 | 10 | -0.003 to +0.015 | 0.032 |
| 4 | 10 | -0.011 to +0.029 | 0.031 |
| 5 | 10 | -0.015 to 0.000 | 0.030 |
| 6 | 10 | -0.010 to +0.026 | 0.015 |

#### Object by object

| object | loads | from the kerbal, first load (m) | *up* (mm) | largest *across* (mm) | root point, range over the loads (mm) |
|---|---|---|---|---|---|
| `Kerbin Xn0131000203 / boulder #0` | 6 | 2.9 | -0.006 to +0.022 | 0.011 | 0.020 |
| `Kerbin Xn0131000203 / cactus #1` | 6 | 72.6 | -0.012 to +0.026 | 0.012 | 0.010 |
| `Kerbin Xn0131000203 / cactus #2` | 6 | 92.6 | -0.010 to +0.010 | 0.015 | 0.013 |
| `Kerbin Xn0131000203 / cactus #3` | 6 | 250.6 | -0.006 to +0.006 | 0.008 | 0.021 |
| `Kerbin Xn0131000221 / boulder #0` | 6 | 298.2 | -0.015 to +0.007 | 0.031 | 0.013 |
| `Kerbin Xn0131000203 / cactus #0` | 6 | 443.7 | -0.002 to +0.002 | 0.015 | 0.024 |
| `Kerbin Xn0131000212 / cactus #1` | 6 | 509.6 | 0.000 to +0.007 | 0.007 | 0.028 |
| `Kerbin Xn0131000212 / cactus #3` | 6 | 648.3 | -0.007 to +0.015 | 0.030 | 0.012 |
| `Kerbin Xn0131000203 / cactus #4` | 6 | 650.0 | -0.015 to +0.029 | 0.008 | 0.018 |
| `Kerbin Xn0131000202 / cactus #0` | 6 | 671.5 | -0.011 to +0.007 | 0.032 | 0.013 |

**Every collider is on its object**, within 0.029 mm up and 0.032 mm across, and every object is drawn at the same
place at every load, its root point within 0.028 mm.

## What Kopernicus does with the holders

Read in its source. Kopernicus is the only mod read that uses the holders, and the scatter fix moves them
([Other mods that look for the holders](../../the-fix.md#other-mods-that-look-for-the-holders)).
It reaches them through the scatter (`scatterParent`, which the scatter fix reads at every call, and the
pool), not through the hierarchy, and reaches the objects of a holder through the holder's own children,
which follow it. Its lethal and heat emitting scatter computes world positions from the holder's matrix
and positions in the quad's frame, which the scatter fix makes exact. Its optional scatter colliders end
up below the quad: they are the ones measured above, and the fix brings each of them onto the object it
belongs to. Stock's `GetComponent<PQ>()` still finds no quad on them, which is what the instrument relies
on to tell the ground from a rock when it casts a ray at them.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/scatter/automation/`](../../../../../ksp-auto-tests/ground/scatter/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `scatter-kopernicus`, and the save put into it | `_setup` | `python setup.py` |
| The install: Kopernicus and the patch, without this mod or with it; the scatter at full density | `scatter-with-colliders` | `python setup.py --install kopernicus-stock` (or `kopernicus-fix`) |
| The protocol, on the same install | `scatter-with-colliders` | `python run.py --install kopernicus-stock --log colliders-kopernicus-stock.log.gz > colliders-kopernicus-stock.txt` |

Kopernicus, what it requires and the patch are installed at their latest version on CKAN; the versions of a run are
read from its `KSP.log`. `run.py` loads the save six times, waits each time for the list of the nearest objects to
name the same objects three seconds in a row, then pins and records each one with a collider; it prints a raw log, one
section per load. From it and the `KSP.log` of the session, `extract.py` writes the tables of this page, and
`validate.py --install kopernicus-stock` (or `kopernicus-fix`) checks what this page says of them, one PASS or FAIL per
claim: Kopernicus and what it requires loaded, the patch applied, six loads, some object with a collider listed and
recorded at each, every one of them at every load; on stock, that some collider stands more than 10 mm off its object
and that every object is drawn more than 10 mm apart over the loads; with this mod, that every collider is within
0.1 mm of its object, up and across, and every object drawn at the same place within 0.5 mm. Each script tells how to
run it. A run takes about three minutes.

The save, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/scatter/non-regression/kopernicus/scatter-with-colliders/`](../../../../../ksp-auto-tests/ground/scatter/non-regression/kopernicus/scatter-with-colliders/):

- the save: [`scatter-scatter-with-colliders.sfs.zip`](../../../../../ksp-auto-tests/ground/scatter/non-regression/kopernicus/scatter-with-colliders/scatter-scatter-with-colliders.sfs.zip);
- on stock: [`colliders-kopernicus-stock.txt`](../../../../../ksp-auto-tests/ground/scatter/non-regression/kopernicus/scatter-with-colliders/colliders-kopernicus-stock.txt), [`colliders-kopernicus-stock.log.gz`](../../../../../ksp-auto-tests/ground/scatter/non-regression/kopernicus/scatter-with-colliders/colliders-kopernicus-stock.log.gz);
- this mod as installed: [`colliders-kopernicus-fix.txt`](../../../../../ksp-auto-tests/ground/scatter/non-regression/kopernicus/scatter-with-colliders/colliders-kopernicus-fix.txt), [`colliders-kopernicus-fix.log.gz`](../../../../../ksp-auto-tests/ground/scatter/non-regression/kopernicus/scatter-with-colliders/colliders-kopernicus-fix.log.gz).
