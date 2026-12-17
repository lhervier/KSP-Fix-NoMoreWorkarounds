"""Plays the protocol of "Checking an engineer attaching a part, in French": a nose cone of the tripod picked in
EVA construction mode with the Place tool, then attached to the side of the tripod's pod; Bill, an engineer, read
meanwhile.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log weld-stock.log.gz > weld-stock.txt

--install names the install KSP runs: stock or fix, both loading construction-laser-weld-save-again from the
game construction-laser. It starts KSP from KSPDIR when none answers, and quits it at the end unless
--keep-running is given.

It does what a player does: load the save and wait until every craft lies still; read the craft and Bill's state;
open the construction panel with the Place tool; aim the camera at a nose cone, as its Aim Camera button does, 6 m
away, turned to where it shows best, and click it where locate_part says the game sees the pointer over it, which
puts it in Bill's hands; aim the camera at the pod, turn it, and click the left side of the pod, which attaches the
cone there; read Bill's state at every sixth frame for 6 s; read the craft, and the part the new cone hangs from;
close the panel. The mouse pointer moves: nobody may use the mouse meanwhile.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading. extract.py reads it with
the KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionlaser  # noqa: E402


def main():
    parser = constructionlaser.GROUP.run_arguments(__doc__.splitlines()[0], constructionlaser.WELD)
    options = parser.parse_args()
    constructionlaser.play(options, constructionlaser.WELD)


if __name__ == "__main__":
    main()
