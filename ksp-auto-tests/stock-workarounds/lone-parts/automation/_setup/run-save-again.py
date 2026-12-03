"""Makes lone-parts-loading-save-again, with this mod: lone-parts-loading-set-down, made on stock, loaded with this mod,
and saved again once the parts have come to rest on this mod's ground. Step 3 of setup.py, which runs it.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. setup.py sets the install up (this mod as installed), then runs:

    python run-save-again.py --log save-again.log.gz > save-again.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It does what a player does: load the save, wait until every part lies still, then save the game. Before saving, it
records each part lying alone with KSP Diag - Landed Vessel (Highest: how far above where the load put it the part
went; Moved: where it came to rest, from there) and reads whether each wheel touches the ground. The parts move a
little, the ground of this mod coming back at another height than stock's; the wheels are not thrown. Then it
reads the save back from the disk.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading. extract-save-again.py
reads it with the KSP.log of the session (--log), which tells that this mod's fix was installed.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from loneparts import ksptest  # noqa: E402
import loneparts  # noqa: E402


def main():
    parser = ksptest.arguments(__doc__.splitlines()[0], folder=loneparts.FOLDER)
    parser.add_argument("--save", default="lone-parts-loading-set-down", help="the save it starts from, without .sfs")
    parser.add_argument("--saved", default="lone-parts-loading-save-again", help="the save it writes, without .sfs")
    options = parser.parse_args()
    ksptest.begin(options)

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
