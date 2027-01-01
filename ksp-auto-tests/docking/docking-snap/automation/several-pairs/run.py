"""Plays "Checking several pairs of ports at once": two modules of a base, 20 t each, docked by two
or three pairs of ports at once, on the runway and in orbit, and nothing touched afterwards.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log several-pairs-stock.log.gz > several-pairs-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It loads four
saves, drives one module straight ahead to the other on the runway, lets it drift in orbit. Then it only looks: the gap of
every pair, every half second, until they are aligned. In the last scene, it undocks the first pair and looks again.

It never saves the game. Its output is the raw log of ksptest.py: one section per scene.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import dockingsnap  # noqa: E402


def main():
    parser = dockingsnap.GROUP.run_arguments(__doc__.splitlines()[0], dockingsnap.PAIRS)
    dockingsnap.play_pairs(parser.parse_args())


if __name__ == "__main__":
    main()
