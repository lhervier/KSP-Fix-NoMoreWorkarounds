# Checking a foot switched between tools

Part of [No More Workarounds](../../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Collider Fix](../README.md#checked): the stand of girders of the GIF, one of its feet selected in EVA
construction mode, switched between the Move and Rotate tools while selected, released; then the engineer steps into
the stand from its side. On stock and with this mod as installed.

<img src="../imgs/the-stand.jpg" width="640" alt="The stand, a Mk1 pod on a frame of girders resting on three girder feet, on Minmus, Bill next to it">

Two readings, both from the game, by KSP-Util-MCPServer (`locate_part`): how many of the foot's colliders are
triggers (a trigger collides with nothing), and how far the pod leans from the vertical.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with the Breaking Ground expansion,
Harmony, ModuleManager, KSP Community Fixes 1.41.1, and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Two installs: *on
stock*, without this mod; *with this mod*, as installed.

## The protocol

The stand of the GIF, on Minmus: a Mk1 command pod on two Modular Girder Segment XL, resting on three Modular Girder
Segments, its feet, one alone across the pod from the other two. Its engineer, Bill, is out on EVA at the side of the
stand, facing it, about a metre from it. Every gesture edits the foot alone, the save loaded again before each:

- **Move, then Rotate**, as in the GIF. Open the construction panel with the Move tool, click the foot: it is
  selected. Pick the Rotate tool, the foot still selected. Pick the Place tool: the foot is released.
- **Rotate, then Move.** The same, the Rotate tool first, then the Move tool.
- **Rotate alone**, the control: the Rotate tool, a click on the foot, the Place tool. The foot is never switched
  between tools while selected.

Each time:

1. Load the save, wait until every craft lies still, read the stand.
2. The gesture; close the construction panel; read the foot.
3. Bill steps at the stand: he walks straight at it, and is let go of after 1.2 m. Wait until every craft lies still,
   read the stand again.

Right after the foot is released, nothing moves: the stand does not move until something unsettles it. Bill's step
is that nudge. On Minmus, a step is a long hop: let go of after 1.2 m, Bill goes on a little, against the frame, and
gives the stand a knock that moves it back a few centimetres. Walk him further and he would go under the frame and
lift the stand on his helmet. Wait until the stand lies still after loading the save, too: on stock, it sometimes
comes to rest a little in the ground first.

The save made on stock, the stand of the GIF with Bill at its side,
[`construction-collider-tool-switch.sfs.zip`](../../../../ksp-auto-tests/construction/construction-collider/checking/tool-switch/construction-collider-tool-switch.sfs.zip),
is the starting point: loaded once with this mod, the game saved again once every craft has come to rest, and what
this mod wrote into the save taken out,
[`construction-collider-tool-switch-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-collider/checking/tool-switch/construction-collider-tool-switch-save-again.sfs.zip)
is the save both installs load. Unzip it into the folder of a sandbox game and load it from that game.

## The stand after each gesture

On stock:

| gesture | the pod leaning, before | triggers, released | triggers, after Bill's step | the pod leaning, after Bill's step |
|---|---|---|---|---|
| move-rotate | 0.0° | 1 of 1 | 1 of 1 | 9.2° |
| rotate-move | 0.0° | 1 of 1 | 1 of 1 | 9.2° |
| rotate | 0.0° | 0 of 1 | 0 of 1 | 0.0° |

With this mod:

| gesture | the pod leaning, before | triggers, released | triggers, after Bill's step | the pod leaning, after Bill's step |
|---|---|---|---|---|
| move-rotate | 0.0° | 0 of 1 | 0 of 1 | 0.0° |
| rotate-move | 0.0° | 0 of 1 | 0 of 1 | 0.0° |
| rotate | 0.0° | 0 of 1 | 0 of 1 | 0.0° |

## What the measurements say

**On stock, a foot switched between the Move and Rotate tools while selected is released with its collider a trigger,
and the stand leans over it at the first knock; with this mod as installed, the foot holds.** On stock, the foot
switched either way keeps its only collider a trigger once released, and still after Bill's step: it collides with
nothing, and when Bill knocks the stand, it leans over that foot, its pod at 9.2° from the vertical both times. The
foot selected with the Rotate tool alone, the control, holds on stock too: the knock only moves the stand back a
little, and its pod comes back to 0.0°. The bug lies in the switch between tools. With this mod, no collider of the
foot is a trigger once released, the stand stands after each knock, and `KSP.log` tells twice that this mod put the
foot's colliders back, once per switch, and not for the control:

```
[NMW/ConstructionCollider] [DEBUG] 1 collider(s) of Segment de poutrelles modulaires put back before the construction mode records them again
```

*Segment de poutrelles modulaires* is the Modular Girder Segment, in French: the install the runs were played in is
in French.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves, and move the mouse pointer: nobody may use
the mouse meanwhile. In
[`ksp-auto-tests/construction/construction-collider/automation/`](../../../../ksp-auto-tests/construction/construction-collider/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `construction-collider`, and the save made on stock put into it | `_setup` | `python setup.py --step 1` |
| The save saved again with this mod | `_setup` | `python setup.py --step 2` |
| The install: on stock, or with this mod | `tool-switch` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `tool-switch` | `python run.py --install stock --log tool-switch-stock.log.gz > tool-switch-stock.txt` |

With this mod, `setup.py` sets `logLevel = Debug` in its `ConstructionCollider` node, for `KSP.log` to tell each time
it put a foot's colliders back. `run.py` steps Bill with `walk`, and clicks the foot with the mouse, as a player
does: the camera aimed at the foot as its Aim Camera button does, 6 m away, turned to where the foot shows best, then
a click where the game sees the pointer over it; the pointer then goes aside, off the gizmo, which would keep the game
from switching tools. It prints a raw log: a section per step, one line per reading of the game. From it and the
`KSP.log` of the session, `extract.py` writes the tables of this page, and `validate.py --install stock` (or `fix`)
checks what this page says of them, one PASS or FAIL per claim: on both, that each click selected the foot, the game
on the tools of the gesture then on Place, Bill's step of 1.2 m after each gesture, every craft at rest at
each wait, the stand standing before each gesture, and the control foot holding when Bill steps into the stand; on
stock, that the foot switched between tools is still a trigger once released and after Bill's step, and the stand
leans over it, more than 5°; with this mod, that no collider of the foot is a trigger, the stand standing within 2°
of the vertical after Bill's step, `KSP.log` telling twice that this mod put the foot's colliders back, once per
switch. Each script tells how to run it.

Step 2 of `_setup` makes the save this page loads: it installs this mod, loads the save made on stock, waits until
every craft lies still, reads the stand, saves the game and takes out of the save what this mod wrote. It checks what
it made, one PASS or FAIL per claim: this mod running, every craft at rest, the stand on its three feet, none of their
colliders a trigger, the save holding the stand, Bill and a pod left on the Mun as the save it started from, and
nothing of this mod left in it.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/construction/construction-collider/checking/tool-switch/`](../../../../ksp-auto-tests/construction/construction-collider/checking/tool-switch/):

- the save made on stock, the stand of the GIF with Bill at its side: [`construction-collider-tool-switch.sfs.zip`](../../../../ksp-auto-tests/construction/construction-collider/checking/tool-switch/construction-collider-tool-switch.sfs.zip);
- the save made again with this mod, which every run loads:
  [`construction-collider-tool-switch-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-collider/checking/tool-switch/construction-collider-tool-switch-save-again.sfs.zip);
- saving it again (step 2 of `_setup`):
  [`save-again.txt`](../../../../ksp-auto-tests/construction/construction-collider/checking/tool-switch/save-again.txt),
  [`save-again.log.gz`](../../../../ksp-auto-tests/construction/construction-collider/checking/tool-switch/save-again.log.gz);
- on stock: [`tool-switch-stock.txt`](../../../../ksp-auto-tests/construction/construction-collider/checking/tool-switch/tool-switch-stock.txt),
  [`tool-switch-stock.log.gz`](../../../../ksp-auto-tests/construction/construction-collider/checking/tool-switch/tool-switch-stock.log.gz);
- this mod as installed: [`tool-switch-fix.txt`](../../../../ksp-auto-tests/construction/construction-collider/checking/tool-switch/tool-switch-fix.txt),
  [`tool-switch-fix.log.gz`](../../../../ksp-auto-tests/construction/construction-collider/checking/tool-switch/tool-switch-fix.log.gz).
