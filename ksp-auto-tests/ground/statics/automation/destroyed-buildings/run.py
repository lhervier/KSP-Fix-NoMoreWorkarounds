"""Plays the protocol of "Destroyed buildings": the VAB brought down by a heavy craft dropped onto it in flight,
flights around it in ruins, then repaired, in a career game.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install career-stock --log career-stock.log.gz > career-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It opens the
career game statics-career at the space centre, then:

    1. the menu of the VAB read;
    2. the VAB entered, and VAB-Fairing launched onto the launchpad: an empty clamshell fairing of 13 m on its AE-FF2
       base, a probe on top;
    3. VAB-Fairing moved 350 m above the roof of the VAB, as Set Position of Alt+F12 does: it falls onto it, its base
       explodes and its panels are jettisoned onto the roof. Once the VAB collapses, a second later, the VAB read, then
       Revert to Launch while it collapses; a drop that leaves it standing is followed by Revert to Launch and another
       drop, three at most;
    4. the same drop, three at most, until the VAB collapses, and the VAB read once in ruins; then the space centre,
       and the menu of the VAB read;
    5. the VAB being out of use, the SPH entered, and Diag3-Rover launched onto the runway, its brakes put on at
       once; then the game saved and loaded again, as F5 and F9 do; then Recover;
    6. the VAB repaired from its menu, as its Repair button does, and its menu read again;
    7. the VAB entered, and Diag3-Rocket launched onto the launchpad.

At each arrival in flight (2, after the revert, 5 twice, 7), once the craft lies still and the digits of KSP Diag -
Terrain Height have stopped moving, it records the launchpad or the runway under the craft, and reads the VAB, as
list_buildings of KSP-Util-MCPServer gives it: intact, collapsing, destroyed or repairing.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading of the game.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402


def main():
    parser = statics.GROUP.run_arguments(__doc__.splitlines()[0], statics.DESTROYED_BUILDINGS)
    options = parser.parse_args()
    statics.play_destroyed_buildings(options)


if __name__ == "__main__":
    main()
