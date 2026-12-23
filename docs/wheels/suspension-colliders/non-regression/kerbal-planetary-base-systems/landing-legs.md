# Kerbal Planetary Base Systems: landing legs

Part of [No More Workarounds](../../../../../README.md#wheels),
[Suspension Colliders](../../README.md#non-regression-tests): one non-regression test, on Kerbal Planetary Base Systems.

**Status: checked on Kerbin.** A lander stands on the landing legs of
[Kerbal Planetary Base Systems](https://github.com/n116-software/KerbalPlanetaryBaseSystems) with this mod as it does on
stock, on the runway and on a slope, and lies still.

It has two landing legs, the K&K "Bigfoot" and the K&K "Little Bigfoot". The collider of their foot
(`PneumaCollider`, `footCollider`) hangs under the suspension's transform, `Pneuma`, and nothing in the part says that it
is a foot: this fix holds it still, where the suspension at its highest puts it. Would the leg lose its hold on the
ground? It does not: on stock already, that collider never touches the ground under the leg. The suspension keeps it a
few centimetres above, and the leg stands on its wheel collider, which this fix leaves alone.

The landers are read through [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer). Two installs, each with
KSP Community Fixes 1.41.1 and Kerbal Planetary Base Systems 1.6.16: *on stock*, without this mod; *with this mod*, as
installed.

## The test

1. Launch the lander on the runway of the space centre, its legs deployed.
2. Touch nothing for 25 s: the lander is read over the last 20 s, then its four legs.
3. Set it down on a slope in the mountains west of the space centre (*Set Position* of the cheat menu, latitude 1.0,
   longitude −78.0).
4. The same as step 2.

Twice for each lander, in one session of KSP. The landers, of 1.5 t: an FL-T200 tank, a probe core, and four legs of one
kind,
[`suspension-colliders-bigfoot.craft`](../../../../../ksp-auto-tests/wheels/suspension-colliders/non-regression/kerbal-planetary-base-systems/landing-legs/suspension-colliders-bigfoot.craft)
and
[`suspension-colliders-little-bigfoot.craft`](../../../../../ksp-auto-tests/wheels/suspension-colliders/non-regression/kerbal-planetary-base-systems/landing-legs/suspension-colliders-little-bigfoot.craft).

## The landers

The range of the two launches:

| | Bigfoot, on stock | Bigfoot, with this mod | Little Bigfoot, on stock | Little Bigfoot, with this mod |
|---|---|---|---|---|
| **On the runway** | | | | |
| legs on the ground | 4 | 4 | 4 | 4 |
| drifts in 20 s by | 24.5 to 25.4 mm | 0.1 mm at most | 24.1 to 24.2 mm | none |
| goes up and down by | 0.5 mm | 0.1 mm | 0.5 mm | 0.1 mm at most |
| compression of the suspension | 0.68 | 0.33 | 0.53 | 0.33 |
| collider of the feet above the ground | 50 mm | 184 to 185 mm | 74 to 75 mm | 222 mm |
| **On the slope** | | | | |
| legs on the ground | 4 | 4 | 4 | 4 |
| leans by | 10.4° | 12.2° | 10.4° | 11.8° |
| drifts in 20 s by | 49.7 to 49.8 mm | none | 50.3 to 52.5 mm | none |
| goes up and down by | 9.0 to 9.1 mm | none | 9.0 to 9.5 mm | none |
| compression of the suspension | 0.68 | 0.20 to 0.44 | 0.53 | 0.23 to 0.42 |
| collider of the feet above the ground | 17 to 36 mm | 138 to 188 mm | 26 to 47 mm | 160 to 209 mm |

Where the collider of the feet is, is all this fix changes here. The rest comes from other fixes of this mod: on stock,
the landers creep, and they stand lower, on softer springs than those
[Fixed Tuning](../../../fixed-tuning/README.md) sets.

Not checked: a hard landing, or a foot that meets an obstacle with its side.

## Played by a script

In [`ksp-auto-tests/wheels/suspension-colliders/automation/`](../../../../../ksp-auto-tests/wheels/suspension-colliders/automation/),
after `_setup/setup.py` (step 1 puts the two crafts into the game): `landing-legs/setup.py --install kpbs-stock` (or
`kpbs-fix`), then
`landing-legs/run.py --install kpbs-stock --log landing-legs-kpbs-stock.log.gz > landing-legs-kpbs-stock.txt`;
`extract.py` writes one row per launch and place from the raw log and the `KSP.log` of the session, and
`validate.py --install kpbs-stock` (or `kpbs-fix`) checks them, one PASS or FAIL per claim: on both installs, eight
readings of 20 s, every part there, nothing exploded, the four legs on the ground, the landers leaning less than 20° and
drifting by less than 200 mm, the collider of no foot touching the ground; with this mod, those colliders held still on
every leg, the landers drifting by less than 2 mm and going up and down by less than 1 mm.

The raw logs and the `KSP.log` of the runs, in
[`ksp-auto-tests/wheels/suspension-colliders/non-regression/kerbal-planetary-base-systems/landing-legs/`](../../../../../ksp-auto-tests/wheels/suspension-colliders/non-regression/kerbal-planetary-base-systems/landing-legs/):
`landing-legs-kpbs-stock` and `landing-legs-kpbs-fix` (`.txt`, `.log.gz`).
