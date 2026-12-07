"""Plays the protocol of "Checking the ground: driving on while the world moves": a rover alone on the grass south of
the runway of the KSC drives due south, and the ground under it is read on a spot just before a shift of the floating
origin, then on that same spot again once the origin has shifted.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log shifts-kerbin-stock.log.gz > shifts-kerbin-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It loads the save
of the install once (terrain-driving-kerbin, or terrain-driving-earth under Real Solar System), turns on Infinite
Electricity, waits for the origin of the world to be on the rover, and never changes scene again. Then, for each shift
of the origin (--shifts):

    line 1   it drives due south until the rover is --before metres from the origin, the last 20 m at a walking
             pace, waits for the digits of KSP Diag - Terrain Height to stop moving, and records in both instruments,
             KSP Diag - Terrain Height and KSP Diag - Floating Origin;
    line 2   it creeps on until the origin shifts, drives back to the spot of line 1 in reverse (within --tolerance
             metres), waits for the digits, and records again.

It never saves the game. Its output is the raw log of ksptest.py: one section per line, "shift <n> line <k>", one JSON
entry per reading, the position of the rover included.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402


def main():
    parser = terrain.GROUP.run_arguments(__doc__.splitlines()[0], "driving")
    parser.add_argument("--shifts", type=int, default=3, help="how many shifts of the origin")
    parser.add_argument("--before", type=float, default=499.0,
                        help="how far from the origin the rover stops for line 1, in metres (under %g)"
                             % terrain.SHIFT_M)
    parser.add_argument("--tolerance", type=float, default=0.05,
                        help="how close to the spot of line 1 the rover stops for line 2, in metres")
    options = parser.parse_args()
    terrain.play_shifts(options, terrain.SAVES["driving"][options.install][0])


if __name__ == "__main__":
    main()
