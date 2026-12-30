"""Plays the protocol of "Checking the culprit: a rover docking to a base standing on girders".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install stock --log docking-stock.log.gz > docking-stock.txt

--install names the install KSP runs: stock (without this mod) or fix (with it, as installed). Both play
fixed-tuning-docking-save-again (a rover of 1.17 t on four RoveMax M1 wheels on the runway, 11 m from a base of about
45 t standing on four girders), in the game fixed-tuning.

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It does what a player does: load the save, let the brakes go and drive the rover straight ahead along its heading at
0.8 m/s, until its Clamp-O-Tron Jr. port docks to the base's and it stalls against it (drive); its suspensions are
left as they come: in automatic with this mod, which sets them for the rover's mean mass as the save loads; to the game
without it. From the start of the drive, it samples the rover at every other physics step for 40 s (sample_members):
its speed over the ground, its vertical speed, its parts (the base's join them once docked), and of each wheel whether
it touches the ground, its spring, and whether it is broken. Then it lists the craft.

Its output is the raw log of ksptest.py: one section per scene, one JSON entry per reading. extract.py reads it with the
KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import fixedtuning  # noqa: E402

if __name__ == "__main__":
    fixedtuning.run_main(__doc__.splitlines()[0], fixedtuning.DOCK)
