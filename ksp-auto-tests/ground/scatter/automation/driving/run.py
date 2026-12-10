"""Plays the protocol of "Checking the scatter: driving on while the world moves": a rover alone on the grass south of
the runway of the KSC drives due south, and the object of scatter nearest to it is read by KSP Diag - Scatter just
before a move of the origin of the world, just after it, and as far on again with no move.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log moves-stock.log.gz > moves-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. For each load of
scatter-driving-kerbin (--loads), one move of the origin: it turns on Infinite Electricity, waits for the origin to be
on the rover, drives due south until the rover is --before metres from it, the last 20 m at a walking pace, waits for
the list of the nearest objects to settle, pins the first and records its line; creeps on until the origin moves,
and records the same object; drives on as far again, and records it once more. --log copies KSP.log, where the
extraction reads what this mod wrote and the versions.

It never saves the game. Its output is the raw log of ksptest.py: one section per record, "load <n> before", "load <n>
after", "load <n> again", with the distance to the origin and the position of the rover.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import scatter  # noqa: E402


def main():
    parser = scatter.GROUP.run_arguments(__doc__.splitlines()[0], "driving")
    parser.add_argument("--loads", type=int, default=6, help="how many loads, one move of the origin each")
    parser.add_argument("--before", type=float, default=498.0,
                        help="how far from the origin the rover stops before the move, in metres (under 500)")
    options = parser.parse_args()
    if not options.log:
        raise SystemExit("--log is needed: the extraction reads KSP.log")
    scatter.play_moves(options, scatter.SAVES["driving"][options.install][0])


if __name__ == "__main__":
    main()
