# Checking the drift: a part moved at the end of a sagging arm

Part of [No More Workarounds](../../../../README.md#construction-eva-construction-and-the-ground-anchor),
[Construction Drift](../README.md#checked): a TD-12 decoupler at the end of a cantilevered arm edited with the gizmo of
the Move tool without being moved, on stock and with this mod as installed, the game saved and loaded again, twice.

Three readings, all from the game, by `locate_part` of KSP-Util-MCPServer: how the decoupler sits on the tank it hangs
from, the gap between the two nodes that join them and the angle between them, both 0 for a part seated on its node;
and the tilt of the tank, which tells how much the arm sags.

This mod is built on top of [KSP Community Fixes](https://github.com/KSPModdingLibs/KSPCommunityFixes), the base most
players run, so this campaign is run in an install that has it: KSP 1.12.5 with the Breaking Ground expansion,
Harmony, ModuleManager, KSP Community Fixes 1.41.1, and
[KSP-Util-MCPServer](https://github.com/lhervier/KSP-Util-MCPServer), which plays the protocol. Two installs: *on
stock*, without this mod; *with this mod*, as installed. Snapping is off: with it, the gizmo in *Absolute* mode moves
the part at the first click, and the drag back would not bring it where it was.

## The protocol

The arm, on the launch pad of Kerbin, launched from
[`Flex-Arm.craft`](../../../../ksp-auto-tests/construction/construction-drift/checking/translate/Flex-Arm.craft): a full
Kerbodyne S3-3600 standing, the root; a Rockomax HubMax on it; four Modular Girder Segments sticking out of the hub; a
full FL-T400 at their end; a TD-12 decoupler at the end of the tank, 40 kg, light enough for an engineer alone on
Kerbin; the Mk1 pod Bill Kerman came out of. Its end sags by 1.55° under the tank. Bill, an engineer, stands on the pad
under the arm.

1. Load the save, wait until every craft lies still, read the decoupler and the tank.
2. Open the construction panel, Move tool, click the decoupler, drag its gizmo 0.2 m along its axis *y*, then 0.2 m
   back: it ends where it started.
3. Release it with the Place tool, wait until every craft lies still, read it.
4. Save the game, load that save, wait, read it.
5. Steps 2 to 4 once more.

The save made by hand on stock,
[`construction-drift-translate.sfs.zip`](../../../../ksp-auto-tests/construction/construction-drift/checking/translate/construction-drift-translate.sfs.zip),
is the starting point: loaded once with this mod, the game saved again once every craft has come to rest, and what
this mod wrote into the save taken out,
[`construction-drift-translate-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-drift/checking/translate/construction-drift-translate-save-again.sfs.zip)
is the save both installs load. Unzip it into the folder of a sandbox game and load it from that game.

## The decoupler on its tank

On stock:

| | gap between the nodes | angle between the nodes | sag of the tank |
|---|---|---|---|
| at the start | 0.09 mm | 0.00° | 1.55° |
| edit 1, released | 4.10 mm | 0.00° | 1.56° |
| edit 1, loaded again | 149.49 mm | 1.59° | 1.55° |
| edit 2, released | 153.53 mm | 1.59° | 1.55° |
| edit 2, loaded again | 298.76 mm | 3.18° | 1.55° |

With this mod:

| | gap between the nodes | angle between the nodes | sag of the tank |
|---|---|---|---|
| at the start | 0.09 mm | 0.00° | 1.55° |
| edit 1, released | 0.20 mm | 0.00° | 1.55° |
| edit 1, loaded again | 0.18 mm | 0.00° | 1.55° |
| edit 2, released | 0.26 mm | 0.00° | 1.55° |
| edit 2, loaded again | 0.26 mm | 0.00° | 1.55° |

## What the measurements say

**On stock, a move that moves nothing takes the decoupler off its node at the next load, and a second move takes it
twice as far; with this mod as installed, it stays on its node.** On stock, released, the decoupler falls 4 mm before
its joint is made (4.10 mm), and its joint then holds it there. Loaded again, it hangs 149 mm beside its node, tilted
by 1.59°: the sag of the arm, recorded into its saved pose when it was moved. Moved again from there, released, it
falls 4 mm again (153.53 mm against 149.49 mm); loaded again, it is 299 mm off, 3.18°. The fall comes at random: it
needs a physics step in the one frame the part waits for its joint, and a run may have none at a release (0.08 mm at
the first release of an earlier run). With this mod, the decoupler stays within 0.3 mm of its node, at 0.00°, released
and loaded again, move after move, while the arm sags just as much. [The rotation](rotate.md) does the same.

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
| The save of this page saved again with this mod | `_setup` | `python setup.py --step 2` |
| The install: on stock, or with this mod | `translate` | `python setup.py --install stock` (or `fix`) |
| The protocol, on the same install | `translate` | `python run.py --install stock --log translate-stock.log.gz > translate-stock.txt` |

`setup.py` turns snapping off in `settings.cfg`, and with this mod sets `logLevel = Debug` in its `ConstructionDrift`
node, for `KSP.log` to tell each pose it took and each part it held. `run.py` prints a raw log: a section per step, one
line per reading of the game. From it and the `KSP.log` of the session, `extract.py` writes the tables of this page,
and `validate.py --install stock` (or `fix`) checks what this page says of them, one PASS or FAIL per claim: on both,
that every click selected the decoupler, each drag went 0.2 m and back without snapping, the decoupler hung from the
tank node to node at every reading, the arm sagged by more than 1°, every craft came to rest, the edited saves holding
the arm and Bill; on stock, that the decoupler loaded again is more than 100 mm off its node, and 100 mm more after the
second edit; with this mod, that it stays within 1 mm and 0.1° of its node at every reading, `KSP.log` telling a pose
taken at each of the four ends of a drag and a part held at each of the two releases. The fall at release, which comes
at random, is not checked on stock. Each script tells how to run it.

Step 2 of `_setup` makes the save this page loads: it installs this mod, loads the save made by hand, waits until every
craft lies still, reads the decoupler, saves the game and takes out of the save what this mod wrote. It checks what it
made, one PASS or FAIL per claim: this mod running, every craft at rest, the decoupler on its node within 1 mm and
0.1°, the save holding the arm and Bill as the save it started from, and nothing of this mod left in it.

The saves, the raw logs and the `KSP.log` of the runs on this page, in
[`ksp-auto-tests/construction/construction-drift/checking/translate/`](../../../../ksp-auto-tests/construction/construction-drift/checking/translate/):

- the craft of the arm: [`Flex-Arm.craft`](../../../../ksp-auto-tests/construction/construction-drift/checking/translate/Flex-Arm.craft);
- the save made by hand: [`construction-drift-translate.sfs.zip`](../../../../ksp-auto-tests/construction/construction-drift/checking/translate/construction-drift-translate.sfs.zip);
- the save made again with this mod, which every run loads:
  [`construction-drift-translate-save-again.sfs.zip`](../../../../ksp-auto-tests/construction/construction-drift/checking/translate/construction-drift-translate-save-again.sfs.zip);
- saving it again (step 2 of `_setup`):
  [`save-again.txt`](../../../../ksp-auto-tests/construction/construction-drift/checking/translate/save-again.txt),
  [`save-again.log.gz`](../../../../ksp-auto-tests/construction/construction-drift/checking/translate/save-again.log.gz);
- on stock: [`translate-stock.txt`](../../../../ksp-auto-tests/construction/construction-drift/checking/translate/translate-stock.txt),
  [`translate-stock.log.gz`](../../../../ksp-auto-tests/construction/construction-drift/checking/translate/translate-stock.log.gz);
- this mod as installed: [`translate-fix.txt`](../../../../ksp-auto-tests/construction/construction-drift/checking/translate/translate-fix.txt),
  [`translate-fix.log.gz`](../../../../ksp-auto-tests/construction/construction-drift/checking/translate/translate-fix.log.gz).
