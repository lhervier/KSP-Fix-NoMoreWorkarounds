# The runs: Lifted Wheel Contact

Part of [No More Workarounds](../../../README.md#wheels),
[Lifted Wheel Contact](../../../docs/wheels/lifted-wheel-contact/README.md): the save, the scripts and the `KSP.log` of
every session, without this mod and with it. The scripts are in [`automation/`](automation).

## The scripts

`automation/_setup/setup.py` makes the game `lifted-wheel-contact` and puts the save into it; the save is not made again
with this mod, whose wheels would then lie on their brackets from the start, their tyres never touching the ground.
`automation/lone-wheel/` holds `setup.py`, `run.py`, `extract.py` and `validate.py`, and `liftedwheelcontact.py` what they
share. Two installs: `stock` and `fix` (`automation/mods-*.txt`). The page tells how to run them.

The scripts read both wheels together at every physics step (`sample_members` of
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer)): their situation, whether the game holds them
landed, whether their tyre touches the ground; then `persistent.sfs`, as the tracking station saves it.

## A lone wheel on the Mun

[Checking the culprit: a lone wheel on the Mun](../../../docs/wheels/lifted-wheel-contact/checking/lone-wheel.md). In
[`checking/lone-wheel/`](checking/lone-wheel):

- the save made without this mod:
  [`lifted-wheel-contact-lone-wheel.sfs.zip`](checking/lone-wheel/lifted-wheel-contact-lone-wheel.sfs.zip), that of
  [parts lying alone on the Mun](../suspension-colliders/non-regression/stock/lone-wheel-mun/suspension-colliders-lone-wheel-mun.sfs.zip),
  turned into a sandbox game (`Mode = SANDBOX`, in the file);
- the runs: `lone-wheel-stock`, `lone-wheel-fix` (`.txt`, `.log.gz`).
