# Checking an engineer attaching a part, in French

Part of [No More Workarounds](../../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Laser Fix](../README.md#checked): in a French game, Bill, an engineer on EVA, picks a small nose cone
from the stand in EVA construction mode with the Place tool, and attaches it to the side of the stand's Mk1 pod. On
stock and with this mod as installed.

<img src="../imgs/laser.gif" width="100%" alt="Side by side, on stock: in a French game, Bill attaches a nose cone to the side of a Mk1 pod and stands still; in an English game, the same gesture, and Bill turns to the cone and welds it with his laser">

*The stand of this page, on stock: left in French, Bill stands still; right in English, he welds the cone.
This page plays the French game, on stock and with this mod.*

Two readings, both from the game, by KSP-Util-MCPServer: Bill's state, the state of his `KerbalEVA` (read by
`sample_members` at every sixth frame for 6 seconds from the click that attaches the cone), and the lines of
`KSP.log`.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 in French with the Breaking Ground
expansion, Harmony, ModuleManager, KSP Community Fixes 1.41.1, and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Two installs: *on
stock*, without this mod; *with this mod*, as installed. The game must be in French: the defect
only shows in a translated game.

## The protocol

The scene of the page of the fix, on Kerbin, west of the space centre: a Mk1 pod standing on three small nose cones,
the stand; Bill Kerman, an engineer, on EVA five metres from it.

1. Load the save, wait until every craft lies still, read the craft and Bill.
2. Open the construction panel with the Place tool, click one of the nose cones under the pod: it leaves the pod and
   follows the mouse.
3. Click the left side of the pod: the cone is attached there. Read Bill's state for 6 seconds.
4. Read the craft: the cone attached, and the part it hangs from.

The save made without this mod,
[`construction-laser-weld.sfs.zip`](../../../../ksp-auto-tests/construction/construction-laser/checking/weld/construction-laser-weld.sfs.zip),
is the starting point: loaded once with this mod, the game saved again once every craft has come to rest, and what
this mod wrote into the save taken out,
[`construction-laser-weld-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-laser/checking/weld/construction-laser-weld-save-again.sfs.zip)
is the save both installs load. Unzip it into the folder of a sandbox game and load it from that game.

## Bill after the click

Bill's states, in seconds from the click that attaches the cone, on stock:

| state | from | to |
|---|---|---|
| Idle (Grounded) | 0.00 s | 6.00 s |

With this mod:

| state | from | to |
|---|---|---|
| Weld Turn to face Part | 0.00 s | 0.29 s |
| Welding part | 0.40 s | 2.80 s |
| Idle (Grounded) | 2.90 s | 6.00 s |

On both installs, the cone is attached to the side of the pod. `KSP.log` reads `Kerbal is not an engineer!` once on
stock, never with this mod.

## What the measurements say

**On stock, in a French game, the cone is attached, but Bill never welds it: he stays idle, and `KSP.log` reads
`Kerbal is not an engineer!`. With this mod as installed, Bill turns to the cone, welds it for 2.4 seconds, and
stands idle again; no error.** On stock, the game compares the translated title of Bill's trait with its English name, and
finds no engineer. With this mod, `KSP.log` tells the four stock methods it patched, at
startup:

```
[NMW/ConstructionLaser] enabled True, log level Debug
[NMW/ConstructionLaser] [DEBUG] VesselUtilities.VesselCrewWithTraitCount: 1 comparison(s) by internal name
[NMW/ConstructionLaser] [DEBUG] VesselUtilities.VesselCrewWithTrait: 1 comparison(s) by internal name
[NMW/ConstructionLaser] [DEBUG] VesselUtilities.CrewTraitMissionAvailability: 2 comparison(s) by internal name
[NMW/ConstructionLaser] [DEBUG] KerbalRoster.SetExperienceTrait: 1 comparison(s) by internal name
[NMW/ConstructionLaser] Traits compared by name fix installed in 4 stock method(s)
```

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install in French, kept for the tests, is best. They start KSP and quit it themselves, and move the mouse pointer:
nobody may use the mouse meanwhile. In
[`ksp-auto-tests/construction/construction-laser/automation/`](../../../../ksp-auto-tests/construction/construction-laser/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `construction-laser`, and the save made without this mod put into it | `_setup` | `python setup.py --step 1` |
| The save saved again with this mod | `_setup` | `python setup.py --step 2` |
| The install: on stock, or with this mod | `weld` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `weld` | `python run.py --install stock --log weld-stock.log.gz > weld-stock.txt` |

With this mod, `setup.py` sets `logLevel = Debug` in its `ConstructionLaser` node, for `KSP.log` to tell each stock
method it patched. `run.py` clicks the cone with the mouse, as a player does: the camera aimed at it as its Aim Camera
button does, 6 m away, turned to where it shows best, then a click where the game sees the pointer over it. It attaches
the cone with a click on the left side of the pod, the camera aimed at the pod, 6 m away, turned to a heading of 107°
and a pitch of 20°. It finds the cone attached as the cone of the stand that was not there once loaded: attached, a
part gets a new id. It prints a raw log: a section per step, one line per reading of the game. From it and the
`KSP.log` of the session, `extract.py` writes the tables of this page, and `validate.py --install stock` (or `fix`)
checks what this page says of them, one PASS or FAIL per claim: on both, that the game is in French (the cones read
*Petite coiffe*), that the stand holds its 4 parts once loaded and once the cone is attached, every craft at rest, the
click putting the cone in hand, the click on the pod attaching it there, the Place tool on, nothing left in hand, and
Bill read for 6 seconds; on stock, that Bill stays idle and that `KSP.log` reads `Kerbal is not an engineer!` once;
with this mod, that Bill turns to the cone, welds it for 1 second at least and stands idle again, that `KSP.log` never
reads the error, and that it tells the four stock methods patched. Each script tells how to run it.

Step 2 of `_setup` makes the save this page loads: it installs this mod, loads the save made without it, waits until
every craft lies still, reads the craft and Bill, saves the game and takes out of the save what this mod wrote. It
checks what it made, one PASS or FAIL per claim: this mod running, every craft at rest, the stand with its 4 parts,
Bill standing idle with nothing in hand, the save holding the stand and Bill as the save it started from, and nothing
of this mod left in it.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/construction/construction-laser/checking/weld/`](../../../../ksp-auto-tests/construction/construction-laser/checking/weld/):

- the save made without this mod, the stand of the page of the fix: [`construction-laser-weld.sfs.zip`](../../../../ksp-auto-tests/construction/construction-laser/checking/weld/construction-laser-weld.sfs.zip);
- the save made again with this mod, which every run loads:
  [`construction-laser-weld-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-laser/checking/weld/construction-laser-weld-save-again.sfs.zip);
- saving it again (step 2 of `_setup`):
  [`save-again.txt`](../../../../ksp-auto-tests/construction/construction-laser/checking/weld/save-again.txt),
  [`save-again.log.gz`](../../../../ksp-auto-tests/construction/construction-laser/checking/weld/save-again.log.gz);
- on stock: [`weld-stock.txt`](../../../../ksp-auto-tests/construction/construction-laser/checking/weld/weld-stock.txt),
  [`weld-stock.log.gz`](../../../../ksp-auto-tests/construction/construction-laser/checking/weld/weld-stock.log.gz);
- this mod as installed: [`weld-fix.txt`](../../../../ksp-auto-tests/construction/construction-laser/checking/weld/weld-fix.txt),
  [`weld-fix.log.gz`](../../../../ksp-auto-tests/construction/construction-laser/checking/weld/weld-fix.log.gz).
