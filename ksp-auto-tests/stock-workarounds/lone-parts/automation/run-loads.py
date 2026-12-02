"""Plays "The protocol: loading the same save" of "Checking parts lying alone: loading the same save": one save of
the parts lying alone, loaded again and again, each part recorded once they have all come to rest. It also plays the
protocol of "Checking parts lying alone: on the runway", on lone-parts-runway.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Start KSP with KSP-Util-MCPServer and KSP Diag - Landed Vessel installed
(and this mod, or not, as the install of the run asks), copy the save into a sandbox game, wait for the main menu,
then run, for instance:

    python run-loads.py --folder <your sandbox game> --save lone-parts-mun-3 --loads 10

For each load it does what a player does: load the save, wait until every part alone lies still, then set each part
lying alone as target in turn and record it with KSP Diag - Landed Vessel (Highest: how far above where the load
put it the part went; Moved: where it came to rest, from there), and read whether each wheel touches the ground.
It never saves the game.

Its output is the raw log of ksptest.py: one section per load, one JSON entry per reading. Keep the KSP.log of the
session next to it: extract-loads.py reads in it which of this mod's fixes were installed.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
import loneparts  # noqa: E402


def main():
    parser = ksptest.arguments(__doc__.splitlines()[0])
    parser.add_argument("--save", required=True, help="the save loaded, without .sfs")
    parser.add_argument("--loads", type=int, default=10, help="how many loads")
    parser.add_argument("--still", type=float, default=0.005,
                        help="the speed under which a part lies still, m/s (0.02 on the runway, where stock's wheels "
                             "keep creeping on their tyre at a few mm/s)")
    options = parser.parse_args()
    ksptest.connect(options.port)

    ksptest.open_game(options.folder)
    for load in range(1, options.loads + 1):
        ksptest.section("load %d" % load)
        ksptest.call("load_save", folder=options.folder, save=options.save)
        ksptest.call("set_target")
        ksptest.call("landedvessel_clear")
        ksptest.call("landedvessel_show_window", visible=False)
        # The parts alone, not the crane or the rover: on stock the crane keeps swaying at a few mm/s long after they
        # lie still.
        ksptest.wait_for_rest(speed=options.still, least=15, most=150, ids=loneparts.lone_parts())
        loneparts.record_parts()

    ksptest.finish(options)


if __name__ == "__main__":
    main()
