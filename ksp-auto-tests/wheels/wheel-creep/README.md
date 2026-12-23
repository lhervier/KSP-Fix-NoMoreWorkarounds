# The runs: Wheel Creep

Part of [No More Workarounds](../../../README.md#wheels), [Wheel Creep](../../../docs/wheels/wheel-creep/README.md): the
saves, the scripts and the `KSP.log` of every session, without this mod, with this fix turned off, and with this mod.
The scripts are in [`automation/`](automation).

## The scripts

The two pages are played by the scripts of [`automation/`](automation), on the model of every page "played by a
script": `automation/_setup/setup.py` makes the game `wheel-creep`, puts the saves made by hand into it (step 1) and
saves them again with this mod (steps 2 and 3, `run-/extract-/validate-save-again.py`); `automation/parked-trike/` and
`automation/released-rover/` hold `setup.py`, `run.py`, `extract.py` and `validate.py`, and `wheelcreep.py` what they
share. Three installs: `stock`, `fix` and `fix-off` (`automation/mods-*.txt`): `fix-off` is `fix` with `enabled =
false` in the `WheelCreep` node of this mod's `settings.cfg`, which the setup of a page writes. The page of the trike
tells why they need a third install, and how to run them.

The scripts read the heading of the rover on the navball (`get_state` of
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer)) at the end of each stage, and sample it all
along (`sample_members`): where its three wheels are, whether their tyre touches the ground and the load on it, its
speed over the ground, its mass and its gravity. `KSP.log` is read for this fix, on or off. The save made again with
this mod has its suspensions set for the mass they carry, a setting it keeps, and the rest of what this mod wrote into
it taken out.

## A trike parked across a slope

[Checking the culprit: a trike parked across a slope](../../../docs/wheels/wheel-creep/checking/parked-trike.md). In
[`checking/parked-trike/`](checking/parked-trike):

- the save made without this mod:
  [`wheel-creep-parked-trike.sfs.zip`](checking/parked-trike/wheel-creep-parked-trike.sfs.zip);
- the save made again with this mod, `wheel-creep-parked-trike-save-again.sfs.zip`, and the run that made it,
  `save-again` (`.txt`, `.log.gz`);
- the runs: `parked-trike-stock`, `parked-trike-fix-off`, `parked-trike-fix` (`.txt`, `.log.gz`).

## A rover rolling in a hollow

[Checking the culprit: a rover rolling in a hollow](../../../docs/wheels/wheel-creep/checking/released-rover.md). In
[`checking/released-rover/`](checking/released-rover):

- the save made by hand:
  [`wheel-creep-released-rover.sfs.zip`](checking/released-rover/wheel-creep-released-rover.sfs.zip);
- the save made again with this mod, `wheel-creep-released-rover-save-again.sfs.zip`, and the run that made it,
  `save-again` (`.txt`, `.log.gz`);
- the runs: `released-rover-stock`, `released-rover-fix-off`, `released-rover-fix` (`.txt`, `.log.gz`).
