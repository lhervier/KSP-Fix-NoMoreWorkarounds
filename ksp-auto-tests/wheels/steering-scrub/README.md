# The runs: Steering Scrub

Part of [No More Workarounds](../../../README.md#wheels), [Steering Scrub](../../../docs/wheels/steering-scrub/README.md):
the saves, the scripts and the `KSP.log` of every session, without this mod and with it. The scripts are in
[`automation/`](automation).

## The scripts

The pages are played by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `steering-scrub`, puts the saves made without this mod into it (step 1)
and saves each again with this mod (steps 2 and 3, `run-/extract-/validate-save-again.py`); `automation/turning/`,
`automation/crab/` and `automation/car/` each hold `setup.py`, `run.py`, `extract.py` and `validate.py`, and `steeringscrub.py` what they
share, the turn geometry asks for among it. Two installs: `stock` and `fix` (`automation/mods-*.txt`). The pages tell
how to run them.

The scripts read the vessel and each of its wheels at every other physics step (`sample_members` of
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer)): its velocity over the ground and its axes, its
parts; whether each wheel touches the ground, its angle, its maximum angle, and the sideways force of its tyre.
`KSP.log` is read for this mod, the wheels the game damages and the parts that explode.

## A rover and a crane turning

[Checking the culprit: a rover and a crane turning](../../../docs/wheels/steering-scrub/checking/turning.md). In
[`checking/turning/`](checking/turning):

- the saves made without this mod, both at rest on the Mun, brakes on:
  [`steering-scrub-rover.sfs.zip`](checking/turning/steering-scrub-rover.sfs.zip), a rover of 0.6 t on four S2 wheels,
  and [`steering-scrub-crane.sfs.zip`](checking/turning/steering-scrub-crane.sfs.zip), a crane of 19 t on six TR-2L
  wheels, three fuel tanks hanging under its arch;
- the saves made again with this mod, which the installs load: `steering-scrub-rover-save-again` and
  `steering-scrub-crane-save-again` (`.sfs.zip`), and the runs that made them, `save-again-rover` and
  `save-again-crane` (`.txt`, `.log.gz`);
- the runs: `turning-stock`, `turning-fix` (`.txt`, `.log.gz`).

## A rover moving sideways

[Checking the culprit: a rover moving sideways](../../../docs/wheels/steering-scrub/checking/crab.md). It loads the
save of the rover, in [`checking/turning/`](checking/turning). In [`checking/crab/`](checking/crab), the runs:
`crab-stock`, `crab-fix` (`.txt`, `.log.gz`).

## A rover steered like a car

[Checking the culprit: a rover steered like a car](../../../docs/wheels/steering-scrub/checking/car.md). It loads the
save of the rover, in [`checking/turning/`](checking/turning). In [`checking/car/`](checking/car), the runs:
`car-stock`, `car-fix` (`.txt`, `.log.gz`).
