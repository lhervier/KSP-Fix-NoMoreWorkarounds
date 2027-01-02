# The runs: integration tests

Part of [No More Workarounds](../../../README.md#integration-tests): the saves, the scripts and the `KSP.log` of every
session of the integration tests. The base, the crane and the undocking of one pair of two are played with this mod only, the rover on a truck and the
planes in stock KSP too. The scripts are in [`automation/`](automation).

## The scripts

`automation/_setup/setup.py` makes the game `integration` and puts the saves into it; `automation/mun-base/`,
`automation/mun-crane/`, `automation/rover-on-a-truck/`, `automation/planes-landing/` and `automation/undocking-one-pair/` each hold `setup.py`, `run.py`, `extract.py` and
`validate.py`; `automation/integration.py` holds what they share, `automation/rovertruck.py` what is the rover's alone,
`automation/onepair.py` what is the undocking's, `automation/planes.py` what is the planes' (the autoland itself is in [`autoland.py`](../../autoland.py), shared with a
page of Fixed Tuning). The installs: `stock`, without this mod (`automation/mods-stock.txt`), for the
rover on a truck only, and `fix`, with it (`automation/mods-fix.txt`); for the planes, the same two with MechJeb,
`mechjeb-stock` and `mechjeb-fix` (`automation/mods-mechjeb-stock.txt`, `automation/mods-mechjeb-fix.txt`). Each page tells how to run them.

On the base and the crane, the scripts read the vessel five times a second (`sample_members` of
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer)): its speed over the ground, its vertical
speed and its parts; then the position of each part against the root part, every part in the same frame; the
latitude, longitude and altitude of the root part; the position and target of each robotic part; and the Suspensions
window. On the truck, they read both vessels 25 times a second: where the rover's root part stands in the frame of the
truck's, how far it leans, the truck's speed, and the parts of each. On the planes, at every physics step from 100 m of
altitude down: the speeds, the place and the parts of the plane, how far each landing gear is pushed in, and its spring. On the
crafts of the undocking, at every physics step: the vertical speed, the altitude and the parts. `KSP.log` is read for this mod, the parts that explode, each flight started and the exceptions.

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

## A rover on a truck

[Integration: a rover on a truck](../../../docs/common/integration/rover-on-a-truck.md). In
[`rover-on-a-truck/`](rover-on-a-truck):

- the save: [`integration-rover-on-a-truck.sfs.zip`](rover-on-a-truck/integration-rover-on-a-truck.sfs.zip), a truck of
  6 t on flat grass, a rover of 0.26 t parked on its deck, no setting of this mod in it;
- the runs, the raw log and the `KSP.log` of the session of each:
  [`rover-on-a-truck-stock.txt`](rover-on-a-truck/rover-on-a-truck-stock.txt) and
  [`rover-on-a-truck-stock.log.gz`](rover-on-a-truck/rover-on-a-truck-stock.log.gz) in stock KSP,
  [`rover-on-a-truck-fix.txt`](rover-on-a-truck/rover-on-a-truck-fix.txt) and
  [`rover-on-a-truck-fix.log.gz`](rover-on-a-truck/rover-on-a-truck-fix.log.gz) with this mod.

## Planes landing

[Integration: planes landing](../../../docs/common/integration/planes-landing.md). In
[`planes-landing/`](planes-landing):

- the saves: [`integration-aeris-3a.sfs.zip`](planes-landing/integration-aeris-3a.sfs.zip) and
  [`integration-stearwing-a300.sfs.zip`](planes-landing/integration-stearwing-a300.sfs.zip), each plane in the air 13 km
  from the runway, made in stock KSP with MechJeb;
- the runs, the raw log and the `KSP.log` of the session of each:
  [`planes-landing-mechjeb-stock.txt`](planes-landing/planes-landing-mechjeb-stock.txt) and
  [`planes-landing-mechjeb-stock.log.gz`](planes-landing/planes-landing-mechjeb-stock.log.gz) in stock KSP,
  [`planes-landing-mechjeb-fix.txt`](planes-landing/planes-landing-mechjeb-fix.txt) and
  [`planes-landing-mechjeb-fix.log.gz`](planes-landing/planes-landing-mechjeb-fix.log.gz) with this mod.

## One pair of two undocked

[Integration: one pair of two undocked](../../../docs/common/integration/undocking-one-pair.md). In
[`undocking-one-pair/`](undocking-one-pair):

- the crafts: [`UndockBouncer.craft`](undocking-one-pair/UndockBouncer.craft), a rover held under an arch by two pairs of docking
  ports, and [`DecoupleBouncer.craft`](undocking-one-pair/DecoupleBouncer.craft), by a decoupler and a pair of ports, both from the
  [issue 207](https://github.com/KSPModdingLibs/KSPCommunityFixes/issues/207) of KSP Community Fixes;
- the run: [`undocking-one-pair-fix.txt`](undocking-one-pair/undocking-one-pair-fix.txt), the raw log, and
  [`undocking-one-pair-fix.log.gz`](undocking-one-pair/undocking-one-pair-fix.log.gz), the `KSP.log` of its session.
