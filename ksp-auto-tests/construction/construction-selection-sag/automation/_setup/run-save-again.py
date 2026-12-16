"""Makes the save the page of "Checking Construction Selection Sag" loads, with this mod: the save made on stock, loaded
with this mod, and saved again once every craft has come to rest. Step 2 of setup.py, which runs it.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. setup.py sets the install up (fix: this mod as installed), then runs:

    python run-save-again.py --save construction-selection-sag-time-warp
        --saved construction-selection-sag-time-warp-save-again --log save-again.log.gz > save-again.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It does what a player does: load the save, wait until every craft lies still, then save the game. Before saving, it
reads the XL girder (how far it rises above flat) and the short girder (its colliders). Then it takes out of the save what this mod
wrote into it: without this mod, KSP loads it as it would the save it started from. Last, it reads both saves from the
disk.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading. extract-save-again.py reads
it with the KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import constructionselectionsag  # noqa: E402
from constructionselectionsag import ksptest  # noqa: E402


def main():
    parser = ksptest.arguments(__doc__.splitlines()[0], folder=constructionselectionsag.GAME)
    parser.add_argument("--save", required=True, help="the save it starts from, without .sfs")
    parser.add_argument("--saved", required=True, help="the save it writes, without .sfs")
    options = parser.parse_args()
    terrain = constructionselectionsag.terrain_module()
    ksp = ksptest.begin(options)

    ksptest.section("load")
    ksptest.open_game(options.folder)
    constructionselectionsag.load(options.folder, options.save)
    constructionselectionsag.read_frame()

    ksptest.section("save")
    ksptest.save_game(options.folder, options.saved)
    path = os.path.join(ksp, "saves", options.folder, options.saved + ".sfs")
    start = os.path.join(ksp, "saves", options.folder, options.save + ".sfs")
    removed = terrain.strip_this_mod(path)
    with open(path, encoding="utf-8") as f:
        text = f.read()
    ksptest.entry("strip", {"removed": removed,
                            "left": sum(1 for line in text.splitlines() if line.strip() in terrain.THIS_MOD_NODES),
                            "skipGroundPositioning True": text.count("skipGroundPositioning = True")})
    ksptest.entry("file before", {"path": start, "vessels": ksptest.saved_vessels(start)})

    ksptest.finish(options)


if __name__ == "__main__":
    main()
