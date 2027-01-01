"""Plays "Checking ports that align by themselves": a lander left to dock to a station around the Mun, then a rover driven
to the port of a base on the runway, and nothing touched afterwards.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log auto-align-stock.log.gz > auto-align-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It loads
docking-snap-heaviest-mun, where the lander docks by itself, then docking-snap-rover-runway, where it drives the rover
straight ahead at 0.8 m/s until it docks. Then it only looks, the brakes left off: the ports and the camera, every half
second, until the ports are aligned and the camera is back.

It never saves the game. Its output is the raw log of ksptest.py: one section per scene.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import dockingsnap  # noqa: E402


def main():
    parser = dockingsnap.GROUP.run_arguments(__doc__.splitlines()[0], dockingsnap.AUTO)
    dockingsnap.play_auto(parser.parse_args())


if __name__ == "__main__":
    main()
