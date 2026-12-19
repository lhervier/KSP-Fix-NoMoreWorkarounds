# The runs: End-Stop Slide

Part of [No More Workarounds](../../../README.md#wheels), [End-Stop Slide](../../../docs/wheels/end-stop-slide/README.md):
the saves, the scripts and the `KSP.log` of every session, without this mod and with it. The scripts are in
[`automation/`](automation).

## The scripts

The pages are played by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `end-stop-slide`, puts the saves made without this mod into it (step 1)
and saves each again with this mod (steps 2 to 4, `run-/extract-/validate-save-again.py`); `automation/softened/`,
`automation/rover/`, `automation/lander/`, `automation/warp/` and `automation/straight-line/` each hold `setup.py`,
`run.py`, `extract.py` and `validate.py`, and `endstopslide.py` what they share. Two installs: `stock` and `fix`
(`automation/mods-*.txt`). The pages tell how to run them.

The scripts read the vessel and each of its wheels or legs at every other physics step (`sample_members` of
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer)): its velocity over the ground and its axes, its
vertical speed, its mass and the gravity, its parts; whether each wheel touches the ground, how deep its suspension is,
and the load its tyre reads. They soften the springs as a player does: on stock, in the wheels' windows; with this
mod, in its Suspensions window. `KSP.log` is read for this mod, the wheels the game damages and the parts that
explode. The saves made again with this mod have the `ModuleSuspensionTuning` this mod wrote into each wheel taken
out, and keep the setting of every suspension.

## A rover softened onto its end-stops

[Checking the culprit: a rover softened onto its end-stops](../../../docs/wheels/end-stop-slide/checking/softened.md).
It loads the save of the rover on flat ground, in [`checking/rover/`](checking/rover). In
[`checking/softened/`](checking/softened), the runs: `softened-stock`, `softened-fix` (`.txt`, `.log.gz`).

## A rover on its end-stops

[Checking the culprit: a rover on its end-stops](../../../docs/wheels/end-stop-slide/checking/rover.md). In
[`checking/rover/`](checking/rover):

- the saves made without this mod: [`end-stop-slide-rover.sfs.zip`](checking/rover/end-stop-slide-rover.sfs.zip), a
  rover of 2.4 t on four TR-2L wheels at rest on flat ground near the space centre, and
  [`end-stop-slide-rover-slope.sfs.zip`](checking/rover/end-stop-slide-rover-slope.sfs.zip), the same braked on a
  slope of about 20°, both on the springs the game gives;
- the saves made again with this mod, which the installs load: `end-stop-slide-rover-save-again` and
  `end-stop-slide-rover-slope-save-again` (`.sfs.zip`), and the runs that made them, `save-again-rover` and
  `save-again-rover-slope` (`.txt`, `.log.gz`);
- the runs: `rover-stock`, `rover-fix` (`.txt`, `.log.gz`).

## A lander dropped onto its end-stops

[Checking the culprit: a lander dropped onto its end-stops](../../../docs/wheels/end-stop-slide/checking/lander.md). In
[`checking/lander/`](checking/lander):

- the save made without this mod: [`end-stop-slide-lander.sfs.zip`](checking/lander/end-stop-slide-lander.sfs.zip),
  a lander on four LT-1 legs hanging from three launch clamps on the runway, its springs at their softest;
- the save made again with this mod, `end-stop-slide-lander-save-again.sfs.zip`, and the run that made it,
  `save-again` (`.txt`, `.log.gz`);
- the runs: `lander-stock`, `lander-fix` (`.txt`, `.log.gz`).

## A rover on its end-stops after a time warp

[A rover on its end-stops after a time warp](../../../docs/wheels/end-stop-slide/non-regression/stock/warp.md). It
loads the save of the rover on the slope, in [`checking/rover/`](checking/rover). In
[`non-regression/stock/warp/`](non-regression/stock/warp), the runs: `warp-stock`, `warp-fix` (`.txt`, `.log.gz`).

## A rover driving in a straight line

[A rover driving in a straight line](../../../docs/wheels/end-stop-slide/non-regression/stock/straight-line.md). It
loads the save of the rover on flat ground, in [`checking/rover/`](checking/rover). In
[`non-regression/stock/straight-line/`](non-regression/stock/straight-line), the runs: `straight-line-stock`,
`straight-line-fix` (`.txt`, `.log.gz`).
