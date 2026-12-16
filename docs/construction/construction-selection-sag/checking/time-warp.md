# Checking a selected part through a time warp

Part of [No More Workarounds](../../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Selection Sag Fix](../README.md#checked): the frame of girders of the GIF, its short girder selected in
EVA construction mode with the Move tool, then with the Rotate tool, time warped while it is selected, released; the
game then saved and loaded again. On stock and with this mod as installed.

<img src="../imgs/selection-sag.gif" width="640" alt="On stock: the girder frame on the runway, the girder at its near end selected with the Move tool; time warps and the frame drops onto that end, which sinks into the ground">

*The frame of this page, on stock: Bill selects the short girder with the Move tool, then warps time.*

Two readings, both from the game, by KSP-Util-MCPServer (`locate_part`): how far the long girder of the frame rises
above flat, and how many of the short girder's colliders are triggers (a trigger bears no weight).

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with the Breaking Ground expansion,
Harmony, ModuleManager, KSP Community Fixes 1.41.1, and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Two installs: *on
stock*, without this mod; *with this mod*, as installed.

## The protocol

The frame of the GIF, on the runway: a Modular Girder Segment XL lying on the ground with three EAS-1 seats on top; at
its near end, a short Modular Girder Segment holds that end up off the ground. Bill, an engineer, is out on EVA next to
it, with Bob and Jebediah. Each gesture is played from the save loaded again:

- **Move**, as in the GIF. Open the construction panel with the Move tool, click the short girder: it is selected.
- **Rotate.** The same with the Rotate tool.
- **Nothing selected** (`nothing-selected`), the control: the construction panel open with the Move tool, nothing clicked.

Each time:

1. Load the save, wait until every craft lies still, read the frame.
2. The gesture; read the frame.
3. Warp time at 5x for a few seconds (about 20 seconds of game time), then back to normal time; wait until every craft lies still, read the frame.
4. Pick the Place tool, which releases the girder; close the construction panel; wait until every craft lies still,
   read the frame.
5. Save the game, load that save, wait until every craft lies still, read the frame.

The save made without this mod, the frame of the GIF,
[`construction-selection-sag-time-warp.sfs.zip`](../../../../ksp-auto-tests/construction/construction-selection-sag/checking/time-warp/construction-selection-sag-time-warp.sfs.zip),
is the starting point: loaded once with this mod, the game saved again once every craft has come to rest, and what
this mod wrote into the save taken out,
[`construction-selection-sag-time-warp-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-selection-sag/checking/time-warp/construction-selection-sag-time-warp-save-again.sfs.zip)
is the save both installs load. Unzip it into the folder of a sandbox game and load it from that game.

## The frame after each gesture

On stock:

| gesture | loaded | triggers, selected | selected | after the warp | triggers, released | released | loaded again |
|---|---|---|---|---|---|---|---|
| move | 9.1° | 1 of 1 | 9.1° | -0.1° | 0 of 1 | -0.1° | -0.1° |
| rotate | 9.1° | 1 of 1 | 9.1° | -0.1° | 0 of 1 | -0.1° | -0.1° |
| nothing-selected | 9.1° | 0 of 1 | 9.1° | 9.1° | 0 of 1 | 9.1° | 9.1° |

With this mod:

| gesture | loaded | triggers, selected | selected | after the warp | triggers, released | released | loaded again |
|---|---|---|---|---|---|---|---|
| move | 9.1° | 1 of 1 | 9.1° | 9.1° | 0 of 1 | 9.1° | 9.1° |
| rotate | 9.1° | 1 of 1 | 9.1° | 9.1° | 0 of 1 | 9.1° | 9.1° |
| nothing-selected | 9.1° | 0 of 1 | 9.1° | 9.1° | 0 of 1 | 9.1° | 9.1° |

The angles are how far the long girder rises above flat, at each reading; the triggers, how many of the short girder's
colliders are triggers, while it is selected (none for `nothing-selected`) and once released.

## What the measurements say

**On stock, the frame drops onto the short girder selected with the Move or the Rotate tool as soon as time warps,
and stays flat once the girder is released, even after the game is saved and loaded again; with this mod as installed,
it stays raised.** On stock, selecting the short girder turns its only collider into a trigger: it no longer bears any
weight, yet nothing moves while nothing jolts the frame, still 9.1° above flat. The warp is the jolt: back to normal
time, the frame lies flat on the runway, its long girder at -0.1°, the short one in the ground. Released, the girder
is solid again, but the frame rests on it as it is, flat; the save keeps it so, and the game loaded again shows it
flat. The control, the same warp with nothing selected, leaves the frame at 9.1° throughout: the bug lies in the
selection. With this mod, the frame keeps its 9.1° through the warp, once released and once loaded again, though the
selected girder's collider is a trigger just as on stock; `KSP.log` tells once per selection that this mod held the
frame, and let it go when the girder was released:

```
[NMW/ConstructionSelectionSag] [DEBUG] Holding 4 Rigidbody(ies) of SelectionSag, 4 in all
[NMW/ConstructionSelectionSag] [DEBUG] Letting go 4 Rigidbody(ies) of SelectionSag: the selection changed
```

Four, not five: the selected girder has no `Rigidbody` of its own while selected, the stock code makes it physicsless.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves, and move the mouse pointer: nobody may use
the mouse meanwhile. In
[`ksp-auto-tests/construction/construction-selection-sag/automation/`](../../../../ksp-auto-tests/construction/construction-selection-sag/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `construction-selection-sag`, and the save made without this mod put into it | `_setup` | `python setup.py --step 1` |
| The save saved again with this mod | `_setup` | `python setup.py --step 2` |
| The install: on stock, or with this mod | `time-warp` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `time-warp` | `python run.py --install stock --log time-warp-stock.log.gz > time-warp-stock.txt` |

With this mod, `setup.py` sets `logLevel = Debug` in its `ConstructionSelectionSag` node, for `KSP.log` to tell each
time it holds the frame or lets it go. `run.py` clicks the short girder with the mouse, as a player does: the camera
aimed at it as its Aim Camera button does, 6 m away, turned to where it shows best, then a click where the game sees
the pointer over it; the pointer then goes aside, off the gizmo. It warps time with `set_warp`, and saves the game
after each gesture as `construction-selection-sag-time-warp-save-again-<gesture>`, in the same game. It prints a raw
log: a section per step, one line per reading of the game. From it and the `KSP.log` of the session, `extract.py`
writes the tables of this page, and `validate.py --install stock` (or `fix`) checks what this page says of them, one
PASS or FAIL per claim: on both, that each click selected the short girder and it stayed selected through the warp,
the game on the tool of the gesture then on Place, time warped each time, every craft at rest at each wait, the frame
raised once loaded and not moved yet once the girder is selected, the short girder's colliders triggers while
selected and solid once released, and the control keeping its slope throughout; on stock, that the frame lies flat
after the warp, released and loaded again, within 2°; with this mod, that it keeps its slope within 1°, and that
`KSP.log` tells once per selection that this mod held the frame and let it go. Each script tells how to run it.

Step 2 of `_setup` makes the save this page loads: it installs this mod, loads the save made without it, waits until
every craft lies still, reads the frame, saves the game and takes out of the save what this mod wrote. It checks what
it made, one PASS or FAIL per claim: this mod running, every craft at rest, the frame raised on its short girder, none
of its colliders a trigger, the save holding the frame and the three kerbals as the save it started from, and nothing
of this mod left in it.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/construction/construction-selection-sag/checking/time-warp/`](../../../../ksp-auto-tests/construction/construction-selection-sag/checking/time-warp/):

- the save made without this mod, the frame of the GIF: [`construction-selection-sag-time-warp.sfs.zip`](../../../../ksp-auto-tests/construction/construction-selection-sag/checking/time-warp/construction-selection-sag-time-warp.sfs.zip);
- the save made again with this mod, which every run loads:
  [`construction-selection-sag-time-warp-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-selection-sag/checking/time-warp/construction-selection-sag-time-warp-save-again.sfs.zip);
- saving it again (step 2 of `_setup`):
  [`save-again.txt`](../../../../ksp-auto-tests/construction/construction-selection-sag/checking/time-warp/save-again.txt),
  [`save-again.log.gz`](../../../../ksp-auto-tests/construction/construction-selection-sag/checking/time-warp/save-again.log.gz);
- on stock: [`time-warp-stock.txt`](../../../../ksp-auto-tests/construction/construction-selection-sag/checking/time-warp/time-warp-stock.txt),
  [`time-warp-stock.log.gz`](../../../../ksp-auto-tests/construction/construction-selection-sag/checking/time-warp/time-warp-stock.log.gz);
- this mod as installed: [`time-warp-fix.txt`](../../../../ksp-auto-tests/construction/construction-selection-sag/checking/time-warp/time-warp-fix.txt),
  [`time-warp-fix.log.gz`](../../../../ksp-auto-tests/construction/construction-selection-sag/checking/time-warp/time-warp-fix.log.gz).

The raw logs of these runs name the gesture with nothing selected `control`, its former name: `extract.py` reads
it as `nothing-selected`.
