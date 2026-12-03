"""Plays the protocol of "Checking parts lying alone: loading the same save": one save of the parts lying alone, loaded
again and again, each part recorded once they have all come to rest.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log loads-stock.log.gz > loads-stock.txt
    python run.py --install fix --log loads-fix.log.gz > loads-fix.txt

--install names the install KSP runs, and so the save loaded: lone-parts-loading-set-down on stock (the parts set
down there), lone-parts-loading-save-again with this mod (the same, saved again with it). It starts KSP from KSPDIR
when none answers, and quits it at the end unless --keep-running is given.

For each load it does what a player does: load the save, wait until every part alone lies still, then set each part
lying alone as target in turn and record it with KSP Diag - Landed Vessel (Highest: how far above where the load
put it the part went; Moved: where it came to rest, from there), and read whether each wheel touches the ground.
It never saves the game.

Its output is the raw log of ksptest.py: one section per load, one JSON entry per reading. extract.py reads it with
the KSP.log of the session (--log), which tells which of this mod's fixes were installed.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import loneparts  # noqa: E402


def main():
    parser = loneparts.run_arguments(__doc__.splitlines()[0], "loading")
    parser.add_argument("--loads", type=int, default=10, help="how many loads")
    options = parser.parse_args()
    loneparts.play_loads(options, options.save or loneparts.SAVES["loading"][options.install], still=0.005)


if __name__ == "__main__":
    main()
