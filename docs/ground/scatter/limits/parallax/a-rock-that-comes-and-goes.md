# Parallax: a rock that comes and goes

Part of [No More Workarounds](../../../../../README.md#ground), [Scatter](../../README.md#limits-and-solutions): one
limit, on Parallax.

**Status: a limit, seen on the Mun — with Parallax as published (1.1.2), this mod alone does not keep its rocks
from coming and going from one load to the next. With a change to Parallax we proposed
([pull request #175](https://github.com/Gameslinx/Parallax-Continued/pull/175), not accepted yet), this mod does,
and so does [BurstPQS](https://github.com/Phantomical/BurstPQS).** Load the same save several times in a row,
with no time played in between: some rocks of
[Parallax Continued](https://github.com/Gameslinx/Parallax-Continued) grow at one load and not at the next, and a
craft parked on one of them finds a rock under it at some loads and bare ground at others.

## Two causes

Parallax decides whether each of its objects grows from the terrain quad it stands on: a noise, computed from
the direction of the quad's vertices from the center of the body, is checked against a threshold. An object
whose noise sits right next to that threshold grows or not depending on the last digits of that direction, and
two things change those digits at every load:

- **in Parallax**: it takes the center of the body from where the body is in the scene, in single precision. On
  the Mun that center is some 200 km away, where a float is only precise to 15.6 mm, and the body is not at the
  same place in the scene from one load to the next. Pull request #175 takes the center in the quad's own frame,
  in double precision: no mod can do that from outside Parallax;
- **in stock KSP**: the vertices of the quad themselves, which stock builds in single precision from where the
  body is in the scene: on the Mun they come back a few centimetres off from one load to the next. This mod's
  terrain fix builds the quad at the same place at every load ([the terrain fix](../../../terrain/README.md)); BurstPQS
  builds it in double precision.

With pull request #175 alone, on stock ground, the second cause is left: it takes both.

## The three saves

KSP 1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1, Parallax Continued 1.1.2 with its stock
textures (scatter 1.1.1, terrain 1.1.1, planet 1.0.3) and what it requires (Kopernicus among them), Deferred and
Shabby; this mod or not. Each save is a kerbal on EVA standing on a rock of the Mun: unzip it into the folder of a sandbox game,
load it, then load it again at once, a dozen times, and look at the rock under the kerbal. When the rock is not
there, the kerbal stands on the ground.

### The first cause: `rock-flips-mun-bob`

[`rock-flips-mun-bob.sfs.zip`](../../../../../ksp-auto-tests/ground/scatter/limits/parallax/a-rock-that-comes-and-goes/rock-flips-mun-bob.sfs.zip):
without this mod, with Parallax 1.1.2, the rock is missing at some loads; with pull request #175, it is there at
every load. With this mod and Parallax 1.1.2, it is there at every load too (48 of 48, below): loaded again at once, this save
does not show the first cause once the ground is fixed.

![Bob Kerman standing on a rock of the Mun, the same save loaded 24 times: the rock circled in red is missing at loads 1, 8, 10, 12, 14, 15 and 19, and Bob then stands on the ground](../../imgs/limits/parallax/a-rock-that-comes-and-goes/rock-flips-mun-bob.gif)

*KSP 1.12.5, Parallax 1.1.2 as published, without this mod: the same save loaded 24 times. The rock circled in red
is missing at loads 1, 8, 10, 12, 14, 15 and 19 (7 of 24): the kerbal then stands on the ground, a little lower.*

### The second cause: `rock-flips-stock-ground`

[`rock-flips-stock-ground.sfs.zip`](../../../../../ksp-auto-tests/ground/scatter/limits/parallax/a-rock-that-comes-and-goes/rock-flips-stock-ground.sfs.zip):
to load with pull request #175 installed (with Parallax 1.1.2 this rock never grows). Alone, the rock is missing at
some loads; with this mod, or with BurstPQS 1.0.36 instead, it is there at every load.

![Bob Kerman standing on another rock of the Mun, the same save loaded 24 times with pull request #175: the rock circled in red is missing at loads 5, 6, 11, 12, 13, 15, 18, 19 and 24, and Bob then stands on the ground](../../imgs/limits/parallax/a-rock-that-comes-and-goes/rock-flips-stock-ground.gif)

*KSP 1.12.5, Parallax 1.1.2 with pull request #175, without this mod: the same save loaded 24 times. The rock
circled in red is missing at loads 5, 6, 11, 12, 13, 15, 18, 19 and 24 (9 of 24): the kerbal then stands on the
ground, lower.*

### This mod alone is not enough: `rock-flips-nmw`

[`rock-flips-nmw.sfs.zip`](../../../../../ksp-auto-tests/ground/scatter/limits/parallax/a-rock-that-comes-and-goes/rock-flips-nmw.sfs.zip):
without this mod or with it, with Parallax 1.1.2, the rock is missing at some loads (below); with this mod and pull
request #175, it was there at all 24 loads.

![Bob Kerman standing on a rock of the Mun, the same save loaded 24 times with this mod: the rock circled in red is missing at loads 3, 5, 19 and 23, and Bob then stands on the ground](../../imgs/limits/parallax/a-rock-that-comes-and-goes/rock-flips-nmw.gif)

*KSP 1.12.5, Parallax 1.1.2 as published, with this mod: the same save loaded 24 times. The rock circled in red
is missing at loads 3, 5, 19 and 23 (4 of 24): the kerbal then stands on the ground, lower.*

## The solutions

- **Pull request #175 and this mod**: the rocks come back the same at every load. Until Parallax publishes the
  change, the pull request has to be built from its branch.
- **Pull request #175 and BurstPQS**: the same, with BurstPQS building the ground. With BurstPQS installed, this
  mod's terrain fix steps aside on the bodies it builds ([the terrain fix](../../../terrain/README.md)).

When Parallax publishes the change, this page will become a check of this mod on Parallax, and BurstPQS a
non-regression test.

## The rock under the kerbal, load by load

Both saves loaded 48 times each with nothing played in between, without this mod and with it, the colliders of
Parallax near the kerbal counted at each load: when the rock under him did not grow, there is one fewer.

### `rock-flips-mun-bob`

This mod holds its rock: without it, the rock is missing at some loads; with it, at none.

#### Without this mod

##### Over the loads

| loads | colliders of Parallax, at most | loads with the rock | loads without it | missing at loads |
|---|---|---|---|---|
| 48 | 6 | 35 | 13 | 1, 4, 9, 13, 17, 18, 26, 28, 37, 41, 43, 45, 46 |

<details>
<summary>Load by load</summary>

| load | colliders of Parallax | the rock |
|---|---|---|
| 1 | 5 | missing |
| 2 | 6 | there |
| 3 | 6 | there |
| 4 | 5 | missing |
| 5 | 6 | there |
| 6 | 6 | there |
| 7 | 6 | there |
| 8 | 6 | there |
| 9 | 5 | missing |
| 10 | 6 | there |
| 11 | 6 | there |
| 12 | 6 | there |
| 13 | 5 | missing |
| 14 | 6 | there |
| 15 | 6 | there |
| 16 | 6 | there |
| 17 | 5 | missing |
| 18 | 5 | missing |
| 19 | 6 | there |
| 20 | 6 | there |
| 21 | 6 | there |
| 22 | 6 | there |
| 23 | 6 | there |
| 24 | 6 | there |
| 25 | 6 | there |
| 26 | 5 | missing |
| 27 | 6 | there |
| 28 | 5 | missing |
| 29 | 6 | there |
| 30 | 6 | there |
| 31 | 6 | there |
| 32 | 6 | there |
| 33 | 6 | there |
| 34 | 6 | there |
| 35 | 6 | there |
| 36 | 6 | there |
| 37 | 5 | missing |
| 38 | 6 | there |
| 39 | 6 | there |
| 40 | 6 | there |
| 41 | 5 | missing |
| 42 | 6 | there |
| 43 | 5 | missing |
| 44 | 6 | there |
| 45 | 5 | missing |
| 46 | 5 | missing |
| 47 | 6 | there |
| 48 | 6 | there |

</details>

#### With this mod

##### Over the loads

| loads | colliders of Parallax, at most | loads with the rock | loads without it | missing at loads |
|---|---|---|---|---|
| 48 | 6 | 48 | 0 | none |

<details>
<summary>Load by load</summary>

| load | colliders of Parallax | the rock |
|---|---|---|
| 1 | 6 | there |
| 2 | 6 | there |
| 3 | 6 | there |
| 4 | 6 | there |
| 5 | 6 | there |
| 6 | 6 | there |
| 7 | 6 | there |
| 8 | 6 | there |
| 9 | 6 | there |
| 10 | 6 | there |
| 11 | 6 | there |
| 12 | 6 | there |
| 13 | 6 | there |
| 14 | 6 | there |
| 15 | 6 | there |
| 16 | 6 | there |
| 17 | 6 | there |
| 18 | 6 | there |
| 19 | 6 | there |
| 20 | 6 | there |
| 21 | 6 | there |
| 22 | 6 | there |
| 23 | 6 | there |
| 24 | 6 | there |
| 25 | 6 | there |
| 26 | 6 | there |
| 27 | 6 | there |
| 28 | 6 | there |
| 29 | 6 | there |
| 30 | 6 | there |
| 31 | 6 | there |
| 32 | 6 | there |
| 33 | 6 | there |
| 34 | 6 | there |
| 35 | 6 | there |
| 36 | 6 | there |
| 37 | 6 | there |
| 38 | 6 | there |
| 39 | 6 | there |
| 40 | 6 | there |
| 41 | 6 | there |
| 42 | 6 | there |
| 43 | 6 | there |
| 44 | 6 | there |
| 45 | 6 | there |
| 46 | 6 | there |
| 47 | 6 | there |
| 48 | 6 | there |

</details>

### `rock-flips-nmw`

This mod alone is not enough: its rock is missing at some loads, without this mod and with it.

#### Without this mod

##### Over the loads

| loads | colliders of Parallax, at most | loads with the rock | loads without it | missing at loads |
|---|---|---|---|---|
| 48 | 7 | 45 | 3 | 11, 14, 19 |

<details>
<summary>Load by load</summary>

| load | colliders of Parallax | the rock |
|---|---|---|
| 1 | 7 | there |
| 2 | 7 | there |
| 3 | 7 | there |
| 4 | 7 | there |
| 5 | 7 | there |
| 6 | 7 | there |
| 7 | 7 | there |
| 8 | 7 | there |
| 9 | 7 | there |
| 10 | 7 | there |
| 11 | 6 | missing |
| 12 | 7 | there |
| 13 | 7 | there |
| 14 | 6 | missing |
| 15 | 7 | there |
| 16 | 7 | there |
| 17 | 7 | there |
| 18 | 7 | there |
| 19 | 6 | missing |
| 20 | 7 | there |
| 21 | 7 | there |
| 22 | 7 | there |
| 23 | 7 | there |
| 24 | 7 | there |
| 25 | 7 | there |
| 26 | 7 | there |
| 27 | 7 | there |
| 28 | 7 | there |
| 29 | 7 | there |
| 30 | 7 | there |
| 31 | 7 | there |
| 32 | 7 | there |
| 33 | 7 | there |
| 34 | 7 | there |
| 35 | 7 | there |
| 36 | 7 | there |
| 37 | 7 | there |
| 38 | 7 | there |
| 39 | 7 | there |
| 40 | 7 | there |
| 41 | 7 | there |
| 42 | 7 | there |
| 43 | 7 | there |
| 44 | 7 | there |
| 45 | 7 | there |
| 46 | 7 | there |
| 47 | 7 | there |
| 48 | 7 | there |

</details>

#### With this mod

##### Over the loads

| loads | colliders of Parallax, at most | loads with the rock | loads without it | missing at loads |
|---|---|---|---|---|
| 48 | 7 | 46 | 2 | 6, 42 |

<details>
<summary>Load by load</summary>

| load | colliders of Parallax | the rock |
|---|---|---|
| 1 | 7 | there |
| 2 | 7 | there |
| 3 | 7 | there |
| 4 | 7 | there |
| 5 | 7 | there |
| 6 | 6 | missing |
| 7 | 7 | there |
| 8 | 7 | there |
| 9 | 7 | there |
| 10 | 7 | there |
| 11 | 7 | there |
| 12 | 7 | there |
| 13 | 7 | there |
| 14 | 7 | there |
| 15 | 7 | there |
| 16 | 7 | there |
| 17 | 7 | there |
| 18 | 7 | there |
| 19 | 7 | there |
| 20 | 7 | there |
| 21 | 7 | there |
| 22 | 7 | there |
| 23 | 7 | there |
| 24 | 7 | there |
| 25 | 7 | there |
| 26 | 7 | there |
| 27 | 7 | there |
| 28 | 7 | there |
| 29 | 7 | there |
| 30 | 7 | there |
| 31 | 7 | there |
| 32 | 7 | there |
| 33 | 7 | there |
| 34 | 7 | there |
| 35 | 7 | there |
| 36 | 7 | there |
| 37 | 7 | there |
| 38 | 7 | there |
| 39 | 7 | there |
| 40 | 7 | there |
| 41 | 7 | there |
| 42 | 6 | missing |
| 43 | 7 | there |
| 44 | 7 | there |
| 45 | 7 | there |
| 46 | 7 | there |
| 47 | 7 | there |
| 48 | 7 | there |

</details>

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/ground/scatter/automation/`](../../../../../ksp-auto-tests/ground/scatter/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `scatter-kopernicus`, and the saves put into it | `_setup` | `python setup.py` |
| The install: Parallax and KSP Diag - Colliders, without this mod or with it | `a-rock-that-comes-and-goes` | `python setup.py --install parallax-colliders-stock` (or `parallax-colliders-fix`) |
| The protocol, on the same install | `a-rock-that-comes-and-goes` | `python run.py --install parallax-colliders-stock --log flips-parallax-colliders-stock.log.gz > flips-parallax-colliders-stock.txt` |

Parallax, its textures and what it requires are installed at their latest version on CKAN; the versions of a run are
read from its `KSP.log`. `run.py` loads `rock-flips-mun-bob` 48 times, then `rock-flips-nmw` 48 times, in the same session,
and, after each load, waits until the count of the colliders of Parallax near the kerbal has
not changed for 10 s: Parallax gives a rock its collider only when a craft stands within a few metres of it, and
[KSP Diag - Colliders](https://github.com/lhervier/KSP-Diag-Colliders) lists the colliders near the craft. It prints a
raw log, one section per load and save. From it and the `KSP.log` of the session, `extract.py` writes the tables of this page,
and `validate.py --install parallax-colliders-stock` (or `parallax-colliders-fix`) checks what this page says of them,
one PASS or FAIL per claim: Parallax and what it requires loaded, this mod there or not, 48 loads of each save, the
kerbal landed and the colliders read at each. Then, without this mod: the rock of both saves there at some loads and
missing at others. With this mod: the rock of `rock-flips-mun-bob` there at every load (what this mod promises), and
the rock of `rock-flips-nmw` still there at some loads and missing at others: this mod alone is not enough. When pull
request #175 is in a release of Parallax, that last claim turns round: the rock there at every load. The second save, `rock-flips-stock-ground`, is not
played: its rock grows only with pull request #175. Each script tells how to run it.

Versions of the run, as `KSP.log` gives them: Parallax Continued 1.1.2 (its assembly says 1.0.0), KSPBurst 1.7.4.15, Kopernicus 1.0.257, ModularFlightIntegrator 1.3.0.0, KSPTextureLoader 1.0.47, Deferred 1.3.5.0, Shabby 0.4.2, KSP Diag - Colliders 0.1.1-dev, KSP-Util-MCPServer 0.1.2-dev, this mod 0.1.0-dev.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/ground/scatter/limits/parallax/a-rock-that-comes-and-goes/`](../../../../../ksp-auto-tests/ground/scatter/limits/parallax/a-rock-that-comes-and-goes/):

- without this mod: [`flips-parallax-colliders-stock.txt`](../../../../../ksp-auto-tests/ground/scatter/limits/parallax/a-rock-that-comes-and-goes/flips-parallax-colliders-stock.txt), [`flips-parallax-colliders-stock.log.gz`](../../../../../ksp-auto-tests/ground/scatter/limits/parallax/a-rock-that-comes-and-goes/flips-parallax-colliders-stock.log.gz);
- with this mod: [`flips-parallax-colliders-fix.txt`](../../../../../ksp-auto-tests/ground/scatter/limits/parallax/a-rock-that-comes-and-goes/flips-parallax-colliders-fix.txt), [`flips-parallax-colliders-fix.log.gz`](../../../../../ksp-auto-tests/ground/scatter/limits/parallax/a-rock-that-comes-and-goes/flips-parallax-colliders-fix.log.gz).
