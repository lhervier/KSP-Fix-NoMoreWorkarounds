"""Plays the protocol of "Checking the culprit: a plane loaded in the air".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install mechjeb-stock --log loaded-in-flight-mechjeb-stock.log.gz > loaded-in-flight-mechjeb-stock.txt

--install names the install KSP runs: mechjeb-stock (without this mod) or mechjeb-fix (with it, as installed), both with
MechJeb. Both play fixed-tuning-loaded-in-flight (the Aeris 3A in the air, 13 km from the runway), in the game
fixed-tuning.

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It does what a player does: load the save, click "Autoland" in MechJeb's window, turn SAS off, and leave the plane alone.
The runway and the speeds are written into MechJeb's settings file first, anew. From 100 m of altitude down, it samples
the plane and its landing gears at every physics step for 45 s, to its stop (sample_members): its speeds, its parts, and
of each gear whether it touches, how far it is pushed in, and its spring. About four minutes. Leave the mouse and the
window of KSP alone meanwhile.

Its output is the raw log of ksptest.py: one section per scene, one JSON entry per reading. extract.py reads it with the
KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import fixedtuning  # noqa: E402

if __name__ == "__main__":
    fixedtuning.run_main(__doc__.splitlines()[0], fixedtuning.PLANE)
