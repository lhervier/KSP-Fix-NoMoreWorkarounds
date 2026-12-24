"""Plays the protocol of "Checking the culprit: a braked rover on ice".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python
3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install fix --log rover-on-ice-fix.log.gz > rover-on-ice-fix.txt

--install names the install KSP runs: stock (without this mod) or fix (with it, as installed). Both load
terrain-grip-rover-on-ice-save-again (TerrainGrip Rover on its six TR-2L wheels, brakes on, on a slope of Vall, which
is ice, Valentina nearby, the active vessel), from the game terrain-grip. It starts KSP from KSPDIR when none answers,
and quits it at the end unless --keep-running is given.

It does what a player does, twice over: load the save, touch nothing, and watch the vessel for a minute. It samples it
ten times a second (sample_members): where its six wheels and Valentina are, whether each touches the ground, and the
load on it; and reads the slope of the ground under it (get_terrain).

Its output is the raw log of ksptest.py: one JSON entry per reading. extract.py reads it with the KSP.log of the
session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terraingrip  # noqa: E402

if __name__ == "__main__":
    terraingrip.run_main(__doc__.splitlines()[0], terraingrip.ROVER_ICE)
