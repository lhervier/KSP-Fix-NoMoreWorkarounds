# The runs: Phantom Slide

Part of [No More Workarounds](../../../README.md#wheels), [Phantom
Slide](../../../docs/wheels/phantom-slide/README.md): the saves, the scripts and the `KSP.log` of every session,
without and with this mod. The scripts are in [`automation/`](automation).

## The scripts

The page is played by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `phantom-slide`, puts the save made without this mod into it (step 1) and
saves it again with this mod (step 2, `run-/extract-/validate-save-again.py`); `automation/parked-crane/` holds
`setup.py`, `run.py`, `extract.py` and `validate.py`, and `phantomslide.py` what they share. Two installs, `stock` and
`fix` (`automation/mods-*.txt`). The page tells how to run them.

The scripts sample the crane once a second (`sample_members` of
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer)): where its six wheels are against the centre of
the Mun, whether their tyre touches the ground and the load on it, its parts, its mass and its gravity. At the end,
they read for ten seconds, at every physics step, the velocity the physics gives for each wheel and where that wheel
is; then, once, the load and the force of each tyre (`suspension_read` of [KSP Diag -
Suspension](https://github.com/lhervier/KSP-Diag-Suspension)). `KSP.log` is read for this fix.

Before it saves the crane again, step 2 sets its suspensions for the mass they carry now, by the clicks of the
Suspensions window (`suspension_piece_set`), and waits until the tanker stops swinging, about three minutes. The save
has what this mod wrote into it taken out, but that setting (`ModuleSuspensionTuning`): without this mod, KSP
Community Fixes drops it as the save loads, and says so in `KSP.log`.

## A crane parked on the Mun

[Checking the culprit: a crane parked on the Mun](../../../docs/wheels/phantom-slide/checking/parked-crane.md). In
[`checking/parked-crane/`](checking/parked-crane):

- the save made without this mod:
  [`phantom-slide-parked-crane.sfs.zip`](checking/parked-crane/phantom-slide-parked-crane.sfs.zip);
- the save made again with this mod, `phantom-slide-parked-crane-save-again.sfs.zip`, and the run that made it,
  `save-again` (`.txt`, `.log.gz`);
- the runs: `parked-crane-stock`, `parked-crane-fix` (`.txt`, `.log.gz`).
