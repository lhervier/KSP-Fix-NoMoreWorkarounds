"""Plays the protocol of "Scene changes": a craft on the launchpad through every way of leaving the flight and coming
back to it, in a career game, on Kerbin or on Earth.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install career-stock --log career-stock.log.gz > career-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It opens the
career game of the install at the space centre, launches Diag3-Rocket from there onto the launchpad, then, leaving
the flight and coming back to the craft each time:

    1. Revert to Launch, twice;
    2. the game saved, as F5 does, then loaded again, as F9 does, twice;
    3. the space centre: the Astronaut Complex, the Research and Development, Mission Control and the Administration,
       each opened and closed; then the tracking station, and the craft flown from there, as its Fly button does;
    4. the space centre again, the VAB entered, and a launch;
    5. Revert to Vehicle Assembly Building, and a launch;
    6. Recover, the report closed, and a launch from the space centre;
    7. Quit to Main Menu, the game opened again and its persistent save loaded into the flight;
    8. the space centre again, the SPH entered, and Diag3-Rover launched onto the runway, its brakes put on at once;
       the rover then put on a circular orbit 100 km above the Mun (on Earth, the Moon), as Set Orbit of Alt+F12 does,
       and the craft on the launchpad switched to, as Switch To of the map view does.

At each arrival in flight, eleven on the launchpad and one on the runway, once the craft lies still and the digits of
KSP Diag - Terrain Height have stopped moving, it records the launchpad or the runway under the craft.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading of the game.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402


def main():
    parser = statics.GROUP.run_arguments(__doc__.splitlines()[0], statics.SCENE_CHANGES)
    options = parser.parse_args()
    statics.play_scene_changes(options)


if __name__ == "__main__":
    main()
