"""Plays the protocol of "Checking the snapping: two arms sagging each its own way": the TD-12 at the end of each of two
arms, east and west of the hub, a handle of its gizmo clicked twice without any drag, snapping on, in Absolute mode,
with the Move tool; then the save loaded again, one click on each with the Rotate tool.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log two-arms-stock.log.gz > two-arms-stock.txt

--install names the install KSP runs: stock or fix, both loading construction-snap-two-arms-save-again from the game
construction-snap. It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is
given.

It does what a player does: load the save and wait until every craft lies still; read how each TD-12 sits on its
tank; then for the east TD-12, then the west one: turn the camera to it (12 m from Bill, pitch 10 deg, heading 300
deg for the east one, 60 deg for the west one), open the construction panel with the Move tool, click the TD-12,
switch its gizmo to Absolute, click a handle twice without dragging; release it with the Place tool, wait until every
craft lies still, read both; close the panel. Then load the save again, wait, read both, and do the same with the
Rotate tool, one click on each. The clicks go where locate_part says the game sees the pointer over the
TD-12. The mouse pointer moves: nobody may use the mouse meanwhile.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading. extract.py reads it with
the KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionsnap  # noqa: E402


def main():
    parser = constructionsnap.GROUP.run_arguments(__doc__.splitlines()[0], constructionsnap.TWO_ARMS)
    options = parser.parse_args()
    constructionsnap.play(options, constructionsnap.TWO_ARMS)


if __name__ == "__main__":
    main()
