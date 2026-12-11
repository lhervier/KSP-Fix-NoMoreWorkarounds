# The scatter holders

Part of [No More Workarounds](../../../../../README.md#ground), [Scatter](../../README.md#non-regression-tests): one
non-regression test, on stock.

**Status: checked with this mod as installed, no problem — every tree and every tuft of grass comes back where it
stood, once its holder has been through its pool.** The scatter fix, on by default, hangs each holder of terrain
scatter from its own quad, and hangs it back in its pool's container when the quad is destroyed
([The fix: the scatter](../../the-fix.md)). A holder hung back wrong would draw the whole scatter of a quad away from
its ground, hundreds of metres off; a holder lost would leave a quad bare. On stock, one tree of home does not come
back: not a holder, but [the scatter density](../../../scatter-density/README.md), which this mod fixes too.

The test is played on stock and with this mod as installed, its scatter fix and its scatter density fix on, in an
install with [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most players run:
KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1,
[KSP Diag - Scatter](https://github.com/lhervier/KSP-Diag-Scatter), the instrument, and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. *On stock* means that
install without this mod.

## What stock does with the holders

Read in the stock code: stock relies neither on the hierarchy nor on where a holder hangs.

- **The pool** is kept in two lists of the scatter, `cacheAssigned` and `cacheUnassigned`, not in the
  hierarchy; a holder in use is released by the `onDestroy` delegates of its quad, before the quad goes to
  the PQS cache.
- **A holder is shown and hidden** with `obj.SetActive`, a quad with `meshRenderer.enabled`, so the
  holder does not inherit anything from the quad's object.
- **When a collision or a raycast hits the ground**, stock asks the object hit whether it is a quad
  (`GetComponent<PQ>()` in `Part`, `ModuleWheelDamage`, `ModuleDeployableSolarPanel`,
  `ModuleGroundSciencePart`), not its parents: a holder or an object of scatter hanging from a quad is not
  taken for the ground.

## The protocol

[KSP Diag - Scatter](https://github.com/lhervier/KSP-Diag-Scatter) lists the ten objects of scatter nearest to a
craft, the nearest first, each named after its terrain quad, its kind and its rank among the objects of its quad, with
how high it stands against the ground right under it. Stock grows the scatter of a quad from a seed: the same object
comes back under the same name, at the same place, every time its quad is built, whatever holder its pool hands out.

The save `scatter-the-scatter-holders`: a single Mk1 command pod landed on Kerbin, about 8 km north-west of the KSC,
where the scatter is grass and trees. In a sandbox game, terrain scatter on (*Settings → Graphics → Terrain
Scatters*), the window of Diag Scatter open (`Alt+F6`), load the save, then with *Set Position* of the cheat menu
(`Alt+F12`) put the pod down four times, and note the list of the nearest objects each time, once it stops changing:

1. **home**, where the pod stands, its latitude and longitude as the save gives them;
2. **the plateau**, latitude 0.86°, longitude −78.84°, a grassy plateau in the mountains about 40 km west;
3. **home** again;
4. **the plateau** again.

Each move takes the pod far enough for stock to destroy the terrain quads it leaves, handing their holders back to
their pools, and to build the quads where it lands, with holders taken from those pools. At the second visit of each
point, the objects of the first must all be back, each as high against the ground as before.

## The visits

### On stock

| visit | where | pod at (latitude, longitude) | objects listed | the nearest, from the pod (m) | kinds |
|---|---|---|---|---|---|
| 1 | home | 0.26965, -75.27827 | 10 | 84.0 | 9 `Grass00`, 1 `Tree00` |
| 2 | the plateau | 0.86000, -78.84000 | 10 | 31.0 | 10 `Grass00` |
| 3 | home | 0.26965, -75.27827 | 10 | 84.0 | 10 `Grass00` |
| 4 | the plateau | 0.86000, -78.84000 | 10 | 31.0 | 10 `Grass00` |

#### Home: the objects of the first visit

| object | first visit, from the pod (m) | second visit | above the ground, change (mm) |
|---|---|---|---|
| `Kerbin Zn3010000130 / Grass00 #73` | 84.0 | found, 84.0 m | 0.000 |
| `Kerbin Zn3010000130 / Grass00 #26` | 85.8 | found, 85.8 m | 0.000 |
| `Kerbin Zn3010000130 / Grass00 #37` | 91.2 | found, 91.2 m | 0.000 |
| `Kerbin Zn3010000130 / Grass00 #36` | 141.3 | found, 141.3 m | 0.000 |
| `Kerbin Zn3010000130 / Grass00 #5` | 144.6 | found, 144.6 m | 0.000 |
| `Kerbin Zn3010000130 / Grass00 #94` | 156.1 | found, 156.1 m | 0.000 |
| `Kerbin Zn3010000130 / Grass00 #10` | 161.1 | found, 161.2 m | 0.000 |
| `Kerbin Zn3010000130 / Tree00 #1` | 171.9 | gone | none |
| `Kerbin Zn3010000130 / Grass00 #7` | 171.1 | found, 171.1 m | 0.000 |
| `Kerbin Zn3010000130 / Grass00 #101` | 174.0 | found, 174.0 m | 0.000 |

#### The plateau: the objects of the first visit

| object | first visit, from the pod (m) | second visit | above the ground, change (mm) |
|---|---|---|---|
| `Kerbin Zn3001100323 / Grass00 #58` | 31.0 | found, 31.0 m | 0.057 |
| `Kerbin Zn3001100322 / Grass00 #45` | 85.8 | found, 85.8 m | 0.020 |
| `Kerbin Zn3001100323 / Grass00 #41` | 95.6 | found, 95.6 m | 0.004 |
| `Kerbin Zn3001100322 / Grass00 #24` | 102.0 | found, 102.0 m | 0.003 |
| `Kerbin Zn3001100323 / Grass00 #38` | 102.9 | found, 102.9 m | 0.044 |
| `Kerbin Zn3001100323 / Grass00 #80` | 113.0 | found, 113.0 m | 0.006 |
| `Kerbin Zn3001100323 / Grass00 #43` | 142.1 | found, 142.1 m | 0.024 |
| `Kerbin Zn3001100323 / Grass00 #46` | 170.1 | found, 170.1 m | 0.062 |
| `Kerbin Zn3001100323 / Grass00 #53` | 194.6 | found, 194.6 m | 0.048 |
| `Kerbin Zn3001100323 / Grass00 #64` | 196.7 | found, 196.7 m | 0.049 |

**One tree of home does not come back**, `Tree00 #1`; the nineteen other objects do, each within 0.062 mm of where it
stood against the ground. Stock carries what the beaches near home take off the trees to the quads it builds next,
and the quad of that tree pays for them ([The culprit: the scatter density](../../../scatter-density/the-culprit.md)):
a matter of how many trees grow, not of where its holders hang.

### This mod as installed

| visit | where | pod at (latitude, longitude) | objects listed | the nearest, from the pod (m) | kinds |
|---|---|---|---|---|---|
| 1 | home | 0.26965, -75.27827 | 10 | 84.0 | 9 `Grass00`, 1 `Tree00` |
| 2 | the plateau | 0.86000, -78.84000 | 10 | 31.0 | 8 `Grass00`, 2 `Tree00` |
| 3 | home | 0.26965, -75.27827 | 10 | 84.0 | 9 `Grass00`, 1 `Tree00` |
| 4 | the plateau | 0.86000, -78.84000 | 10 | 31.0 | 8 `Grass00`, 2 `Tree00` |

#### Home: the objects of the first visit

| object | first visit, from the pod (m) | second visit | above the ground, change (mm) |
|---|---|---|---|
| `Kerbin Zn3010000130 / Grass00 #73` | 84.0 | found, 84.0 m | 0.003 |
| `Kerbin Zn3010000130 / Grass00 #26` | 85.8 | found, 85.8 m | 0.001 |
| `Kerbin Zn3010000130 / Grass00 #37` | 91.2 | found, 91.2 m | 0.000 |
| `Kerbin Zn3010000130 / Grass00 #36` | 141.3 | found, 141.3 m | 0.000 |
| `Kerbin Zn3010000130 / Grass00 #5` | 144.6 | found, 144.6 m | 0.000 |
| `Kerbin Zn3010000130 / Grass00 #94` | 156.1 | found, 156.1 m | 0.000 |
| `Kerbin Zn3010000130 / Grass00 #10` | 161.1 | found, 161.2 m | 0.001 |
| `Kerbin Zn3010000130 / Tree00 #1` | 171.9 | found, 171.8 m | 0.000 |
| `Kerbin Zn3010000130 / Grass00 #7` | 171.1 | found, 171.1 m | 0.000 |
| `Kerbin Zn3010000130 / Grass00 #101` | 174.0 | found, 174.0 m | 0.002 |

#### The plateau: the objects of the first visit

| object | first visit, from the pod (m) | second visit | above the ground, change (mm) |
|---|---|---|---|
| `Kerbin Zn3001100323 / Grass00 #58` | 31.0 | found, 31.0 m | 0.102 |
| `Kerbin Zn3001100323 / Tree00 #13` | 62.4 | found, 62.4 m | 0.083 |
| `Kerbin Zn3001100322 / Grass00 #45` | 85.8 | found, 85.8 m | 0.005 |
| `Kerbin Zn3001100323 / Grass00 #41` | 95.6 | found, 95.6 m | 0.059 |
| `Kerbin Zn3001100322 / Grass00 #24` | 102.0 | found, 102.0 m | 0.004 |
| `Kerbin Zn3001100323 / Grass00 #38` | 102.9 | found, 102.9 m | 0.060 |
| `Kerbin Zn3001100323 / Grass00 #80` | 113.0 | found, 113.0 m | 0.097 |
| `Kerbin Zn3001100323 / Grass00 #43` | 142.1 | found, 142.1 m | 0.082 |
| `Kerbin Zn3001100323 / Grass00 #46` | 170.1 | found, 170.1 m | 0.067 |
| `Kerbin Zn3001100323 / Tree00 #14` | 176.3 | found, 176.3 m | 0.116 |

**Every object comes back**, the twenty of them, each within 0.116 mm of where it stood against the ground: no holder
is lost, none is hung back on the wrong quad, and the tree that stock loses grows again, the scatter density fix on.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/scatter/automation/`](../../../../../ksp-auto-tests/ground/scatter/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `scatter`, and the saves made by hand put into it | `_setup` | `python setup.py` |
| The install: on stock, or with this mod | `the-scatter-holders` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `the-scatter-holders` | `python run.py --install stock --log holders-stock.log.gz > holders-stock.txt` |

`run.py` puts the pod down four times, as *Set Position* does, and at each visit waits for the list of the nearest
objects to name the same objects three seconds in a row; it prints a raw log, one section per visit. From it and the
`KSP.log` of the session, `extract.py` writes the tables of this page, and `validate.py --install stock` (or `fix`)
checks what this page says of them, one PASS or FAIL per claim: four visits, the pod put down and the list read at
each, the second visit of each point within 5 m of the first, ten objects listed at the first; on stock, that some
object of home is gone at the second visit, and that every object found again stands within 100 mm of where it stood
against the ground; with this mod, that every object of both points is found again, within 1 mm. Each script tells how
to run it. A run takes about two minutes.

The save, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/scatter/non-regression/stock/the-scatter-holders/`](../../../../../ksp-auto-tests/ground/scatter/non-regression/stock/the-scatter-holders/):

- the save: [`scatter-the-scatter-holders.sfs.zip`](../../../../../ksp-auto-tests/ground/scatter/non-regression/stock/the-scatter-holders/scatter-the-scatter-holders.sfs.zip), the same as
  [the loading page's](../../checking/loading.md);
- on stock: [`holders-stock.txt`](../../../../../ksp-auto-tests/ground/scatter/non-regression/stock/the-scatter-holders/holders-stock.txt), [`holders-stock.log.gz`](../../../../../ksp-auto-tests/ground/scatter/non-regression/stock/the-scatter-holders/holders-stock.log.gz);
- this mod as installed: [`holders-fix.txt`](../../../../../ksp-auto-tests/ground/scatter/non-regression/stock/the-scatter-holders/holders-fix.txt), [`holders-fix.log.gz`](../../../../../ksp-auto-tests/ground/scatter/non-regression/stock/the-scatter-holders/holders-fix.log.gz).
