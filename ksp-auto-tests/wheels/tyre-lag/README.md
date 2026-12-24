# The runs: Tyre Lag

Part of [No More Workarounds](../../../README.md#wheels), [Tyre Lag](../../../docs/wheels/tyre-lag/README.md): the
saves, the scripts and the `KSP.log` of every session, without and with this mod. The scripts are in
[`automation/`](automation).

## The scripts

The page is played by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `tyre-lag`, puts the save made without this mod into it (step 1) and
saves it again with this mod (step 2, `run-/extract-/validate-save-again.py`); `automation/struck-probe/` holds
`setup.py`, `run.py`, `extract.py` and `validate.py`, and `tyrelag.py` what they share. Two installs, `stock` and
`fix` (`automation/mods-*.txt`). The page tells how to run them.

The scripts send the piston out by its window, as a player does, and sample the probe at every physics step
(`sample_members` of [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer)): where its core is, its
speed, its lean, and for each leg whether its tyre touches the ground, where, and the force of the tyre. The feet are
followed by the point where each tyre touches the ground, not by the core, which leans. `KSP.log` is read for this fix.

Before it saves both craft again, step 2 sets the suspensions of the probe for the mass they carry now, by the clicks of
the Suspensions window (`suspension_piece_set`). The save has what this mod wrote into it taken out, but that setting
(`ModuleSuspensionTuning`): without this mod, KSP Community Fixes drops it as the save loads, and says so in `KSP.log`.
The legs then get back the stiffer springs of the game: the probe, saved lower, springs up as it loads and may fall
over. The script loads the save again until it stands, twelve times at most, and writes each load to its raw log.

## A probe struck by a piston

[Checking the culprit: a probe struck by a piston](../../../docs/wheels/tyre-lag/checking/struck-probe.md). In
[`checking/struck-probe/`](checking/struck-probe):

- the save made without this mod:
  [`tyre-lag-struck-probe.sfs.zip`](checking/struck-probe/tyre-lag-struck-probe.sfs.zip);
- the save made again with this mod, `tyre-lag-struck-probe-save-again.sfs.zip`, and the run that made it,
  `save-again` (`.txt`, `.log.gz`);
- the runs: `struck-probe-stock`, `struck-probe-fix` (`.txt`, `.log.gz`).
