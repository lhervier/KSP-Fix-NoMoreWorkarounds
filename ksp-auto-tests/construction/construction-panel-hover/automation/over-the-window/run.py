"""Plays the protocol of "Checking a part hidden while it touches another": a jetpack taken from Bill's part action
window in EVA construction mode with the Place tool, pushed against the frame of a rover, the mouse slid onto the
window, then back over bare grass, where it is clicked; and a second time without touching the frame first
(nothing-touched), the control. The save is loaded again before each.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log over-the-window-stock.log.gz > over-the-window-stock.txt

--install names the install KSP runs: stock or fix, both loading construction-panel-hover-over-the-window-save-again
from the game construction-panel-hover. It starts KSP from KSPDIR when none answers, and quits it at the end unless
--keep-running is given.

It does what a player does, twice: load the save and wait until every craft lies still; turn the camera; read the
craft and Bill's state; open the construction panel with the Place tool; open Bill's part action window, drag it
next to the frame of the rover, expand its inventory when it shows collapsed, and click the jetpack there, which puts
it in hand; move the pointer into the frame, right next to the window (on bare grass, for nothing-touched), then over
the window, then back over bare grass, reading at each the part held, whether it shows, whether the game would place
it there, and what it is listed as touching; click there, and read what is held and whether the jetpack lies on the
ground; close the window and the panel. The mouse pointer moves: nobody may use the mouse meanwhile.

Its output is the raw log of ksptest.py: one section per gesture, one JSON entry per reading. extract.py reads it with
the KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionpanelhover  # noqa: E402


def main():
    parser = constructionpanelhover.GROUP.run_arguments(__doc__.splitlines()[0],
                                                        constructionpanelhover.OVER_THE_WINDOW)
    options = parser.parse_args()
    constructionpanelhover.play(options, constructionpanelhover.OVER_THE_WINDOW)


if __name__ == "__main__":
    main()
