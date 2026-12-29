"""Plays the protocol of "Features: a truck whose load is moved".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here), then run:

    python run.py --install fix --log moved-load-fix.log.gz > moved-load-fix.txt

It launches fixed-tuning-moved-load.craft (a truck of 7.4 t on four RoveMax M1 wheels, a half-full ore tank at each end
of its deck) and puts it down on the flat grass south of the runway. It moves all the ore to the rear tank, as a player
does, tries Current, levels the truck on the ground, moves all the ore to the front tank, and levels it again. It reads
the navball, the tilt of the deck, the ore and the Suspensions window each time.

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. Its output is the
raw log of ksptest.py: one section per scene, one JSON entry per reading. extract.py reads it with the KSP.log of the
session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import automatic  # noqa: E402

if __name__ == "__main__":
    automatic.run_main(__doc__.splitlines()[0], automatic.MOVED_LOAD)
