"""Plays the protocol of "Checking the culprit: a trike parked across a slope".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install fix --log parked-trike-fix.log.gz > parked-trike-fix.txt

--install names the install KSP runs: stock (without this mod), fix (with it, as installed) or fix-off (with it, this
fix turned off). All three load wheel-creep-parked-trike-save-again (WheelCreep Trike, parked on Eve across a slope of
3 degrees, brakes on), from the game wheel-creep. It starts KSP from KSPDIR when none answers, and quits it at the end
unless --keep-running is given.

It does what a player does: load the save, and touch nothing. It reads the heading of the trike on the navball
(get_state) 12 s after the load, then 5 and 10 minutes later; on stock, where the trike is over in seconds, 30 s after
the load only. All along, it samples the trike (sample_members): the position of its three wheels, whether their tyre
touches the ground and the load on it, its speed over the ground, its mass and its gravity.

Its output is the raw log of ksptest.py: one JSON entry per reading. extract.py reads it with the KSP.log of the session
(--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import wheelcreep  # noqa: E402

if __name__ == "__main__":
    wheelcreep.run_main(__doc__.splitlines()[0], wheelcreep.TRIKE)
