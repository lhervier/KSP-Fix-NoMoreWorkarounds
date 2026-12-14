"""Plays the protocol of "Checking the ground: turning a part into it": the third truss segment of the base driven 0.35 m down with the gizmo of the Move tool, then turned 45 degrees with the gizmo of the Rotate tool, a corner into the ground, released, the game saved and loaded
again.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log rotate-stock.log.gz > rotate-stock.txt

--install names the install KSP runs: stock or fix, both loading construction-ground-rotate-save-again from the game
construction-ground. It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is
given.

It does what a player does: load the save and wait until every craft lies still; record the anchor with KSP Diag -
Landed Vessel; read the tilt of every part of the base; open the construction panel, click the third segment, drag
the gizmo, the segment released between two tools and clicked again; read the base, the segment still selected;
release it with the Place tool, wait until every craft lies still, read the base; close the panel, save the game as
construction-ground-rotate-edited, load that save, wait, record the anchor and read the base. The clicks go where
locate_part says the game sees the pointer over the segment, the camera 8 m from Bill, heading 16 deg, pitch 25 deg.
The mouse pointer moves: nobody may use the mouse meanwhile.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading. extract.py reads it with
the KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionground  # noqa: E402


def main():
    parser = constructionground.GROUP.run_arguments(__doc__.splitlines()[0], constructionground.ROTATE)
    options = parser.parse_args()
    constructionground.play(options, constructionground.ROTATE)


if __name__ == "__main__":
    main()
