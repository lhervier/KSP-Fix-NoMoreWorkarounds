"""Plays the protocol of "Checking the ground: in flight": a rocket held on the launchpad, its engine lit, then let go
and left to fly until it falls into the sea, with a Log of KSP Diag - Terrain Quads about once a second.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log flight-kerbin-stock.log.gz > flight-kerbin-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It opens the game
of the install at the space centre (terrain, or terrain-rss under Real Solar System) and launches Quad-Rocket from the
Vehicle Assembly Building onto the launchpad, a kerbal aboard, held by its launch clamp. It turns on Infinite
Propellant and Infinite Electricity, SAS, the throttle to full, activates the first stage (the engine lights, the
clamp still holds), waits a second and takes the first Log; then activates the second stage (the clamp lets go) and takes a Log every --period seconds, on a clock of its own,
touching nothing else, until the craft is no longer flying: destroyed, landed or in the sea. It saves no save of its
own (KSP writes persistent.sfs as the craft is launched).

The quads the Logs write fill some 40 MB: right after the flight, it reads the two files of the Logs (../quads.py) and
writes what it finds to the raw log; with --keep-quads <folder>, it also copies both files there.

Its output is the raw log of ksptest.py: a section "flight", one entry "log" per Log, what it answered with the state
of the craft; a section "files", the rows of the Logs file and the measures of quads.py.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402


def main():
    parser = terrain.GROUP.run_arguments(__doc__.splitlines()[0], "flight")
    parser.add_argument("--period", type=float, default=1.0, help="seconds of real time between two Logs")
    parser.add_argument("--most", type=float, default=300.0, help="seconds of real time the flight may last at most")
    parser.add_argument("--keep-quads", help="a folder to copy the two files of the Logs into")
    options = parser.parse_args()
    terrain.play_flight(options, terrain.CRAFTS["flight"][0])


if __name__ == "__main__":
    main()
