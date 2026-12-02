"""Plays "Making the save: saved again with this mod", the second protocol of "Checking parts lying alone: loading
the same save": lone-parts-mun-2, made on stock, loaded with this mod, and saved again as lone-parts-mun-3 once the
parts have come to rest on this mod's ground.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Start KSP with this mod as installed, KSP-Util-MCPServer and KSP Diag -
Landed Vessel, copy lone-parts-mun-2.sfs into a sandbox game, wait for the main menu, then run:

    python run-save-again.py --folder <your sandbox game>

It does what a player does: load the save, wait until every part lies still, then save the game. Before saving, it
records each part lying alone with KSP Diag - Landed Vessel (Highest: how far above where the load put it the part
went; Moved: where it came to rest, from there) and reads whether each wheel touches the ground. The parts move a
little, the ground of this mod coming back at another height than stock's; the wheels are not thrown. Then it
reads the save back from the disk.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading. Keep the KSP.log of the
session next to it: extract-save-again.py reads in it that this mod's fix was installed.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
import loneparts  # noqa: E402


def main():
    parser = ksptest.arguments(__doc__.splitlines()[0])
    parser.add_argument("--save", default="lone-parts-mun-2", help="the save it starts from, without .sfs")
    parser.add_argument("--saved", default="lone-parts-mun-3", help="the save it writes, without .sfs")
    options = parser.parse_args()
    ksptest.connect(options.port)

    ksptest.section("load")
    ksptest.open_game(options.folder)
    ksptest.call("load_save", folder=options.folder, save=options.save)
    ksptest.call("set_target")
    ksptest.call("landedvessel_clear")
    ksptest.call("landedvessel_show_window", visible=False)
    ksptest.read("list_vessels")

    ksptest.section("rest")
    ksptest.wait_for_rest(least=15, most=150)

    ksptest.section("records")
    loneparts.record_parts()

    ksptest.section("save")
    ksptest.save_game(options.folder, options.saved)

    ksptest.finish(options)


if __name__ == "__main__":
    main()
