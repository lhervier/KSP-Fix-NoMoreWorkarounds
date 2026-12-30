# The runs: Damper Bounce

Part of [No More Workarounds](../../../README.md#wheels), [Damper Bounce](../../../docs/wheels/damper-bounce/README.md):
the saves, the scripts and the `KSP.log` of every session, without this mod and with it. The scripts are in
[`automation/`](automation).

## The scripts

The pages are played by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `damper-bounce`, puts the saves made without this mod and the probe's
craft into it (step 1) and saves each again with this mod (steps 2 to 7, `run-/extract-/validate-save-again.py`);
`automation/heavy-rover/`, `automation/hinge-rover/`, `automation/landing-leg/`, `automation/light-probe/`,
`automation/light-rover/` and `automation/tank-graze/` each hold `setup.py`, `run.py`, `extract.py` and
`validate.py`, `damperbounce.py` what they share, and `lightvessels.py` what the last three share on top of it. Four
installs: `stock` and `fix`, and `parallax-stock` and `parallax-fix`, the same with
[Parallax Continued](https://github.com/Gameslinx/Tessellation) and
[KSP-Mod-Bulldozer](https://github.com/lhervier/KSP-Mod-Bulldozer), whose blade the bulldozer carries
(`automation/mods-*.txt`); with this mod, the setup of a page sets `logLevel = Debug` in its `DamperBounce` node. The
pages tell how to run them.

Three saves are shared with Fixed Tuning, and lie in [`../common/`](../common/README.md): the lander by Bill Kerman,
the light rover on Eve, the probe docked to a tank. The scripts take them, and what is known of their vessels, from
[`../common/wheels.py`](../common/wheels.py). Steps 5 and 7 make the first two again, under names of this group.

The scripts of the first three pages read the vessel at every other physics step (`sample_members` of
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer)): its horizontal speed over the ground, its
altitude, whether it touches the ground, its parts. `KSP.log` is read for the wheels the game damages, the parts that
explode, and what this mod writes; those of the light vessels, the active vessel and each of its legs or wheels:
its speed over the ground, its vertical speed, its parts, and whether each leg or wheel touches the ground. The save
made again with this mod has the `ModuleSuspensionTuning` this mod wrote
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

- the save made without this mod, in [`../common/landing-leg/`](../common/landing-leg):
  [`wheels-landing-leg.sfs.zip`](../common/landing-leg/wheels-landing-leg.sfs.zip), Bill Kerman on EVA by a lander
  on LT-1 legs, on Kerbin;
- the save made again with this mod, which the installs load, `damper-bounce-landing-leg-save-again.sfs.zip`, and
  the run that made it, `save-again` (`.txt`, `.log.gz`);
- the runs: `landing-leg-stock`, `landing-leg-fix` (`.txt`, `.log.gz`).

## A light probe on the runway

[Checking the culprit: a light probe on the runway](../../../docs/wheels/damper-bounce/checking/light-probe.md). In
[`checking/light-probe/`](checking/light-probe):

- the craft made without this mod: [`damper-bounce-light-probe.craft`](checking/light-probe/damper-bounce-light-probe.craft),
  an OKTO2 probe core on three LT-05 micro landing struts, about 100 kg, launched onto the runway;
- the runs: `light-probe-stock` and `light-probe-fix` (`.txt`, `.log.gz`).

## A light rover on Eve

[Checking the culprit: a light rover on Eve](../../../docs/wheels/damper-bounce/checking/light-rover.md). In
[`checking/light-rover/`](checking/light-rover):

- the save made without this mod, in [`../common/light-rover-eve/`](../common/light-rover-eve):
  [`wheels-light-rover-eve.sfs.zip`](../common/light-rover-eve/wheels-light-rover-eve.sfs.zip), a rover of a quarter
  of a ton on four RoveMax S2 wheels at rest on Eve;
- the save made again with this mod, which the installs load: `damper-bounce-light-rover-eve-save-again.sfs.zip`, and
  the run that made it, `save-again` (`.txt`, `.log.gz`);
- the runs: `light-rover-stock` and `light-rover-fix` (`.txt`, `.log.gz`).

## A landing leg swung against a fuel tank

[Checking the culprit: a landing leg swung against a fuel tank](../../../docs/wheels/damper-bounce/checking/tank-graze.md).
In [`checking/tank-graze/`](checking/tank-graze):

- the save made without this mod, which the installs load as it is, in [`../common/tank-graze/`](../common/tank-graze):
  [`wheels-tank-graze.sfs.zip`](../common/tank-graze/wheels-tank-graze.sfs.zip), an FL-T400 tank standing on the
  runway, docked by a pair of Clamp-O-Tron Jr. ports to a probe of about 400 kg with an F-12 rotation servo and an LT-2
  landing leg on it (it needs Breaking Ground). The game docks the two again as the save loads: a save made again
  would hold one vessel where this one holds two;
- the runs: `tank-graze-stock` and `tank-graze-fix` (`.txt`, `.log.gz`), ten trials each.
