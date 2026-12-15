# Checking the drift: a part attached again at the end of a sagging arm

Part of [No More Workarounds](../../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Drift](../README.md#checked): a TD-12 decoupler at the end of a cantilevered arm detached with the Place
tool and attached again to its node, on stock and with this mod as installed, the game saved and loaded again, twice.

Three readings, all from the game, by `locate_part` of KSP-Util-MCPServer: how the decoupler sits on the tank it hangs
from, the gap between the two nodes that join them and the angle between them, both 0 for a part seated on its node;
and the tilt of the tank, which tells how much the arm sags.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with the Breaking Ground expansion,
Harmony, ModuleManager, KSP Community Fixes 1.41.1, and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Two installs: *on
stock*, without this mod; *with this mod*, as installed. Snapping is off, as on [the page of the move](translate.md).

## The protocol

The arm of [the page of the move](translate.md#the-protocol), on the launch pad of Kerbin, launched from
[`Flex-Arm.craft`](../../../../ksp-auto-tests/construction/construction-drift/checking/attach/Flex-Arm.craft): a full
Kerbodyne S3-3600 standing, the root; a Rockomax HubMax on it; four Modular Girder Segments sticking out of the hub; a
full FL-T400 at their end; a TD-12 decoupler at the end of the tank, 40 kg, light enough for an engineer alone on
Kerbin; the Mk1 pod Bill Kerman came out of. Its end sags by 1.55° under the tank. Bill, an engineer, stands on the pad
under the arm.

1. Load the save, wait until every craft lies still, read the decoupler and the tank.
2. Open the construction panel, Place tool, click the decoupler: Bill holds it, where it was.
3. Move the pointer a little aside and back: the decoupler snaps on the node of the tank. Click there: it is attached
   again. Wait until every craft lies still, read it.
4. Save the game, load that save, wait, read it.
5. Steps 2 to 4 once more.

Whether the part comes from the inventory, from the ground or, as here, from a detachment, the game attaches it the
same way: the part held is destroyed, and a new one made in its place, joined to its parent.

The save made by hand on stock, the one of the page of the move under another name,
[`construction-drift-attach.sfs.zip`](../../../../ksp-auto-tests/construction/construction-drift/checking/attach/construction-drift-attach.sfs.zip),
is the starting point: loaded once with this mod, the game saved again once every craft has come to rest, and what
this mod wrote into the save taken out,
[`construction-drift-attach-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-drift/checking/attach/construction-drift-attach-save-again.sfs.zip)
is the save both installs load. Unzip it into the folder of a sandbox game and load it from that game.

## The decoupler on its tank

On stock:

| | gap between the nodes | angle between the nodes | sag of the tank |
|---|---|---|---|
| at the start | 0.09 mm | 0.00° | 1.55° |
| attach 1, attached | 0.36 mm | 0.04° | 1.55° |
| attach 1, loaded again | 145.55 mm | 1.60° | 1.55° |
| attach 2, attached | 0.35 mm | 0.00° | 1.55° |
| attach 2, loaded again | 145.39 mm | 1.55° | 1.55° |

With this mod:

| | gap between the nodes | angle between the nodes | sag of the tank |
|---|---|---|---|
| at the start | 0.09 mm | 0.00° | 1.55° |
| attach 1, attached | 0.35 mm | 0.05° | 1.55° |
| attach 1, loaded again | 0.09 mm | 0.04° | 1.55° |
| attach 2, attached | 0.29 mm | 0.00° | 1.55° |
| attach 2, loaded again | 0.09 mm | 0.00° | 1.55° |

## What the measurements say

**On stock, a part attached at the end of a sagging arm comes back off its node at the next load; with this mod as
installed, it stays on its node.** On stock, the decoupler is attached on its node: the game puts it on the node of
the tank as the tank is on screen, sagging. Loaded again, it hangs 146 mm beside its node, tilted by 1.60°: the sag of
the arm, recorded into its saved pose when it was attached. Attached again from there, it is put back on the node
first: the second attach records the sag once more, not on top of the first (145 mm both times), where a second move
doubles it. With this mod, the decoupler stays within 0.4 mm of its node, at 0.05° at most, attached and loaded again,
attach after attach.

An attached part does not fall before its joint, on stock as with this mod (0.36 mm, 0.35 mm): the game makes its body
a frame before its joint, as for a released part, but still, the new part being made physical only once joined.

## Played by a script

The protocol is played by scripts, through KSP-Util-MCPServer: no AI, nothing but Python 3 and the command line of
[CKAN](https://github.com/KSP-CKAN/CKAN), which installs the mods. They change the KSP install the environment
variable `KSPDIR` points at (its mods, its `settings.cfg`, a game under `saves/`), and ask first: a clean stock
install, kept for the tests, is best. They start KSP and quit it themselves, and move the mouse pointer: nobody may use
the mouse meanwhile. In
[`ksp-auto-tests/construction/construction-drift/automation/`](../../../../ksp-auto-tests/construction/construction-drift/automation/):

| Step | Folder | Script |
|---|---|---|
| The sandbox game `construction-drift`, and the saves made by hand put into it | `_setup` | `python setup.py --step 1` |
| The save of this page saved again with this mod | `_setup` | `python setup.py --step 3` |
| The install: on stock, or with this mod | `attach` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `attach` | `python run.py --install stock --log attach-stock.log.gz > attach-stock.txt` |

`setup.py` turns snapping off in `settings.cfg`, and with this mod sets `logLevel = Debug` in its `ConstructionDrift`
node, for `KSP.log` to tell each pose it took. `run.py` prints a raw log: a section per step, one line per reading of
the game; it finds the decoupler by its name, a new part at each attach. From the raw log and the `KSP.log` of the
session, `extract.py` writes the tables of this page, and `validate.py --install stock` (or `fix`) checks what this
page says of them, one PASS or FAIL per claim: on both, that each click on the decoupler detached it into Bill's
hands and the next attached a new one, the decoupler hung from the tank node to node at every reading, it sat on its
node within 1 mm once attached, the arm sagged by more than 1°, every craft came to rest, the saves holding the arm
and Bill; on stock, that the decoupler loaded again is more than 100 mm off its node, and after the second attach
again, within 30 mm of the first; with this mod, that it stays within 1 mm and 0.1° of its node at every reading,
`KSP.log` telling a pose taken at each of the two attaches. Each script tells how to run it.

Step 3 of `_setup` makes the save this page loads, as step 2 does for the page of the move: it installs this mod,
loads the save made by hand, waits until every craft lies still, reads the decoupler, saves the game and takes out of
the save what this mod wrote, then checks what it made.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/construction/construction-drift/checking/attach/`](../../../../ksp-auto-tests/construction/construction-drift/checking/attach/):

- the craft of the arm: [`Flex-Arm.craft`](../../../../ksp-auto-tests/construction/construction-drift/checking/attach/Flex-Arm.craft);
- the save made by hand: [`construction-drift-attach.sfs.zip`](../../../../ksp-auto-tests/construction/construction-drift/checking/attach/construction-drift-attach.sfs.zip);
- the save made again with this mod, which every run loads:
  [`construction-drift-attach-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-drift/checking/attach/construction-drift-attach-save-again.sfs.zip);
- saving it again (step 3 of `_setup`):
  [`save-again.txt`](../../../../ksp-auto-tests/construction/construction-drift/checking/attach/save-again.txt),
  [`save-again.log.gz`](../../../../ksp-auto-tests/construction/construction-drift/checking/attach/save-again.log.gz);
- on stock: [`attach-stock.txt`](../../../../ksp-auto-tests/construction/construction-drift/checking/attach/attach-stock.txt),
  [`attach-stock.log.gz`](../../../../ksp-auto-tests/construction/construction-drift/checking/attach/attach-stock.log.gz);
- this mod as installed: [`attach-fix.txt`](../../../../ksp-auto-tests/construction/construction-drift/checking/attach/attach-fix.txt),
  [`attach-fix.log.gz`](../../../../ksp-auto-tests/construction/construction-drift/checking/attach/attach-fix.log.gz).
