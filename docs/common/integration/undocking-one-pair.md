# Integration: one pair of two undocked

Part of [No More Workarounds](../../../README.md#integration-tests): a rover, its wheels on the ground, held by two pairs of docking
ports, one of them undocked, every fix of this mod at work at once.

<img src="imgs/undocking-one-pair.jpg" width="640" alt="On the launch pad, a rover on four wheels, made of two yellow tanks, held by its tops under a low arch of trusses standing on four legs">

*`UndockBouncer` on the launch pad, before the undocking.*

Undock one pair, and the two vessels do not part: the game docks them again at once, through the pair left, and rebuilds every
wheel as it does. The rover stands on its wheels meanwhile. Several fixes have a say in that single moment, and each must leave
the others' work alone:

- [Docking Wheel Jump](../../docking/docking-wheel-jump/README.md) gives the rebuilt wheels their spring back;
- [Fixed Tuning](../../wheels/fixed-tuning/README.md) keeps the springs as they were set;
- [End-Stop Slide](../../wheels/end-stop-slide/README.md#after-a-docking) must not take the jolt of a wheel just rebuilt for a wheel
  reaching its end-stop;
- [Lost Undock Button](../../docking/lost-undock-button/README.md) hands the docking over to the pair left.

The case was reported to KSP Community Fixes as the
[issue 207](https://github.com/KSPModdingLibs/KSPCommunityFixes/issues/207). It is played with this mod only, as installed, in KSP
1.12.5 with Harmony, ModuleManager, KSP Community Fixes 1.41.1 and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Its scripts guard the whole mod
against a regression, a new version of KSP or of this mod.

## The crafts

Both come from the discussion of that issue, 21 parts each: an arch of trusses with a HECS2 probe core, and under it a rover of two
tanks on four TR-2L wheels, each tank attached to an arm of the arch. Copy them into `Ships/VAB` of a sandbox game:

- [`UndockBouncer.craft`](../../../ksp-auto-tests/common/integration/undocking-one-pair/UndockBouncer.craft): two pairs of Clamp-O-Trons. The action group 1
  undocks the one the craft was built with; the other docked by itself at the launch.
- [`DecoupleBouncer.craft`](../../../ksp-auto-tests/common/integration/undocking-one-pair/DecoupleBouncer.craft): a decoupler in place of the first pair.

## The protocol

1. Launch `UndockBouncer` on the launch pad, and wait until it stands still.
2. Press **1**: the first pair undocks, and the other holds.
3. Watch the craft for 8 seconds.
4. Revert to the editor, and play it twice more.
5. Do the same with `DecoupleBouncer`, pressing the **space bar** instead of 1.

At every physics step, the altitude, the vertical speed and the parts of the craft are read.

## What it shows

| held by | trial | rises by | top speed upwards | parts | ports docked | vessels |
|---|---|---|---|---|---|---|
| two pairs of ports | 1 | 0.1 cm | 0.31 m/s | 21 | 2 | 1 |
| two pairs of ports | 2 | 0.2 cm | 0.31 m/s | 21 | 2 | 1 |
| two pairs of ports | 3 | 0.2 cm | 0.31 m/s | 21 | 2 | 1 |
| a decoupler and a pair of ports | 1 | 0.0 cm | 0.14 m/s | 21 | 2 | 1 |
| a decoupler and a pair of ports | 2 | 0.0 cm | 0.14 m/s | 21 | 2 | 1 |
| a decoupler and a pair of ports | 3 | 0.0 cm | 0.14 m/s | 21 | 2 | 1 |

**Nothing jumps, nothing breaks.** The craft settles on its wheels, whole, held by the pair left.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/common/integration/automation/`](../../../ksp-auto-tests/common/integration/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `integration`, the saves and the crafts put into it | `_setup` | `python setup.py` |
| The install, with this mod | `undocking-one-pair` | `python setup.py --install fix` |
| The protocol | `undocking-one-pair` | `python run.py --install fix --log undocking-one-pair-fix.log.gz > undocking-one-pair-fix.txt` |

`run.py` prints a raw log: a section per trial, one line per reading of the game. From it and the `KSP.log` of the
session, `extract.py` writes the table above, and `validate.py --install fix` checks what this page says of it, one PASS or FAIL
per claim: this mod running, one flight and one docking per trial, no part exploded, no exception of this mod; every craft rising by
less than 2 cm, whole, one vessel held by the pair left. A run takes about three minutes.

The raw log and the `KSP.log` of the run on this page, in
[`ksp-auto-tests/common/integration/undocking-one-pair/`](../../../ksp-auto-tests/common/integration/undocking-one-pair/):
[`undocking-one-pair-fix.txt`](../../../ksp-auto-tests/common/integration/undocking-one-pair/undocking-one-pair-fix.txt),
[`undocking-one-pair-fix.log.gz`](../../../ksp-auto-tests/common/integration/undocking-one-pair/undocking-one-pair-fix.log.gz).
