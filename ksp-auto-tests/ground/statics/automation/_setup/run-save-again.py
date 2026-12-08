"""Makes a save of "Checking the statics: loading the same save" again, with this mod: the save made by hand, its two
craft lying inside this mod's ground, loaded with this mod, and saved again once both have come to rest on it. Steps 2
and 3 of setup.py, which runs it.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. setup.py sets the install up (fix, or kk-fix on the Mun), then runs:

    python run-save-again.py --save statics-loading-kerbin --saved statics-loading-save-again-kerbin
                             --log kerbin-save-again.log.gz > kerbin-save-again.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It does what a player does: load the save, wait until both craft lie still, then save the game. Before saving, it
waits until the live line of KSP Diag - Landed Vessel stops moving and records it on the craft the save opens on
(Moved: where it came to rest, from where the save put it; Highest: how far above that it went), and KSP Diag - Terrain
Height. Then it takes out of the save what this mod wrote into it, each craft's skipGroundPositioning set back to its
value in the save it started from: without this mod, KSP loads the save as it would that one. It reads the save back
from the disk.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading. extract-save-again.py reads
it with the KSP.log of the session (--log), which tells that this mod's fix was installed.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import statics  # noqa: E402
from statics import ksptest  # noqa: E402


def main():
    parser = ksptest.arguments(__doc__.splitlines()[0], folder=statics.GAME)
    parser.add_argument("--save", required=True, help="the save it starts from, without .sfs")
    parser.add_argument("--saved", required=True, help="the save it writes, without .sfs")
    options = parser.parse_args()
    ksp = ksptest.begin(options)

    ksptest.section("load")
    ksptest.open_game(options.folder)
    ksptest.read("load_save", folder=options.folder, save=options.save)
    for instrument in statics.INSTRUMENTS:
        ksptest.call(instrument + "_clear")
    ksptest.hide_diag_windows()

    ksptest.section("rest")
    ksptest.wait_for_rest(speed=0.005, least=15, most=120)

    ksptest.section("records")
    ksptest.entry("digits", {i: statics.wait_for_digits(i) for i in statics.INSTRUMENTS})
    for instrument in statics.INSTRUMENTS:
        ksptest.read(instrument + "_record")

    ksptest.section("save")
    ksptest.save_game(options.folder, options.saved)
    path = os.path.join(ksp, "saves", options.folder, options.saved + ".sfs")
    start = os.path.join(ksp, "saves", options.folder, options.save + ".sfs")
    removed = statics.strip_this_mod(path, start)
    ksptest.entry("strip", {"removed": removed, "left": statics.this_mod_left(path),
                            "skipGroundPositioning": statics.skip_flags(open(path, encoding="utf-8").read()),
                            "skipGroundPositioning before": statics.skip_flags(ksptest.read_save(start).decode("utf-8"))})
    ksptest.entry("file", {"path": path, "vessels": ksptest.saved_vessels(path)})
    ksptest.entry("file before", {"path": start, "vessels": ksptest.saved_vessels(start)})

    ksptest.finish(options)


if __name__ == "__main__":
    main()
