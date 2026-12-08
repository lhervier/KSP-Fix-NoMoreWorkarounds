"""Plays the protocol of "Facility levels": a rocket launched onto the launchpad and a rover onto the runway, four
times each, at each of their three levels, in a career game.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install career-stock --log career-stock.log.gz > career-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It opens the
career game statics-career at the space centre, the launchpad and the runway at their first level, then, at each
level, from the first:

    1. from the second level on, the launchpad and the runway upgraded from their menus, as their Upgrade button does;
       then the menus of both read;
    2. the VAB entered, and Diag3-Rocket launched onto the launchpad; Revert to Launch, twice; the game saved and
       loaded again, as F5 and F9 do; then Recover;
    3. the SPH entered, and Diag3-Rover launched onto the runway, its brakes put on at once, and again after each
       revert; the same reverts, quicksave and quickload; then Recover.

At each arrival in flight, four on each facility at each level, once the craft lies still and the digits of KSP Diag -
Terrain Height have stopped moving, it records the launchpad or the runway under the craft.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading of the game.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402


def main():
    parser = statics.GROUP.run_arguments(__doc__.splitlines()[0], statics.FACILITY_LEVELS)
    options = parser.parse_args()
    statics.play_facility_levels(options)


if __name__ == "__main__":
    main()
