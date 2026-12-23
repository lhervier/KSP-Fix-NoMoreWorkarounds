# A lone wheel on the Mun

Part of [No More Workarounds](../../../../../README.md#wheels),
[Suspension Colliders](../../README.md#non-regression-tests): one non-regression test, on stock.

**Status: checked on the Mun.** With this mod, two TR-2L wheels lying alone on the Mun, at a sixth of Kerbin's gravity,
stay where they were saved, on their brackets, and lie still. On stock, they are thrown up at the load, and some are
still moving a minute later: that is another fault, [Lone Part Mass](../../../../stock-workarounds/lone-parts/README.md).

The wheels are read ten times a second through
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), as in
[A lone wheel on the runway](../../checking/lone-wheel.md). Two installs, each with KSP Community Fixes 1.41.1: *on
stock*, without this mod; *with this mod*, as installed.

## The test

1. Load the save.
2. Touch nothing for 60 s.

Three loads in each install, in one session of KSP. Both installs load
[`suspension-colliders-lone-wheel-mun-save-again.sfs.zip`](../../../../../ksp-auto-tests/wheels/suspension-colliders/non-regression/stock/lone-wheel-mun/suspension-colliders-lone-wheel-mun-save-again.sfs.zip):
parts lying alone on the Mun next to a crane and a truck, two of them TR-2L wheels. It is the save made without this mod
([`suspension-colliders-lone-wheel-mun.sfs.zip`](../../../../../ksp-auto-tests/wheels/suspension-colliders/non-regression/stock/lone-wheel-mun/suspension-colliders-lone-wheel-mun.sfs.zip))
loaded once with this mod and saved again once everything has come to rest, what this mod wrote into it taken out.

## The wheels

The range of both wheels over the three loads:

| | on stock | with this mod |
|---|---|---|
| highest above where they were loaded | 1.7 to 9.2 m | 0.4 mm at most |
| where they end, 60 s after the load | −0.41 to +4.7 m | −0.9 to +0.4 mm |
| top vertical speed over the last 15 s | 3.8 to 808 mm/s | 0.2 to 0.7 mm/s |
| go up and down by, over the last 15 s | 0.3 to 958 mm | 0.3 mm at most |
| tyre on the ground over the last 15 s | 3 to 100 % of the time | never |

An earlier session with this mod gave the same but for one load, where a wheel crept by 4 mm in 60 s on its bracket, at
3 mm/s at most, without hopping: the claims of the script leave room for it.

## Played by a script

In [`ksp-auto-tests/wheels/suspension-colliders/automation/`](../../../../../ksp-auto-tests/wheels/suspension-colliders/automation/),
after `_setup/setup.py` (steps 1 and 3 make the save this test loads): `lone-wheel-mun/setup.py --install stock` (or
`fix`), then `lone-wheel-mun/run.py --install stock --log lone-wheel-mun-stock.log.gz > lone-wheel-mun-stock.txt`;
`extract.py` writes one row per load and per wheel from the raw log and the `KSP.log` of the session, and
`validate.py --install stock` (or `fix`) checks them, one PASS or FAIL per claim: on both installs, three loads read for
60 s, nothing exploded; with this mod, the brackets held still, the wheels never more than 10 mm above where they were
loaded and ending within 10 mm of it, and over the last 15 s going up and down by less than 3 mm, under 5 mm/s.

The raw logs and the `KSP.log` of the runs, in
[`ksp-auto-tests/wheels/suspension-colliders/non-regression/stock/lone-wheel-mun/`](../../../../../ksp-auto-tests/wheels/suspension-colliders/non-regression/stock/lone-wheel-mun/):
`lone-wheel-mun-stock` and `lone-wheel-mun-fix` (`.txt`, `.log.gz`).
