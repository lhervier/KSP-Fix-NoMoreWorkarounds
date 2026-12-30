# The runs: Fixed Tuning

Part of [No More Workarounds](../../../README.md#wheels), [Fixed Tuning](../../../docs/wheels/fixed-tuning/README.md):
the craft, the saves, the scripts and the `KSP.log` of every session, without this mod and with it. The scripts are in
[`automation/`](automation).

## The scripts

The pages are played by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `fixed-tuning`, puts the craft and the saves made without this mod into
it (step 1) and saves the light rover's, the lander's and the docking's again with this mod (steps 2 to 4,
`run-/extract-/validate-save-again.py`);
`automation/docking/` and `automation/loaded-in-flight/` (the checked pages), and `automation/level/`, `automation/warnings/`, `automation/ramp/`
and `automation/by-hand/` (the Features pages, what this mod adds, played with it only), each hold `setup.py`,
`run.py`, `extract.py` and `validate.py`, and `fixedtuning.py` what they share.
Ten more Features pages, those of the default setting, a truck and a plane, share `automatic.py`: `automation/editor/`, `automation/reworked/`,
`automation/links/`, `automation/modes/`, `automation/eva-leg/`, `automation/tall-lander/`, `automation/broken-wheel/`,
`automation/off-ground/`, `automation/moved-load/` and `automation/plane/`.
Two installs: `stock` and `fix` (`automation/mods-*.txt`); `loaded-in-flight`, whose plane MechJeb lands
([`autoland.py`](../../autoland.py)), has two of its own, `mechjeb-stock` and `mechjeb-fix`; the Features page
`plane` is played in the second.
The pages tell how to run them.

Three saves made without this mod are shared with Damper Bounce, and lie in [`../common/`](../common/README.md): the
light rover on Eve, the lander by Bill Kerman, the probe docked to a tank. The scripts take them, and what is known of
their vessels, from [`../common/wheels.py`](../common/wheels.py).

## The saves made again

In [`saved-again/`](saved-again), made with this mod by steps 2 and 3 of `_setup` from the saves of `../common/`, and
loaded by the Features pages: `fixed-tuning-light-rover-eve-save-again` and `fixed-tuning-landing-leg-save-again`
(`.sfs.zip`), and the runs that made them, `light-rover-eve-save-again` and `landing-leg-save-again` (`.txt`,
`.log.gz`). The suspensions of the craft and of the saves are on
the default setting: with this mod, the fix sets them at the first physics step that sees them; without it, the game does.

## A rover docking to a base standing on girders

[Checking the culprit: a rover docking to a base standing on girders](../../../docs/wheels/fixed-tuning/checking/docking.md).
In [`checking/docking/`](checking/docking):

