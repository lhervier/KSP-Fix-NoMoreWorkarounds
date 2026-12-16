# Checking a part in hand through a time warp

Part of [No More Workarounds](../../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Warp Fall Fix](../README.md#checked): the two rovers of the GIF, the ladder of one of them held in EVA
construction mode with the Place tool, time warped while it is in hand, released; the game then saved and loaded
again. On stock and with this mod as installed.

<img src="../imgs/warp-fall.gif" width="640" alt="On stock: Bill between the two rovers, the ladder of the left one in hand; time warps, and back to normal time the batteries of both rovers drop under their frame and solar panels go missing from their roofs">

*The rovers of this page, on stock: Bill holds the ladder of the left rover with the Place tool, then warps time.*

Two readings, both from the game, by KSP-Util-MCPServer: where each physicsless part of both rovers sits on the part
it is attached to (`locate_part`), and which of them are still on their rover (`list_parts`).

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with the Breaking Ground expansion,
Harmony, ModuleManager, KSP Community Fixes 1.41.1, and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Two installs: *on
stock*, without this mod; *with this mod*, as installed.

## The protocol

The scene of the GIF, north of the runway: Bill, an engineer, on EVA between two rovers. Each rover carries six Z-400
batteries under its frame and six OX-STAT solar panels, twelve physicsless parts, and a ladder; Jebediah is aboard one
of them. Each gesture is played from the save loaded again:

- **The ladder in hand** (`ladder-held`), as in the GIF. Open the construction panel with the Place tool, click the
  ladder of Rover A: Bill detaches it, and it follows the mouse.
- **Nothing in hand** (`nothing-held`), the control: the construction panel open with the Place tool, nothing
  clicked.

Each time:

1. Load the save, wait until every craft lies still, read the parts.
2. The gesture; read the parts.
3. Warp time at 5x for a few seconds (about 20 seconds of game time), then back to normal time; wait until every craft
   lies still (30 seconds at most), read the parts.
4. Close the construction panel, which drops the ladder on the ground; wait until every craft lies still, read the
   parts.
5. Save the game, load that save, wait until every craft lies still, read the parts.

The save made without this mod,
[`construction-warp-fall-time-warp.sfs.zip`](../../../../ksp-auto-tests/construction/construction-warp-fall/checking/time-warp/construction-warp-fall-time-warp.sfs.zip),
is the starting point: loaded once with this mod, the game saved again once every craft has come to rest, and what
this mod wrote into the save taken out,
[`construction-warp-fall-time-warp-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-warp-fall/checking/time-warp/construction-warp-fall-time-warp-save-again.sfs.zip)
is the save both installs load. Unzip it into the folder of a sandbox game and load it from that game.

## The physicsless parts after each gesture

How far the farthest physicsless part of each rover went from where it sat once the save was loaded, on stock:

| gesture | rover | held | after the warp | released | loaded again |
|---|---|---|---|---|---|
| ladder-held | Rover A | 0.000 m | 778.286 m | 786.112 m | 0.000 m |
| ladder-held | Rover B | 0.000 m | 2.155 m | 2.155 m | 0.000 m |
| nothing-held | Rover A | 0.000 m | 0.000 m | 0.000 m | 0.000 m |
| nothing-held | Rover B | 0.000 m | 0.000 m | 0.000 m | 0.000 m |

How many of the twelve left their place by more than 1 cm, and how many are gone from their rover, on stock:

| gesture | rover | held | after the warp | released | loaded again |
|---|---|---|---|---|---|
| ladder-held | Rover A | 0 moved, 0 gone | 11 moved, 1 gone | 11 moved, 1 gone | 0 moved, 1 gone |
| ladder-held | Rover B | 0 moved, 0 gone | 10 moved, 2 gone | 10 moved, 2 gone | 0 moved, 2 gone |
| nothing-held | Rover A | 0 moved, 0 gone | 0 moved, 0 gone | 0 moved, 0 gone | 0 moved, 0 gone |
| nothing-held | Rover B | 0 moved, 0 gone | 0 moved, 0 gone | 0 moved, 0 gone | 0 moved, 0 gone |

With this mod, every cell of the first table reads 0.000 m, and every cell of the second 0 moved, 0 gone.

## What the measurements say

**On stock, back to normal time after a warp with the ladder in hand, the physicsless parts of both rovers have left
their place, and three solar panels have exploded; released, the ladder leaves them where they fell; the game saved
and loaded again puts back those still on their rover. With this mod as installed, none moves.** Held, the ladder
changes nothing yet: every part is still where it sat. Back from the warp on stock, every battery lies 0.85 m from
its place, turned over under the frame, and the solar panels left on the roofs 2.16 m from theirs; one panel of
Rover A falls through the ground and is still falling, 786 m below its place, once the ladder is released. Three
panels are gone, one from Rover A and two from Rover B: `KSP.log` tells each time `solarPanels5 Exploded!!`. Both
rovers then crawl, brakes on: still moving after 30 seconds. Released, the ladder leaves every part where it fell.
Saved and loaded again, the game puts each part still on its rover back in place, as their saved position on the
vessel never changed; the exploded panels stay lost. The control, the same warp with nothing in hand, moves no part:
the bug lies in the held part. With this mod, no part moves, none explodes, and the rovers lie still; `KSP.log` tells
each part this mod kept in place when the rovers came off rails, 25 of them (the twelve of each rover and the ladder
of Rover B):

```
[NMW/ConstructionWarpFall] [DEBUG] Pile rechargeable Z-400 (77398866) kept kinematic after unpacking: a part is held in EVA construction mode
```

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves, and move the mouse pointer: nobody may use
the mouse meanwhile. In
[`ksp-auto-tests/construction/construction-warp-fall/automation/`](../../../../ksp-auto-tests/construction/construction-warp-fall/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `construction-warp-fall`, and the save made without this mod put into it | `_setup` | `python setup.py --step 1` |
| The save saved again with this mod | `_setup` | `python setup.py --step 2` |
| The install: on stock, or with this mod | `time-warp` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `time-warp` | `python run.py --install stock --log time-warp-stock.log.gz > time-warp-stock.txt` |

With this mod, `setup.py` sets `logLevel = Debug` in its `ConstructionWarpFall` node, for `KSP.log` to tell each part
it keeps in place. `run.py` clicks the ladder with the mouse, as a player does: the camera aimed at it as its Aim
Camera button does, 10 m away, turned to where it shows best, then a click where the game sees the pointer over it.
It warps time with `set_warp`, and saves the game after each gesture as
`construction-warp-fall-time-warp-save-again-<gesture>`, in the same game. It prints a raw log: a section per step,
one line per reading of the game. From it and the `KSP.log` of the session, `extract.py` writes the tables of this
page, and `validate.py --install stock` (or `fix`) checks what this page says of them, one PASS or FAIL per claim: on
both, that each rover holds its 19 parts once loaded, that the click put the ladder in hand and closing the panel
dropped it on its own, the panel open on the Place tool through the warp, time warped each time, every craft at rest
at each wait, no part moved yet once the ladder is in hand, and the control moving none throughout; on stock, that
the farthest physicsless part of each rover lies more than 0.3 m from its place after the warp and once released,
and that loaded again, those still on their rover are back in place; with this mod, that no part leaves its place or
its rover, that every craft comes to rest after the warp, and that `KSP.log` tells 24 parts kept in place at least
and no part exploded. Each script tells how to run it.

Step 2 of `_setup` makes the save this page loads: it installs this mod, loads the save made without it, waits until
every craft lies still, reads the parts, saves the game and takes out of the save what this mod wrote. It checks what
it made, one PASS or FAIL per claim: this mod running, every craft at rest, each rover with its 19 parts and its
twelve physicsless parts, the save holding both rovers and Bill as the save it started from, and nothing of this mod
left in it.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/construction/construction-warp-fall/checking/time-warp/`](../../../../ksp-auto-tests/construction/construction-warp-fall/checking/time-warp/):

- the save made without this mod, the rovers of the GIF: [`construction-warp-fall-time-warp.sfs.zip`](../../../../ksp-auto-tests/construction/construction-warp-fall/checking/time-warp/construction-warp-fall-time-warp.sfs.zip);
- the save made again with this mod, which every run loads:
  [`construction-warp-fall-time-warp-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-warp-fall/checking/time-warp/construction-warp-fall-time-warp-save-again.sfs.zip);
- saving it again (step 2 of `_setup`):
  [`save-again.txt`](../../../../ksp-auto-tests/construction/construction-warp-fall/checking/time-warp/save-again.txt),
  [`save-again.log.gz`](../../../../ksp-auto-tests/construction/construction-warp-fall/checking/time-warp/save-again.log.gz);
- on stock: [`time-warp-stock.txt`](../../../../ksp-auto-tests/construction/construction-warp-fall/checking/time-warp/time-warp-stock.txt),
  [`time-warp-stock.log.gz`](../../../../ksp-auto-tests/construction/construction-warp-fall/checking/time-warp/time-warp-stock.log.gz);
- this mod as installed: [`time-warp-fix.txt`](../../../../ksp-auto-tests/construction/construction-warp-fall/checking/time-warp/time-warp-fix.txt),
  [`time-warp-fix.log.gz`](../../../../ksp-auto-tests/construction/construction-warp-fall/checking/time-warp/time-warp-fix.log.gz).
