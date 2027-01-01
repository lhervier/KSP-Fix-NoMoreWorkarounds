"""Plays "Checking the undocking of several pairs": two modules docked by two pairs of ports in orbit, undocked pair by pair.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log undocking-stock.log.gz > undocking-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. In each scene, it
waits for both pairs to dock, presses Undock in the window of the first one, reads the ports, then presses Undock in the
window of the other one, if there is such a button. Two scenes save and load the game between the docking and the first
Undock, the two others between the first Undock and the second.

It saves the game under one name of its own, lost-undock-button-midway. Its output is the raw log of ksptest.py: one
section per scene.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import lostundock  # noqa: E402


def main():
    parser = lostundock.GROUP.run_arguments(__doc__.splitlines()[0], lostundock.UNDOCKING)
    lostundock.play_undocking(parser.parse_args())


if __name__ == "__main__":
    main()
