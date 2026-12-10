"""Plays "BurstPQS: the campaigns, the statics" (driving on while the world moves): the protocol of "Checking the
statics: driving on while the world moves" BurstPQS installed.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install burstpqs-stock --log shifts-burstpqs-stock.log.gz > shifts-burstpqs-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It launches Diag2-Rover onto the runway from the space centre of the game statics, then plays the protocol of
the driving page (statics.play_shifts): three shifts of the origin, the deck under the rover read on a spot just
before each shift (line 1), then on the same spot once the origin has shifted (line 2). It never saves the game.

Its output is the raw log of ksptest.py: one section per line, "shift <n> line <k>", one JSON entry per reading.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402


def main():
    parser = statics.GROUP.run_arguments(__doc__.splitlines()[0], statics.CAMPAIGNS_DRIVING)
    parser.add_argument("--shifts", type=int, default=3, help="how many shifts of the origin")
    parser.add_argument("--before", type=float, default=499.0,
                        help="how far from the origin the rover stops for line 1, in metres (under 500)")
    parser.add_argument("--tolerance", type=float, default=0.05,
                        help="how close to the spot of line 1 the rover stops for line 2, in metres")
    options = parser.parse_args()
    statics.play_shifts(options, statics.CAMPAIGNS_ROVER)


if __name__ == "__main__":
    main()