- the save made without this mod: [`fixed-tuning-docking.sfs.zip`](checking/docking/fixed-tuning-docking.sfs.zip), a
  rover of 1.17 t on four RoveMax M1 wheels on the runway, 11 m from a base of about 45 t standing on four girders,
  their Clamp-O-Tron Jr. ports facing each other (the save of the guide's docking, below);
- the save made again with this mod, which the installs load: `fixed-tuning-docking-save-again.sfs.zip`, and the run
  that made it, `save-again` (`.txt`, `.log.gz`);
- the runs: `docking-stock`, `docking-fix` (`.txt`, `.log.gz`).

## A plane loaded in the air

[Checking the culprit: a plane loaded in the air](../../../docs/wheels/fixed-tuning/checking/loaded-in-flight.md). In
[`checking/loaded-in-flight/`](checking/loaded-in-flight):

- the save made without this mod, which the installs load as it is:
  [`fixed-tuning-loaded-in-flight.sfs.zip`](checking/loaded-in-flight/fixed-tuning-loaded-in-flight.sfs.zip), the
  Aeris 3A, a plane of the game of 5.5 t on three LY-10 landing gears, in the air 13 km from the runway of the space
  centre;
- the runs: `loaded-in-flight-mechjeb-stock`, `loaded-in-flight-mechjeb-fix` (`.txt`, `.log.gz`): the plane and its
  landing gears read at every physics step, from 100 m of altitude down.

## The guide's docking

[`guide/guide-docking.sfs.zip`](guide/guide-docking.sfs.zip), the save of the docking filmed for the first chapter of
the [player's guide](../../../docs/wheels/fixed-tuning/guide/), made without this mod: a rover of 1.17 t on four
RoveMax M1 wheels, on the runway, facing a base of about 45 t standing on four girders. Release the brakes and drive
straight ahead at 0.8 m/s: the two dock.

## Features

The pages of what this mod adds, played with it only. In [`features/`](features), one folder per page, its run
`<page>-fix` (`.txt`, `.log.gz`).

Those of the default setting, and what each starts from:

- [The default setting in the hangar](../../../docs/wheels/fixed-tuning/features/editor.md):
  [`features/editor/`](features/editor); the game's *Two-Stage Lander*;
- [The default setting worked out again](../../../docs/wheels/fixed-tuning/features/reworked.md):
  [`features/reworked/`](features/reworked); the game's *Rover + Skycrane* and *Two-Stage Lander*;
- [Who carries whom](../../../docs/wheels/fixed-tuning/features/links.md): [`features/links/`](features/links); the save
  of [`../common/tank-graze/`](../common/tank-graze), and the crane of
  [`common/integration/mun-crane/`](../../common/integration/mun-crane);
- [Default and manual](../../../docs/wheels/fixed-tuning/features/modes.md): [`features/modes/`](features/modes); the
  light rover's save made again, in [`saved-again/`](saved-again);
- [A leg put back in EVA construction](../../../docs/wheels/fixed-tuning/features/eva-leg.md):
  [`features/eva-leg/`](features/eva-leg); the lander's save made again, in [`saved-again/`](saved-again);
- [A tall lander with its tanks full](../../../docs/wheels/fixed-tuning/features/tall-lander.md):
  [`features/tall-lander/`](features/tall-lander), with its craft, made for it,
  [`fixed-tuning-tall-lander.craft`](features/tall-lander/fixed-tuning-tall-lander.craft);
- [A broken wheel](../../../docs/wheels/fixed-tuning/features/broken-wheel.md):
  [`features/broken-wheel/`](features/broken-wheel), with its save, made once with this mod from the light rover's
  save made again, one wheel broken,
  [`fixed-tuning-broken-wheel.sfs.zip`](features/broken-wheel/fixed-tuning-broken-wheel.sfs.zip);
- [A truck whose load is moved](../../../docs/wheels/fixed-tuning/features/moved-load.md):
  [`features/moved-load/`](features/moved-load), with its craft, made for it,
  [`fixed-tuning-moved-load.craft`](features/moved-load/fixed-tuning-moved-load.craft);
- [A plane, on the runway and landed](../../../docs/wheels/fixed-tuning/features/plane.md):
  [`features/plane/`](features/plane); the game's *Aeris 3A*, and the save of
  [`checking/loaded-in-flight/`](checking/loaded-in-flight), which the script gives the springs the plane had on the
  runway;
- [Legs off the ground](../../../docs/wheels/fixed-tuning/features/off-ground.md):
  [`features/off-ground/`](features/off-ground); the lander's save made again, in [`saved-again/`](saved-again).

The window's tools and the warnings, all on the light rover's save made again:

- [Level on the ground](../../../docs/wheels/fixed-tuning/features/level.md): [`features/level/`](features/level);
- [The warnings in flight](../../../docs/wheels/fixed-tuning/features/warnings.md):
  [`features/warnings/`](features/warnings);
- [A change of spring spread over time](../../../docs/wheels/fixed-tuning/features/ramp.md):
  [`features/ramp/`](features/ramp);
- [A spring set in the part's window](../../../docs/wheels/fixed-tuning/features/by-hand.md):
  [`features/by-hand/`](features/by-hand).
