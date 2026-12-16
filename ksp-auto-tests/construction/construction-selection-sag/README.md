# The runs: Construction Selection Sag

Part of [No More Workarounds](../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Selection Sag Fix](../../../docs/construction/construction-selection-sag/README.md): the saves, the
scripts and the `KSP.log` of every session, without this mod and with it. The scripts are in
[`automation/`](automation).

## The scripts

The page is played by the scripts of [`automation/`](automation), on the model of every page "played by a script":
`automation/_setup/setup.py` makes the game `construction-selection-sag`, puts the save made without this mod into it
(step 1) and saves it again with this mod (step 2, `run-/extract-/validate-save-again.py`); `automation/time-warp/`
holds `setup.py`, `run.py`, `extract.py` and `validate.py`, and `constructionselectionsag.py` what they share. Two
installs: `stock` and `fix` (`automation/mods-stock.txt`, `mods-fix.txt`); with this mod, the setup of the page sets
`logLevel = Debug` in its `ConstructionSelectionSag` node. The page tells how to run them.

The scripts read how far the XL girder of the frame rises above flat, and how many of the short girder's colliders are
triggers (`locate_part` of KSP-Util-MCPServer); `construction_tool` opens the construction panel and picks its tools,
`mouse_click` clicks the short girder, `set_warp` warps time. `KSP.log` is read for what this mod writes.

## A selected part through a time warp

[Checking a selected part through a time warp](../../../docs/construction/construction-selection-sag/checking/time-warp.md).
In [`checking/time-warp/`](checking/time-warp):

- the save made without this mod, the one of the GIF of the page of the fix:
  [`construction-selection-sag-time-warp.sfs.zip`](checking/time-warp/construction-selection-sag-time-warp.sfs.zip),
  the frame of girders on the runway, Bill, Bob and Jebediah on EVA next to it;
- the save made again with this mod, which both installs load:
  [`construction-selection-sag-time-warp-save-again.sfs.zip`](checking/time-warp/construction-selection-sag-time-warp-save-again.sfs.zip),
  and the run that made it, `save-again` (`.txt`, `.log.gz`);
- the runs, a raw log and a `KSP.log` per install: `time-warp-stock`, `time-warp-fix` (`.txt`, `.log.gz`).
