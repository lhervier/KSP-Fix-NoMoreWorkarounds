# The runs: Terrain Grip

Part of [No More Workarounds](../../../README.md#wheels), [Terrain Grip](../../../docs/wheels/terrain-grip/README.md):
the saves, the scripts and the `KSP.log` of every session, without and with this mod. The scripts are in
[`automation/`](automation).

## The scripts

The pages are played by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `terrain-grip`, puts the saves made without this mod into it (step 1) and
saves each again with this mod (steps 2 to 5, `run-/extract-/validate-save-again.py`); `automation/legs-on-grass/`,
`legs-on-ice/`, `rover-on-the-mun/` and `rover-on-ice/` hold `setup.py`, `run.py`, `extract.py` and `validate.py`, and
`terraingrip.py` what they share. Two installs, `stock` and `fix` (`automation/mods-*.txt`). The pages tell how to run
them.

The scripts touch nothing once the save is loaded: they sample the rocket or the rover ten times a second
(`sample_members` of [KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer)): where its legs or wheels are
against the centre of the body, whether each touches the ground, and the load on it. Valentina, who stands nearby, is
read too: she must not move. `KSP.log` is read for this fix, and for what it says each leg or wheel stands on.

Before it saves a vessel again, a step sets its suspensions for the mass they carry now, by the clicks of the
Suspensions window (`suspension_piece_set`). The save has what this mod wrote into it taken out, but that setting
(`ModuleSuspensionTuning`), which the game leaves alone without this mod. On the ice, the vessel slides on with this mod:
the step waits for Valentina alone to lie still, and saves the vessel sliding.

## A rocket on its legs, on grass

[Checking the culprit: a rocket on its legs, on grass](../../../docs/wheels/terrain-grip/checking/legs-on-grass.md). In
[`checking/legs-on-grass/`](checking/legs-on-grass):

- the save made without this mod:
  [`terrain-grip-legs-on-grass.sfs.zip`](checking/legs-on-grass/terrain-grip-legs-on-grass.sfs.zip);
- the save made again with this mod, `terrain-grip-legs-on-grass-save-again.sfs.zip`, and the run that made it,
  `save-again` (`.txt`, `.log.gz`);
- the runs: `legs-on-grass-stock`, `legs-on-grass-fix` (`.txt`, `.log.gz`).

## A rocket on its legs, on ice

[Checking the culprit: a rocket on its legs, on ice](../../../docs/wheels/terrain-grip/checking/legs-on-ice.md). In
[`checking/legs-on-ice/`](checking/legs-on-ice):

- the save made without this mod:
  [`terrain-grip-legs-on-ice.sfs.zip`](checking/legs-on-ice/terrain-grip-legs-on-ice.sfs.zip);
- the save made again with this mod, `terrain-grip-legs-on-ice-save-again.sfs.zip`, and the run that made it,
  `save-again` (`.txt`, `.log.gz`);
- the runs: `legs-on-ice-stock`, `legs-on-ice-fix` (`.txt`, `.log.gz`).

## A braked rover on the Mun

[Checking the culprit: a braked rover on the Mun](../../../docs/wheels/terrain-grip/checking/rover-on-the-mun.md). In
[`checking/rover-on-the-mun/`](checking/rover-on-the-mun):

- the save made without this mod:
  [`terrain-grip-rover-on-the-mun.sfs.zip`](checking/rover-on-the-mun/terrain-grip-rover-on-the-mun.sfs.zip);
- the save made again with this mod, `terrain-grip-rover-on-the-mun-save-again.sfs.zip`, and the run that made it,
  `save-again` (`.txt`, `.log.gz`);
- the runs: `rover-on-the-mun-stock`, `rover-on-the-mun-fix` (`.txt`, `.log.gz`).

## A braked rover on ice

[Checking the culprit: a braked rover on ice](../../../docs/wheels/terrain-grip/checking/rover-on-ice.md). In
[`checking/rover-on-ice/`](checking/rover-on-ice):

- the save made without this mod:
  [`terrain-grip-rover-on-ice.sfs.zip`](checking/rover-on-ice/terrain-grip-rover-on-ice.sfs.zip);
- the save made again with this mod, `terrain-grip-rover-on-ice-save-again.sfs.zip`, and the run that made it,
  `save-again` (`.txt`, `.log.gz`);
- the runs: `rover-on-ice-stock`, `rover-on-ice-fix` (`.txt`, `.log.gz`).
