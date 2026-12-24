# The runs: Suspension Colliders

Part of [No More Workarounds](../../../README.md#wheels),
[Suspension Colliders](../../../docs/wheels/suspension-colliders/README.md): the saves, the scripts and the `KSP.log` of
every session, without this mod and with it. The scripts are in [`automation/`](automation).

## The scripts

The pages are played by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `suspension-colliders`, puts the saves made without this mod into it (step
1) and saves each again with this mod (steps 2 and 3, `run-/extract-/validate-save-again.py`); `automation/lone-wheel/`
and `automation/lone-wheel-mun/` each hold `setup.py`, `run.py`, `extract.py` and `validate.py`, and
`suspensioncolliders.py` what they share. Two installs: `stock` and `fix` (`automation/mods-*.txt`). The pages tell how
to run them. `automation/landing-legs/`, on the same model, launches two crafts that step 1 puts into the game, in two
installs of its own, `kpbs-stock` and `kpbs-fix`.

The scripts read both wheels together (`sample_members` of
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer)): their height, their vertical speed, their lean,
whether their tyre touches the ground, how deep their suspension is, their spring and damper. `KSP.log` is read for this
mod, the colliders it holds still and the parts that explode. The saves made again with this mod have what it wrote
into them taken out, and keep the setting of every suspension.

## A lone wheel on the runway

[Checking the culprit: a lone wheel on the runway](../../../docs/wheels/suspension-colliders/checking/lone-wheel.md). In
[`checking/lone-wheel/`](checking/lone-wheel):

- the save made without this mod:
  [`suspension-colliders-lone-wheel.sfs.zip`](checking/lone-wheel/suspension-colliders-lone-wheel.sfs.zip), that of
  [parts lying alone on the runway](../../stock-workarounds/lone-parts/checking/runway/lone-parts-runway.sfs.zip), the
  springs of one of its two TR-2L wheels set by hand, in the file;
- the save made again with this mod, `suspension-colliders-lone-wheel-save-again.sfs.zip`, and the run that made it,
  `save-again` (`.txt`, `.log.gz`);
- the runs: `lone-wheel-stock`, `lone-wheel-fix` (`.txt`, `.log.gz`).

## A lone wheel on the Mun

[A lone wheel on the Mun](../../../docs/wheels/suspension-colliders/non-regression/stock/lone-wheel-mun.md). In
[`non-regression/stock/lone-wheel-mun/`](non-regression/stock/lone-wheel-mun):

- the save made without this mod:
  [`suspension-colliders-lone-wheel-mun.sfs.zip`](non-regression/stock/lone-wheel-mun/suspension-colliders-lone-wheel-mun.sfs.zip),
  that of [parts lying alone on the Mun](../lifted-wheel-contact/checking/lone-wheel/lifted-wheel-contact-lone-wheel.sfs.zip);
- the save made again with this mod, `suspension-colliders-lone-wheel-mun-save-again.sfs.zip`, and the run that made it,
  `save-again` (`.txt`, `.log.gz`);
- the runs: `lone-wheel-mun-stock`, `lone-wheel-mun-fix` (`.txt`, `.log.gz`).

## With Kerbal Planetary Base Systems

[Kerbal Planetary Base Systems: landing legs](../../../docs/wheels/suspension-colliders/non-regression/kerbal-planetary-base-systems/landing-legs.md).
In [`non-regression/kerbal-planetary-base-systems/landing-legs/`](non-regression/kerbal-planetary-base-systems/landing-legs):

- the two landers, `suspension-colliders-bigfoot.craft` and `suspension-colliders-little-bigfoot.craft`;
- the runs: `landing-legs-kpbs-stock`, `landing-legs-kpbs-fix` (`.txt`, `.log.gz`).
