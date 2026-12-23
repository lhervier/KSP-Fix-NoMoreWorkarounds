# A rover with broken wheels

Part of [No More Workarounds](../../../../../README.md#off-rails),
[Wheel Clearance Fix](../../README.md#non-regression-tests): one non-regression test, with ReStock.

**Status: set down at the same height, never thrown.** With one wheel broken or all four, KSP sets the rover down at
the same height without this mod and with it, and this fix raises nothing. On its four broken wheels, the rover comes
to rest at the same height on both.

*Why.* This fix sets a vessel down on its lowest tyre. A broken wheel has no tyre to stand on: counted all the same, it
would leave the rover above the ground. This checks that broken wheels are left out, and that the rover then stands on
them as it does without this mod.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this test is played in an install that has it: KSP 1.12.5 with Harmony, ModuleManager, KSP Community
Fixes 1.41.1, [ReStock](https://github.com/PorktoberRevolution/ReStocked) 1.5.1, and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Two installs, both with
ReStock: *without this mod*; *with this mod*, as installed.

## The test

The rover of [Checked](../../checking/contract-rover.md#the-protocol), on Minmus, never loaded, with the first of its
TR-2L wheels broken in one save, its four wheels in the other. No contract makes such a rover: the wheels were broken in
the save.

1. Load the save: the game opens on the rover.
2. Touch nothing for 30 s.

Three times in a row for each save.

The rover is read at every other physics step for 30 s, from the moment physics runs: its speed over the ground, the
height of its root part above the ground, how far it leans from the vertical, which of its wheels touch the ground. How
far KSP moved it up to set it down is in `KSP.log`: `ground contact! - error. Moving Vessel  up …m`.

The saves, loaded as they are by both installs:
[`wheel-clearance-one-broken-wheel.sfs.zip`](../../../../../ksp-auto-tests/off-rails/wheel-clearance/non-regression/restock/broken-wheels/wheel-clearance-one-broken-wheel.sfs.zip),
[`wheel-clearance-four-broken-wheels.sfs.zip`](../../../../../ksp-auto-tests/off-rails/wheel-clearance/non-regression/restock/broken-wheels/wheel-clearance-four-broken-wheels.sfs.zip).

## The rover, three loads of each save

| | without this mod | with this mod |
|---|---|---|
| **One broken wheel** | | |
| `KSP.log`: moved up by | 0.569 to 0.575 m | 0.569 m |
| top speed over the ground | 0.13 m/s | 0.04 m/s |
| rises by | 0.06 m | 0.01 m |
| leans at the end | 1.4° | 0.8° |
| **Four broken wheels** | | |
| `KSP.log`: moved up by | 0.569 to 0.575 m | 0.569 m |
| top speed over the ground | 0.14 m/s | 0.17 m/s |
| height of the root part, at the start | 0.60 m | 0.60 m |
| height of the root part, at the end | 0.515 m | 0.514 to 0.515 m |
| leans at the end | 2.5° | 2.5° |

With this mod and `logLevel = Debug`, `KSP.log` says of each broken wheel, at each load:

```
[NMW/WheelClearance] [DEBUG] wheelMed: retracted or broken, not measured
```

With one broken wheel, the rover is not thrown even without this mod: KSP takes the broken wheel as its lowest point,
and sets the rover down high enough for the others.

With four broken wheels, the rover sinks 9 cm onto them, and ends at the same height, leaning as much, on both
installs. A broken wheel stands on a collider of its own, which must follow the wheel's suspension:
[Suspension Colliders](../../../../wheels/suspension-colliders/README.md), which holds still the other colliders of a
suspension, leaves it alone. ReStock's RoveMax M1 has that collider outside the model of its broken wheel: held still by
mistake, it lets the rover sink 11 cm lower, to 0.40 m, leaning 7.6°. This test fails if that happens.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/off-rails/wheel-clearance/automation/`](../../../../../ksp-auto-tests/off-rails/wheel-clearance/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `wheel-clearance`, and the saves put into it | `_setup` | `python setup.py` |
| The install: with ReStock, without this mod or with it | `broken-wheels` | `python setup.py --install restock-stock` (or `restock-fix`) |
| The protocol, on the same install | `broken-wheels` | `python run.py --install restock-stock --log broken-wheels-restock-stock.log.gz > broken-wheels-restock-stock.txt` |

`run.py` prints a raw log; from it and the `KSP.log` of the session, `extract.py` writes the figures of this page, and
`validate.py --install restock-stock` (or `restock-fix`) checks what this page says of them, one PASS or FAIL per claim.
With this mod, `setup.py` sets `logLevel = Debug` in its `WheelClearance` node.

The save, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/off-rails/wheel-clearance/non-regression/restock/broken-wheels/`](../../../../../ksp-auto-tests/off-rails/wheel-clearance/non-regression/restock/broken-wheels/):

- without this mod: [`broken-wheels-restock-stock.txt`](../../../../../ksp-auto-tests/off-rails/wheel-clearance/non-regression/restock/broken-wheels/broken-wheels-restock-stock.txt),
  [`broken-wheels-restock-stock.log.gz`](../../../../../ksp-auto-tests/off-rails/wheel-clearance/non-regression/restock/broken-wheels/broken-wheels-restock-stock.log.gz);
- with this mod: [`broken-wheels-restock-fix.txt`](../../../../../ksp-auto-tests/off-rails/wheel-clearance/non-regression/restock/broken-wheels/broken-wheels-restock-fix.txt),
  [`broken-wheels-restock-fix.log.gz`](../../../../../ksp-auto-tests/off-rails/wheel-clearance/non-regression/restock/broken-wheels/broken-wheels-restock-fix.log.gz).
