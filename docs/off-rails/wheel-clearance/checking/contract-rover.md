# Checking a contract's rover with ReStock

Part of [No More Workarounds](../../../../README.md#off-rails), [Wheel Clearance Fix](../README.md#checked): the
unfinished rover of a contract, loaded for the first time with ReStock, three times in a row, without this mod and with
it.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this test is played in an install that has it: KSP 1.12.5 with Harmony, ModuleManager, KSP Community
Fixes 1.41.1, [ReStock](https://github.com/PorktoberRevolution/ReStocked) 1.5.1, and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Two installs, both with
ReStock: *without this mod*; *with this mod*, as installed.

## The protocol

On Minmus, on a slope of about 5°: an unfinished rover, 31 parts on two TR-2L and two RoveMax M1 wheels, as a contract
put it there. It has never been loaded: KSP has yet to set it down on the ground.

1. Load the save: the game opens on the rover.
2. Touch nothing for 30 s.

Three times in a row, the save loaded before each.

The rover is read at every other physics step for 30 s, from the moment physics runs: its speed over the ground, the
height of its root part above the ground, how far it leans from the vertical, which of its wheels touch the ground. How
far KSP moved it up to set it down is in `KSP.log`: `ground contact! - error. Moving Vessel  up …m`.

The save,
[`wheel-clearance-contract-rover.sfs.zip`](../../../../ksp-auto-tests/off-rails/wheel-clearance/checking/contract-rover/wheel-clearance-contract-rover.sfs.zip),
is loaded as it is by both installs: saved again, it would hold a rover already set down. Unzip it into the folder of a
sandbox game and load it from that game.

## The rover, three loads

| | without this mod | with this mod |
|---|---|---|
| `KSP.log`: moved up by | 0.441 to 0.445 m | 0.624 m |
| top speed over the ground | 2.67, 8.15, 8.79 m/s | 0.07 m/s |
| rises by | 6.8, 77, 89 m | 0.00 m |
| leans at most | 178 to 179° | 2.4° |
| after 30 s | on its wheels once, still in the air twice | on its four wheels |

With this mod, `KSP.log` says at each load:

```
[NMW/WheelClearance] Contract Rover: set down 0.181 m higher than stock, on the tyre of wheelMed
```

## What the measurements say

**Without this mod, the rover is thrown into the air at every load.** Set down 18 cm too low, it leaves the ground at
more than 2 m/s, turns over in the air and comes down about ten seconds later. Once, it ended up back on its wheels. The
two other times, it was thrown again as it came down, faster, and was still in the air at the end.

**With this mod, it is set down on its tyres and stays there**, its four wheels on the ground, leaning with the slope.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves. In
[`ksp-auto-tests/off-rails/wheel-clearance/automation/`](../../../../ksp-auto-tests/off-rails/wheel-clearance/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `wheel-clearance`, and the saves put into it | `_setup` | `python setup.py` |
| The install: with ReStock, without this mod or with it | `contract-rover` | `python setup.py --install restock-stock` (or `restock-fix`) |
| The protocol, on the same install | `contract-rover` | `python run.py --install restock-stock --log contract-rover-restock-stock.log.gz > contract-rover-restock-stock.txt` |

`run.py` prints a raw log; from it and the `KSP.log` of the session, `extract.py` writes the figures of this page, and
`validate.py --install restock-stock` (or `restock-fix`) checks what this page says of them, one PASS or FAIL per claim.
With this mod, `setup.py` sets `logLevel = Debug` in its `WheelClearance` node.

The save, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/off-rails/wheel-clearance/checking/contract-rover/`](../../../../ksp-auto-tests/off-rails/wheel-clearance/checking/contract-rover/):

- without this mod: [`contract-rover-restock-stock.txt`](../../../../ksp-auto-tests/off-rails/wheel-clearance/checking/contract-rover/contract-rover-restock-stock.txt),
  [`contract-rover-restock-stock.log.gz`](../../../../ksp-auto-tests/off-rails/wheel-clearance/checking/contract-rover/contract-rover-restock-stock.log.gz);
- with this mod: [`contract-rover-restock-fix.txt`](../../../../ksp-auto-tests/off-rails/wheel-clearance/checking/contract-rover/contract-rover-restock-fix.txt),
  [`contract-rover-restock-fix.log.gz`](../../../../ksp-auto-tests/off-rails/wheel-clearance/checking/contract-rover/contract-rover-restock-fix.log.gz).
