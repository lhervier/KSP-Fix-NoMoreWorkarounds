# The runs: Construction Laser

Part of [No More Workarounds](../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Laser Fix](../../../docs/construction/construction-laser/README.md): the saves, the scripts and the
`KSP.log` of every session, without this mod and with it. The scripts are in [`automation/`](automation).

## The scripts

The page is played by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `construction-laser`, puts the save made without this mod into it (step 1)
and saves it again with this mod (step 2, `run-/extract-/validate-save-again.py`); `automation/weld/` holds
`setup.py`, `run.py`, `extract.py` and `validate.py`, and `constructionlaser.py` what they share. Two installs:
`stock` and `fix` (`automation/mods-stock.txt`, `mods-fix.txt`), both in French; with this mod, the setup of the page
sets `logLevel = Debug` in its `ConstructionLaser` node.

The scripts read the engineer's state (`KerbalEVA`, by `sample_members` of KSP-Util-MCPServer), the parts of the
stand and their titles (`list_parts`), and the part the attached cone hangs from (`locate_part`).
`construction_tool` opens the construction panel and picks the Place tool, `mouse_click` clicks the nose cone, then
the side of the pod. `KSP.log` is read for what this mod writes, and for `Kerbal is not an engineer!`.

## An engineer attaching a part, in French

[Checking an engineer attaching a part, in French](../../../docs/construction/construction-laser/checking/weld.md).
In [`checking/weld/`](checking/weld):

- the save made without this mod, the one of the page of the fix:
  [`construction-laser-weld.sfs.zip`](checking/weld/construction-laser-weld.sfs.zip), Bill on EVA on Kerbin, next to
  a Mk1 pod standing on three small nose cones;
- the save made again with this mod, which both installs load:
  [`construction-laser-weld-save-again.sfs.zip`](checking/weld/construction-laser-weld-save-again.sfs.zip), and the
  run that made it, `save-again` (`.txt`, `.log.gz`);
- the runs, a raw log and a `KSP.log` per install: `weld-stock`, `weld-fix` (`.txt`, `.log.gz`).
