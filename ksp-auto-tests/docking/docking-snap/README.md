# The runs: Docking Snap

Part of [No More Workarounds](../../../README.md#docking), [Docking Snap](../../../docs/docking/docking-snap/README.md):
the saves, the scripts and the `KSP.log` of every session, without this mod and with it. The scripts are in
[`automation/`](automation).

## Autostruts across the ports

[Checking Docking Snap: autostruts across the ports](../../../docs/docking/docking-snap/checking/autostruts.md), played
by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `docking-snap` and puts the saves into it, `automation/autostruts/` holds
`setup.py`, `run.py`, `extract.py` and `validate.py`, and `dockingsnap.py` what they share. Two installs: `stock` and
`fix` (`automation/mods-stock.txt`, `mods-fix.txt`). The page tells how to run them.

`run.py` reads the ports (`list_docking_ports`), the window of the lander's port (`read_part_menus`) and the autostruts
as *Show Autostruts* draws them (`list_autostruts`); they go into the raw log as the tools return them. `KSP.log` is
only read for what this mod writes and for the versions.

In [`checking/autostruts/`](checking/autostruts):

- the saves: a station of 359 parts in orbit around the Mun and a lander of 54 parts, about 70 cm from one of its ports
  and coming at 5 cm/s, the lander's autostruts set to the heaviest part
  ([`docking-snap-heaviest-mun.sfs.zip`](checking/autostruts/docking-snap-heaviest-mun.sfs.zip)), to the root
  ([`docking-snap-root-mun.sfs.zip`](checking/autostruts/docking-snap-root-mun.sfs.zip)) and to the grandparent
  ([`docking-snap-grandparent-mun.sfs.zip`](checking/autostruts/docking-snap-grandparent-mun.sfs.zip)); and the two
  docked in place by this mod, the alignment 30 % through its course
  ([`docking-snap-aligning-mun.sfs.zip`](checking/autostruts/docking-snap-aligning-mun.sfs.zip));
- the runs, a raw log and a `KSP.log` per install: `autostruts-stock`, `autostruts-fix` (`.txt`, `.log.gz`).

## Ports that align by themselves

[Checking Docking Snap: ports that align by themselves](../../../docs/docking/docking-snap/checking/auto-align.md), played
by `automation/auto-align/`. In [`checking/auto-align/`](checking/auto-align): the save of a rover facing a base on the runway
([`docking-snap-rover-runway.sfs.zip`](checking/auto-align/docking-snap-rover-runway.sfs.zip)), and the runs
`auto-align-stock`, `auto-align-fix` (`.txt`, `.log.gz`). The lander's save is that of the page above.

## Several pairs of ports at once

[Checking Docking Snap: several pairs of ports at once](../../../docs/docking/docking-snap/checking/several-pairs.md),
played by `automation/several-pairs/`. In [`checking/several-pairs/`](checking/several-pairs): four saves of two modules of a
base, 18 parts each at least, that face each other with two or three ports, on the runway
([`docking-snap-two-pairs-runway.sfs.zip`](checking/several-pairs/docking-snap-two-pairs-runway.sfs.zip),
[`docking-snap-three-pairs-runway.sfs.zip`](checking/several-pairs/docking-snap-three-pairs-runway.sfs.zip)) and in orbit
([`docking-snap-two-pairs-orbit.sfs.zip`](checking/several-pairs/docking-snap-two-pairs-orbit.sfs.zip),
[`docking-snap-unmatched-orbit.sfs.zip`](checking/several-pairs/docking-snap-unmatched-orbit.sfs.zip), one port built 30 mm
off), and the runs `several-pairs-stock`, `several-pairs-fix` (`.txt`, `.log.gz`).
