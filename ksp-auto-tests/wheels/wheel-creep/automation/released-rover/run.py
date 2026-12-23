"""Plays the protocol of "Checking the culprit: a rover rolling in a hollow".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install fix --log released-rover-fix.log.gz > released-rover-fix.txt

--install names the install KSP runs: stock (without this mod), fix (with it, as installed) or fix-off (with it, this
fix turned off). All three load wheel-creep-released-rover-save-again (WheelCreep Rover, 14 t on six TR-2L wheels,
parked on Eve on the side of a hollow, brakes on), from the game wheel-creep. It starts KSP from KSPDIR when none
answers, and quits it at the end unless --keep-running is given.

It does what a player does: load the save, wait 5 s, release the brakes, and touch nothing for 25 s. The rover rolls
down into its hollow, climbs the other side, stops and rolls back. It reads the heading of the rover on the navball
(get_state) at the end of both; and all along, it samples the rover (sample_members): the position of its six wheels,
whether their tyre touches the ground and the load on it, its speed over the ground, its mass and its gravity.

Its output is the raw log of ksptest.py: one JSON entry per reading. extract.py reads it with the KSP.log of the session
(--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import wheelcreep  # noqa: E402

if __name__ == "__main__":
    wheelcreep.run_main(__doc__.splitlines()[0], wheelcreep.ROVER)
