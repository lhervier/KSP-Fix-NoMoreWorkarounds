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
Shabby; this mod as well for the third save. Each save is a kerbal on EVA standing on a rock of the Mun: unzip it into the folder of a sandbox game,
load it, then load it again at once, a dozen times, and look at the rock under the kerbal. When the rock is not
there, the kerbal stands on the ground.

### The first cause: `rock-flips-mun-bob`

[`rock-flips-mun-bob.sfs.zip`](../../../../../ksp-auto-tests/ground/scatter/limits/parallax/a-rock-that-comes-and-goes/rock-flips-mun-bob.sfs.zip):
without this mod, with Parallax 1.1.2, the rock is missing at some loads; with pull request #175, it is there at
every load. With this mod and Parallax 1.1.2, it was there at all 24 loads too: loaded again at once, this save does not
show the first cause once the ground is fixed.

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
with this mod and Parallax 1.1.2, the rock is missing at some loads (at 4 loads out of 24, twice); with this mod and
pull request #175, it was there at all 24 loads.

![Bob Kerman standing on a rock of the Mun, the same save loaded 24 times with this mod: the rock circled in red is missing at loads 3, 5, 19 and 23, and Bob then stands on the ground](../../imgs/limits/parallax/a-rock-that-comes-and-goes/rock-flips-nmw.gif)

*KSP 1.12.5, Parallax 1.1.2 as published, with this mod: the same save loaded 24 times. The rock circled in red
is missing at loads 3, 5, 19 and 23 (4 of 24): the kerbal then stands on the ground, lower.*

## Played by a script

The first and the third save are played by
[`automation/a-rock-that-comes-and-goes/`](../../../../../ksp-auto-tests/ground/scatter/automation/a-rock-that-comes-and-goes)
(how to play it: [the README of the tests](../../../../../ksp-auto-tests/ground/scatter/README.md#the-limit-a-rock-of-parallax-that-comes-and-goes)):
`rock-flips-mun-bob` without this mod, `rock-flips-nmw` with it, each loaded 48 times with nothing played in between.
After each load the script waits until the count of the colliders of Parallax near Bob has not changed for 10 s:
Parallax gives a rock its collider only when a craft stands within a few metres of it, and
[KSP Diag - Colliders](https://github.com/lhervier/KSP-Diag-Colliders) lists the colliders near the craft. When the
rock under Bob did not grow, there is one fewer. The second save is not played: its rock grows only with pull request
#175, which no release of Parallax holds yet.

The install, besides the mods above: KSP Diag - Colliders, and KSP-Util-MCPServer, which the script drives KSP
through. Versions of the run, as KSP.log gives them: Parallax Continued 1.1.2 (its assembly says 1.0.0), KSPBurst
1.7.4.15, Kopernicus 1.0.257, ModularFlightIntegrator 1.3.0.0, KSPTextureLoader 1.0.47, Deferred 1.3.5.0, Shabby
0.4.2, KSP Diag - Colliders 0.1.1-dev, KSP-Util-MCPServer 0.1.2-dev, this mod 0.1.0-dev.

| save | this mod | loads | colliders of Parallax, at most | loads with the rock | loads without it |
|---|---|---|---|---|---|
| `rock-flips-mun-bob` | without | 48 | 6 | 27 | 21 |
| `rock-flips-nmw` | with | 48 | 7 | 41 | 7 |

Without this mod, the rock under Bob was missing at loads 1, 3, 5, 9, 10, 11, 14, 15, 17, 20, 21, 22, 28, 29, 34,
36, 38, 42, 43, 44 and 46; with this mod, at loads 12, 18, 31, 33, 36, 44 and 48. The validation claims the limit for
both: the rock there at some loads and missing at others. When pull request #175 is in a release of Parallax, the claim
with this mod turns round: the rock there at every load.

The raw logs and the `KSP.log` of the run, in
[`limits/parallax/a-rock-that-comes-and-goes/`](../../../../../ksp-auto-tests/ground/scatter/limits/parallax/a-rock-that-comes-and-goes):
`flips-parallax-colliders-stock.txt` and `.log.gz` without this mod, `flips-parallax-colliders-fix.txt` and `.log.gz`
with it.

## The solutions

- **Pull request #175 and this mod**: the rocks come back the same at every load. Until Parallax publishes the
  change, the pull request has to be built from its branch.
- **Pull request #175 and BurstPQS**: the same, with BurstPQS building the ground. With BurstPQS installed, this
  mod's terrain fix steps aside on the bodies it builds ([the terrain fix](../../../terrain/README.md)).

When Parallax publishes the change, this page will become a check of this mod on Parallax, and BurstPQS a
non-regression test.
