"""Plays the protocol of "Checking a selected part through a time warp": the short girder of the frame selected in
EVA construction mode, time warped at 5x while it is selected, the girder released, the game saved and loaded again.
Twice, with the Move tool and with the Rotate tool; and a third time with nothing selected (nothing-selected), the control. The save is
loaded again before each.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log time-warp-stock.log.gz > time-warp-stock.txt

--install names the install KSP runs: stock or fix, both loading construction-selection-sag-time-warp-save-again
from the game construction-selection-sag. It starts KSP from KSPDIR when none answers, and quits it at the end unless
--keep-running is given.

It does what a player does, three times: load the save and wait until every craft lies still; read the frame; open
the construction panel with the gesture's tool; aim the camera at the short girder, as its Aim Camera button does, 6 m
away, turned to where it shows best, and click it where locate_part says the game sees the pointer over it (not for
nothing-selected); move the pointer aside; read the frame; warp time at 5x for 3 s, then back to normal time; wait until
every craft lies still, read the frame; pick the Place tool, which releases the girder; close the panel; wait until
every craft lies still, read the frame; save the game as <save>-<gesture>, load that save, wait until every craft
lies still, read the frame. The mouse pointer moves: nobody may use the mouse meanwhile.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading. extract.py reads it with
the KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionselectionsag  # noqa: E402


def main():
    parser = constructionselectionsag.GROUP.run_arguments(__doc__.splitlines()[0], constructionselectionsag.TIME_WARP)
    options = parser.parse_args()
    constructionselectionsag.play(options, constructionselectionsag.TIME_WARP)


if __name__ == "__main__":
    main()
