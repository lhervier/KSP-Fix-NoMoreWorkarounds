# The runs: Damper Bounce

Part of [No More Workarounds](../../../README.md#wheels), [Damper Bounce](../../../docs/wheels/damper-bounce/README.md):
the saves, the scripts and the `KSP.log` of every session, without this mod and with it. The scripts are in
[`automation/`](automation).

## The scripts

The pages are played by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `damper-bounce`, puts the saves made without this mod into it (step 1) and
saves each again with this mod (steps 2 to 6, `run-/extract-/validate-save-again.py`); `automation/heavy-rover/`,
`automation/hinge-rover/` and `automation/landing-leg/` each hold `setup.py`, `run.py`, `extract.py` and
`validate.py`, and `damperbounce.py` what they share. Four installs: `stock` and `fix`, and `parallax-stock` and
`parallax-fix`, the same with [Parallax Continued](https://github.com/Gameslinx/Tessellation) and
[KSP-Mod-Bulldozer](https://github.com/lhervier/KSP-Mod-Bulldozer), whose blade the bulldozer carries
(`automation/mods-*.txt`); with this mod, the setup of a page sets `logLevel = Debug` in its `DamperBounce` node. The
pages tell how to run them.

The scripts read the vessel at every other physics step (`sample_members` of
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer)): its horizontal speed over the ground, its
altitude, whether it touches the ground, its parts. `KSP.log` is read for the wheels the game damages, the parts that
explode, and what this mod writes. The save made again with this mod has the `ModuleSuspensionTuning` this mod wrote
into each wheel taken out, and keeps the setting of every suspension, left to the game or set by hand.

## A heavy rover on Eve

[Checking the culprit: a heavy rover on Eve](../../../docs/wheels/damper-bounce/checking/heavy-rover.md). In
[`checking/heavy-rover/`](checking/heavy-rover):

- the saves made without this mod:
  [`damper-bounce-heavy-rover.sfs.zip`](checking/heavy-rover/damper-bounce-heavy-rover.sfs.zip), a rover of 14 t on
  six TR-2L wheels at rest on Eve, and
  [`damper-bounce-bulldozer.sfs.zip`](checking/heavy-rover/damper-bounce-bulldozer.sfs.zip), the same with a blade
  of KSP-Mod-Bulldozer in place of one of its ore tanks;
- the saves made again with this mod, which the installs load: `damper-bounce-heavy-rover-save-again` and
  `damper-bounce-bulldozer-save-again` (`.sfs.zip`), and the runs that made them, `save-again-heavy-rover` and
  `save-again-bulldozer` (`.txt`, `.log.gz`);
- the runs, a raw log and a `KSP.log` per install: `heavy-rover-stock`, `heavy-rover-fix`,
  `heavy-rover-parallax-stock`, `heavy-rover-parallax-fix` (`.txt`, `.log.gz`).

## A rover lowered onto its wheels on Eve

[Checking the culprit: a rover lowered onto its wheels on Eve](../../../docs/wheels/damper-bounce/checking/hinge-rover.md).
In [`checking/hinge-rover/`](checking/hinge-rover):

- the saves made without this mod:
  [`damper-bounce-hinge-rover.sfs.zip`](checking/hinge-rover/damper-bounce-hinge-rover.sfs.zip), a base of 5 t held
  up on its hinges on Eve, its springs left to the game, and
  [`damper-bounce-hinge-rover-springs-by-hand.sfs.zip`](checking/hinge-rover/damper-bounce-hinge-rover-springs-by-hand.sfs.zip),
  the same, its springs set by hand;
- the saves made again with this mod: `damper-bounce-hinge-rover-save-again` and
  `damper-bounce-hinge-rover-springs-by-hand-save-again` (`.sfs.zip`), and the runs that made them,
  `save-again-hinge-rover` and `save-again-hinge-rover-springs-by-hand` (`.txt`, `.log.gz`);
- the runs: `hinge-rover-stock`, `hinge-rover-fix` (`.txt`, `.log.gz`).

## A landing leg placed alone

[A landing leg placed alone](../../../docs/wheels/damper-bounce/non-regression/stock/landing-leg.md). In
[`non-regression/stock/landing-leg/`](non-regression/stock/landing-leg):

- the save made without this mod:
  [`damper-bounce-landing-leg.sfs.zip`](non-regression/stock/landing-leg/damper-bounce-landing-leg.sfs.zip), Bill
  Kerman on EVA by a lander on LT-1 legs, on Kerbin;
- the save made again with this mod, `damper-bounce-landing-leg-save-again.sfs.zip`, and the run that made it,
  `save-again` (`.txt`, `.log.gz`);
- the runs: `landing-leg-stock`, `landing-leg-fix` (`.txt`, `.log.gz`).
