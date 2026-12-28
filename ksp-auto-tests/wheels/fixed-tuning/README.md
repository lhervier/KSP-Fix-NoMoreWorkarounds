# The runs: Fixed Tuning

Part of [No More Workarounds](../../../README.md#wheels), [Fixed Tuning](../../../docs/wheels/fixed-tuning/README.md):
the craft, the saves, the scripts and the `KSP.log` of every session, without this mod and with it. The scripts are in
[`automation/`](automation).

## The scripts

The pages are played by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `fixed-tuning`, puts the craft and the saves made without this mod into it
(step 1) and saves the rover's again with this mod (step 2, `run-/extract-/validate-save-again.py`);
`automation/probe/`, `automation/rover-eve/`, `automation/tank-graze/` and `automation/loaded-in-flight/` (the checked
pages), and `automation/level/`,
`automation/warnings/`, `automation/ramp/` and `automation/by-hand/` (the Features pages, what this mod adds, played
with it only), each hold `setup.py`, `run.py`, `extract.py` and `validate.py`, and `fixedtuning.py` what they share.
Eight more Features pages, those of automatic, share `automatic.py`: `automation/editor/`, `automation/reworked/`,
`automation/links/`, `automation/modes/`, `automation/eva-leg/`, `automation/tall-lander/`, `automation/broken-wheel/`
and `automation/off-ground/`.
Two installs: `stock` and `fix` (`automation/mods-*.txt`); `loaded-in-flight`, whose plane MechJeb lands
([`autoland.py`](../../autoland.py)), has two of its own, `mechjeb-stock` and `mechjeb-fix`.
The pages tell how to run them.

The scripts read the active vessel and each of its legs or wheels at every other physics step (`sample_members` of
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer)): its speed over the ground, as the navball shows
it, its vertical speed and its parts; whether each leg or wheel touches the ground. `KSP.log` is read for this mod and
the suspensions it sets, the parts that explode and each flight started. The suspensions of the craft and of the saves
are in automatic: with this mod, the fix sets them at the first physics step that sees them; without it, the game does.

## A light probe on the runway

[Checking the culprit: a light probe on the runway](../../../docs/wheels/fixed-tuning/checking/probe.md). In
[`checking/probe/`](checking/probe):

- the craft made without this mod: [`fixed-tuning-probe.craft`](checking/probe/fixed-tuning-probe.craft), an OKTO2
  probe core on three LT-05 micro landing struts, about 100 kg, launched onto the runway;
- the runs: `probe-stock`, `probe-fix` (`.txt`, `.log.gz`).

## A light rover on Eve

[Checking the culprit: a light rover on Eve](../../../docs/wheels/fixed-tuning/checking/rover-eve.md). In
[`checking/rover-eve/`](checking/rover-eve):

- the save made without this mod: [`fixed-tuning-rover-eve.sfs.zip`](checking/rover-eve/fixed-tuning-rover-eve.sfs.zip),
  a rover of a quarter of a ton on four RoveMax S2 wheels at rest on Eve;
- the save made again with this mod, which the installs load: `fixed-tuning-rover-eve-save-again.sfs.zip`, and the
  run that made it, `save-again` (`.txt`, `.log.gz`);
- the runs: `rover-eve-stock`, `rover-eve-fix` (`.txt`, `.log.gz`).

## A landing leg swung against a fuel tank

[Checking the culprit: a landing leg swung against a fuel tank](../../../docs/wheels/fixed-tuning/checking/tank-graze.md).
In [`checking/tank-graze/`](checking/tank-graze):

- the save made without this mod, which the installs load as it is:
  [`fixed-tuning-tank-graze.sfs.zip`](checking/tank-graze/fixed-tuning-tank-graze.sfs.zip), an FL-T400 tank standing
  on the runway, docked by a pair of Clamp-O-Tron Jr. ports to a probe of about 400 kg with an F-12 rotation servo and
  an LT-2 landing leg on it (it needs Breaking Ground). The game docks the two again as the save loads: a save made
  again would hold one vessel where this one holds two;
- the runs: `tank-graze-stock`, `tank-graze-fix` (`.txt`, `.log.gz`), ten trials each.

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

Those of automatic, and what each starts from:

- [Automatic in the hangar](../../../docs/wheels/fixed-tuning/features/editor.md):
  [`features/editor/`](features/editor); the game's *Two-Stage Lander*;
- [Automatic worked out again](../../../docs/wheels/fixed-tuning/features/reworked.md):
  [`features/reworked/`](features/reworked); the game's *Rover + Skycrane* and *Two-Stage Lander*;
- [Who carries whom](../../../docs/wheels/fixed-tuning/features/links.md): [`features/links/`](features/links); the save
  of [`checking/tank-graze/`](checking/tank-graze), and the crane of
  [`common/integration/mun-crane/`](../../common/integration/mun-crane);
- [Automatic and manual](../../../docs/wheels/fixed-tuning/features/modes.md): [`features/modes/`](features/modes); the
  rover's save made again, in [`checking/rover-eve/`](checking/rover-eve);
- [A leg put back in EVA construction](../../../docs/wheels/fixed-tuning/features/eva-leg.md):
  [`features/eva-leg/`](features/eva-leg); the lander of
  [`damper-bounce/non-regression/stock/landing-leg/`](../damper-bounce/non-regression/stock/landing-leg);
- [A tall lander with its tanks full](../../../docs/wheels/fixed-tuning/features/tall-lander.md):
  [`features/tall-lander/`](features/tall-lander), with its craft, made for it,
  [`fixed-tuning-tall-lander.craft`](features/tall-lander/fixed-tuning-tall-lander.craft);
- [A broken wheel](../../../docs/wheels/fixed-tuning/features/broken-wheel.md):
  [`features/broken-wheel/`](features/broken-wheel), with its save, made once with this mod from the rover's save
  made again, one wheel broken,
  [`fixed-tuning-broken-wheel.sfs.zip`](features/broken-wheel/fixed-tuning-broken-wheel.sfs.zip);
- [Legs off the ground](../../../docs/wheels/fixed-tuning/features/off-ground.md):
  [`features/off-ground/`](features/off-ground); the lander of
  [`damper-bounce/non-regression/stock/landing-leg/`](../damper-bounce/non-regression/stock/landing-leg).

The window's tools and the warnings, all on the rover's save made again:

- [Level on the ground](../../../docs/wheels/fixed-tuning/features/level.md): [`features/level/`](features/level);
- [The warnings in flight](../../../docs/wheels/fixed-tuning/features/warnings.md):
  [`features/warnings/`](features/warnings);
- [A change of spring spread over time](../../../docs/wheels/fixed-tuning/features/ramp.md):
  [`features/ramp/`](features/ramp);
- [A spring set in the part's window](../../../docs/wheels/fixed-tuning/features/by-hand.md):
  [`features/by-hand/`](features/by-hand).
