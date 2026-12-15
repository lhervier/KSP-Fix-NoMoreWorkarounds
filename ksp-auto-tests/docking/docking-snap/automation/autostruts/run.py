"""Plays "Checking autostruts across the ports": a lander docks to a station around the Mun, its parts' autostruts set
to heaviest part, to root, then to grandparent, and with this mod the ports are aligned.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log autostruts-stock.log.gz > autostruts-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It loads each save
in turn: docking-snap-heaviest-mun, docking-snap-root-mun, docking-snap-grandparent-mun, and with this mod
docking-snap-aligning-mun. In the first three the lander, 70 cm from a port of the station, docks a few seconds after
the load; it waits for that, and reads the ports and the autostruts. With this mod it then opens the window of the
lander's port, turns Align ports on (at its default speed, 10 % per second) and reads the window every half second
until the switch is gone, the ports aligned, or turned off, the alignment stopped; then the ports and the autostruts
again. The fourth save loads the two docked in place, the alignment 30 % through its course, and goes on
from there.

It never saves the game. Its output is the raw log of ksptest.py: one section per save and step (load, docking,
aligning).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import dockingsnap  # noqa: E402


def main():
    parser = dockingsnap.GROUP.run_arguments(__doc__.splitlines()[0], dockingsnap.AUTOSTRUTS)
    dockingsnap.play_autostruts(parser.parse_args())


if __name__ == "__main__":
    main()
