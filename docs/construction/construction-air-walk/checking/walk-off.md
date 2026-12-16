# Checking a kerbal walking off a crane after holding a part

Part of [No More Workarounds](../../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Air Walk Fix](../README.md#checked): the crane of the GIF, Harraud standing on a solar panel on top of
it; a part picked in EVA construction mode with the Place tool, the docking port next to him or a solar panel from
his inventory, and dropped on the ground, then Harraud walking off the crane. On stock and with this mod as installed.

<img src="../imgs/air-walk.gif" width="640" alt="On stock: Harraud on top of the crane detaches the docking port next to him and drops it on the ground, then walks off the crane and stays in the air beside it">

*The crane of this page, on stock: Harraud takes the docking port off the crane, drops it, and walks off the crane.*

Three readings, all from the game, by KSP-Util-MCPServer: the count the game keeps of Harraud's contact with the
solar panel he stands on (`Part.currentCollisions` of his part, read by `get_member`), whether he counts as landed
(`vessel.Landed`), and his height above the ground.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with the Breaking Ground expansion,
Harmony, ModuleManager, KSP Community Fixes 1.41.1, and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Two installs: *on
stock*, without this mod; *with this mod*, as installed.

## The protocol

The scene of the GIF, on the Mun: a crane, its FL-T800 tank lying 9 m above the ground, a Chop-O-Tron Jr docking
port on top of it. Harraud Kerman, an engineer, on EVA, stands on an OX-STAT solar panel of the tank, a part without
physics of its own. A second OX-STAT is in his inventory, in place of his parachute. Each gesture is played from
the save loaded again:

- **The port in hand** (`port-held`), as in the GIF. Open the construction panel with the Place tool, click the
  docking port: Harraud detaches it, and it follows the mouse. Click the ground left of the crane: the port is
  dropped there.
- **A part from the inventory** (`inventory-held`). Open the construction panel with the Place tool, click the
  solar panel in Harraud's inventory: it follows the mouse. Click the ground left of the crane: the panel is dropped
  there.
- **Nothing in hand** (`nothing-held`), the control: the construction panel open with the Place tool, nothing
  clicked.

Each time:

1. Load the save, wait until every craft lies still, read Harraud.
2. The gesture: read Harraud with the part in hand, then once it is dropped.
3. Close the construction panel, walk Harraud 4 m north, off the crane, read him.
4. 10 seconds later, read him again.

The save made without this mod,
[`construction-air-walk-walk-off.sfs.zip`](../../../../ksp-auto-tests/construction/construction-air-walk/checking/walk-off/construction-air-walk-walk-off.sfs.zip),
is the starting point: loaded once with this mod, the game saved again once every craft has come to rest, and what
this mod wrote into the save taken out,
[`construction-air-walk-walk-off-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-air-walk/checking/walk-off/construction-air-walk-walk-off-save-again.sfs.zip)
is the save both installs load. Unzip it into the folder of a sandbox game and load it from that game.

## Harraud after each gesture

The count of Harraud's contact with the panel he stands on (0: he no longer touches it), on stock:

| gesture | standing | part in hand | part dropped | walked off | 10 s later |
|---|---|---|---|---|---|
| port-held | 1 | 2 | 3 | 1 | 1 |
| inventory-held | 1 | 2 | 3 | 1 | 1 |
| nothing-held | 1 | 1 | 1 | 0 | 0 |

His height above the ground, on stock:

| gesture | standing | part in hand | part dropped | walked off | 10 s later |
|---|---|---|---|---|---|
| port-held | 8.599 m | 8.600 m | 8.599 m | 8.695 m | 8.368 m |
| inventory-held | 8.600 m | 8.600 m | 8.600 m | 8.755 m | 8.428 m |
| nothing-held | 8.599 m | 8.599 m | 8.599 m | 0.220 m | 0.235 m |

With this mod, the count stays at 1 until Harraud leaves the panel, then reads 0, for every gesture; his height:

| gesture | standing | part in hand | part dropped | walked off | 10 s later |
|---|---|---|---|---|---|
| port-held | 8.662 m | 8.663 m | 8.663 m | 0.187 m | 0.083 m |
| inventory-held | 8.663 m | 8.663 m | 8.663 m | 0.186 m | 0.326 m |
| nothing-held | 8.663 m | 8.663 m | 8.663 m | 0.190 m | 0.113 m |

Harraud counts as landed at every reading, on both installs: on the panel, then in the air on stock, then on the
ground once he has fallen. Fallen, he lies in a heap, rolling for a few seconds: his height above the ground then
varies from one fall to the next (0.08 to 0.33 m 10 s later); this mod does not act while he falls, `KSP.log`
telling no contact counted once then.

## What the measurements say

**On stock, picking a part counts Harraud's contact with the panel a second time, and dropping it a third, whether
the part is detached from the crane or taken from his inventory: once he walks off the crane, one is left, and he
walks on thin air, 8.7 m above the ground, then sinks slowly, 33 cm in 10 seconds. With this mod as installed, the contact stays counted once, and he falls off the crane, as in the
control.** On stock, the game sees Harraud leave the panel and takes two off the count, as it always does for a
kerbal; with three, one is left, and the game never sets him as no longer landed. The control, the same walk with
nothing picked, falls to the ground on stock too: the bug lies in the part held. With this mod, `KSP.log` tells each
contact counted once, at each pick and each drop:

```
[NMW/ConstructionAirWalk] [DEBUG] Harraud Kerman: contact with panel of solarPanels5 (2245439623) counted once, not 2
```

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves, and move the mouse pointer: nobody may use
the mouse meanwhile. In
[`ksp-auto-tests/construction/construction-air-walk/automation/`](../../../../ksp-auto-tests/construction/construction-air-walk/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `construction-air-walk`, and the save made without this mod put into it | `_setup` | `python setup.py --step 1` |
| The save saved again with this mod | `_setup` | `python setup.py --step 2` |
| The install: on stock, or with this mod | `walk-off` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `walk-off` | `python run.py --install stock --log walk-off-stock.log.gz > walk-off-stock.txt` |

With this mod, `setup.py` sets `logLevel = Debug` in its `ConstructionAirWalk` node, for `KSP.log` to tell each
contact it counts once. `run.py` clicks the port with the mouse, as a player does: the camera aimed at it as its Aim
Camera button does, 8 m away, turned to where it shows best, then a click where the game sees the pointer over it; or
it clicks the slot of the solar panel in Harraud's inventory, in the construction panel. It drops the part with a
click on the ground, the camera back on Harraud, 8 m away, turned to a heading of 17° and a
pitch of 30°, and walks him with the `walk` tool. It prints a raw log: a section per step, one line per reading of
the game. From it and the `KSP.log` of the session, `extract.py` writes the tables of this page, and
`validate.py --install stock` (or `fix`) checks what this page says of them, one PASS or FAIL per claim: on both, that
the crane holds its 46 parts once loaded, every craft at rest, Harraud on the panel more than 5 m above the ground with
one contact counted, the click putting the port, or the solar panel out of the inventory, in hand and the click on the
ground dropping it on its own, the panel open on the Place tool, and the control falling to the ground; on stock, that the count goes 1, 2, 3, that one is
left once he has walked off, landed, more than 5 m above the ground, and that 10 seconds later he is still in the
air, lower; with this mod, that the count stays at 1, that he falls to less than 1 m above the ground, and that
`KSP.log` tells four contacts counted once at least. Each script tells how to run it.

Step 2 of `_setup` makes the save this page loads: it installs this mod, loads the save made without it, waits until
every craft lies still, reads the craft and Harraud, saves the game and takes out of the save what this mod wrote. It
checks what it made, one PASS or FAIL per claim: this mod running, every craft at rest, the crane with its 46 parts,
Harraud on the panel in the air with one contact counted, the save holding the crane and Harraud as the save it
started from, and nothing of this mod left in it.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/construction/construction-air-walk/checking/walk-off/`](../../../../ksp-auto-tests/construction/construction-air-walk/checking/walk-off/):

- the save made without this mod, the crane of the GIF: [`construction-air-walk-walk-off.sfs.zip`](../../../../ksp-auto-tests/construction/construction-air-walk/checking/walk-off/construction-air-walk-walk-off.sfs.zip);
- the save made again with this mod, which every run loads:
  [`construction-air-walk-walk-off-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-air-walk/checking/walk-off/construction-air-walk-walk-off-save-again.sfs.zip);
- saving it again (step 2 of `_setup`):
  [`save-again.txt`](../../../../ksp-auto-tests/construction/construction-air-walk/checking/walk-off/save-again.txt),
  [`save-again.log.gz`](../../../../ksp-auto-tests/construction/construction-air-walk/checking/walk-off/save-again.log.gz);
- on stock: [`walk-off-stock.txt`](../../../../ksp-auto-tests/construction/construction-air-walk/checking/walk-off/walk-off-stock.txt),
  [`walk-off-stock.log.gz`](../../../../ksp-auto-tests/construction/construction-air-walk/checking/walk-off/walk-off-stock.log.gz);
- this mod as installed: [`walk-off-fix.txt`](../../../../ksp-auto-tests/construction/construction-air-walk/checking/walk-off/walk-off-fix.txt),
  [`walk-off-fix.log.gz`](../../../../ksp-auto-tests/construction/construction-air-walk/checking/walk-off/walk-off-fix.log.gz).
