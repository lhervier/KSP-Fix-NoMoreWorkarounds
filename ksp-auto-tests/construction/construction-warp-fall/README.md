# The runs: Construction Warp Fall

Part of [No More Workarounds](../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Warp Fall Fix](../../../docs/construction/construction-warp-fall/README.md): the saves, the scripts and
the `KSP.log` of every session, without this mod and with it. The scripts are in [`automation/`](automation).

## The scripts

The page is played by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `construction-warp-fall`, puts the save made without this mod into it
(step 1) and saves it again with this mod (step 2, `run-/extract-/validate-save-again.py`); `automation/time-warp/`
holds `setup.py`, `run.py`, `extract.py` and `validate.py`, and `constructionwarpfall.py` what they share. Two
installs: `stock` and `fix` (`automation/mods-stock.txt`, `mods-fix.txt`); with this mod, the setup of the page sets
`logLevel = Debug` in its `ConstructionWarpFall` node. The page tells how to run them.

The scripts read where each physicsless part of both rovers sits on the part it is attached to (`locate_part` of
KSP-Util-MCPServer), and which parts are still on each rover (`list_parts`); `construction_tool` opens the construction
panel, picks the Place tool and closes the panel, `mouse_click` clicks the ladder, `set_warp` warps time. `KSP.log` is
read for what this mod writes, and for the parts that explode.

## A part in hand through a time warp

[Checking a part in hand through a time warp](../../../docs/construction/construction-warp-fall/checking/time-warp.md).
In [`checking/time-warp/`](checking/time-warp):

- the save made without this mod, the one of the page of the fix:
  [`construction-warp-fall-time-warp.sfs.zip`](checking/time-warp/construction-warp-fall-time-warp.sfs.zip), Bill on
  EVA north of the runway between two rovers;
- the save made again with this mod, which both installs load:
  [`construction-warp-fall-time-warp-save-again.sfs.zip`](checking/time-warp/construction-warp-fall-time-warp-save-again.sfs.zip),
  and the run that made it, `save-again` (`.txt`, `.log.gz`);
- the runs, a raw log and a `KSP.log` per install: `time-warp-stock`, `time-warp-fix` (`.txt`, `.log.gz`).
