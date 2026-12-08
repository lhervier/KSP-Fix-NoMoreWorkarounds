"""Plays the protocol of "Real Solar System: the runway fix": a rover launched onto the runway at Cape Canaveral, read
on the deck before and past the edge between two of its pieces at each load of a save, then along the runway across
the moves of the world.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install rss-stock --log runway-rss-stock.log.gz > runway-rss-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It launches
Diag2-Rover onto the runway from the space centre of the game statics-rss, turns on Infinite Electricity, brakes it,
drives it to 8 m before the edge between End09, the end of the runway, and Section4, its fourth section, and saves the
game there. Then:

    --loads times   it loads that save, waits until the rover lies still, watches the digits of KSP Diag - Terrain
                    Height until they stop moving and records the deck under the rover, reads the list of KSP Diag -
                    Colliders (the colliders of the runway, and whether each is on), drives 18 m east across the edge
                    and records again;
    --shifts times  from the last load, east along the deck until the rover is --before metres from the origin of
                    the world, record (line 1); on until the origin moves, back onto the spot (within --tolerance
                    metres), record (line 2). With Real Solar System's runway fix running, the origin does not move
                    while the rover is on the runway: line 2 is recorded all the same, and the next line 1 lies 500 m
                    further from the origin.

Its output is the raw log of ksptest.py: one section per line ("load <n> before", "load <n> past", "shift <n> line
<k>"), one JSON entry per reading, the position of the rover included.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402


def main():
    parser = statics.GROUP.run_arguments(__doc__.splitlines()[0], statics.RUNWAY_FIX)
    parser.add_argument("--loads", type=int, default=6, help="how many loads of the save before the edge")
    parser.add_argument("--shifts", type=int, default=3, help="how many moves of the world along the runway")
    parser.add_argument("--before", type=float, default=499.0,
                        help="how far from the origin the rover stops for line 1, in metres (under %g)"
                             % statics.SHIFT_M)
    parser.add_argument("--tolerance", type=float, default=0.05,
                        help="how close to the spot of line 1 the rover stops for line 2, in metres")
    options = parser.parse_args()
    statics.play_runway_fix(options, statics.LAUNCHED[statics.RUNWAY_FIX][0])


if __name__ == "__main__":
    main()
