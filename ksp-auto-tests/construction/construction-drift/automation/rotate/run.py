"""Plays the protocol of "Checking the drift: a part rotated at the end of a sagging arm": the TD-12 at the end of the
arm dragged with the gizmo of the Rotate tool and back by as much, released, the game saved and loaded again; twice.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log rotate-stock.log.gz > rotate-stock.txt

--install names the install KSP runs: stock or fix, both loading construction-drift-rotate-save-again from the game
construction-drift. It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is
given.

It does what a player does: load the save and wait until every craft lies still; read how the TD-12 sits on its tank;
then, twice: open the construction panel with the Rotate tool, click the TD-12, turn the gizmo 15 deg around its axis x,
across the axis of its node, in the Local mode the tool opens in, and 15 deg back; release it with the Place tool, wait
until every craft lies still, read it; close the panel, save the game (construction-drift-rotate-edited-1, then -2),
load that save, wait, read it. The clicks go where locate_part says the game sees the pointer over the TD-12, the camera
6 m from Bill, heading 200 deg, pitch -5 deg. The mouse pointer moves: nobody may use the mouse meanwhile.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading. extract.py reads it with
the KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructiondrift  # noqa: E402


def main():
    parser = constructiondrift.GROUP.run_arguments(__doc__.splitlines()[0], constructiondrift.ROTATE)
    options = parser.parse_args()
    constructiondrift.play(options, constructiondrift.ROTATE)


if __name__ == "__main__":
    main()
