# The runs: integration tests

Part of [No More Workarounds](../../../README.md#integration-tests): the saves, the scripts and the `KSP.log` of every
session of the integration tests, played with this mod only. The scripts are in [`automation/`](automation).

## The scripts

`automation/_setup/setup.py` makes the game `integration` and puts the saves into it; `automation/mun-base/` and
`automation/mun-crane/` each hold `setup.py`, `run.py`, `extract.py` and `validate.py`, and
`automation/integration.py` what they share. One install:
`fix` (`automation/mods-fix.txt`). Each page tells how to run them.

The scripts read the vessel five times a second (`sample_members` of
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer)): its speed over the ground, its vertical
speed and its parts; then the position of each part against the root part, every part in the same frame; the
latitude, longitude and altitude of the root part; the position and target of each robotic part; and the Suspensions
window. `KSP.log` is read for this mod, the parts that explode, each flight started and the exceptions.

## A base on the Mun

[Integration: a base on the Mun](../../../docs/common/integration/mun-base.md). In [`mun-base/`](mun-base):

- the save: [`integration-mun-base.sfs.zip`](mun-base/integration-mun-base.sfs.zip), a player's base of 750 parts on
  the Mun, made with this mod;
- the run: [`mun-base-fix.txt`](mun-base/mun-base-fix.txt), the raw log, and
  [`mun-base-fix.log.gz`](mun-base/mun-base-fix.log.gz), the `KSP.log` of its session.

## A crane on the Mun

[Integration: a crane on the Mun](../../../docs/common/integration/mun-crane.md). In [`mun-crane/`](mun-crane):

- the save: [`integration-mun-crane.sfs.zip`](mun-crane/integration-mun-crane.sfs.zip), the crane of
  [Vessel Bodies](../../../docs/common/vessel-bodies/README.md) on the Mun, a tanker of 19.5 t hanging from its 1P4
  piston, made without this mod;
- the run: [`mun-crane-fix.txt`](mun-crane/mun-crane-fix.txt), the raw log, and
  [`mun-crane-fix.log.gz`](mun-crane/mun-crane-fix.log.gz), the `KSP.log` of its session.
