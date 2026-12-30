"""Plays the protocol of "Features: a plane, on the runway and landed".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here), then run:

    python run.py --install mechjeb-fix --log plane-mechjeb-fix.log.gz > plane-mechjeb-fix.txt

It launches the game's Aeris 3A onto the runway, its tanks full, reads its landing gears once it is still, and saves the
game. It skips the flight: it makes the save of the approach from the one of the page loaded-in-flight, the same plane in
the air 13 km from the runway, given the setting each gear has on the runway, its tanks at 15 %. It loads it, clicks the
button of MechJeb's autoland, samples the plane at every physics step from 100 m of altitude down, for 45 s, to its stop,
and reads its gears again. Leave the mouse and the window of KSP alone meanwhile.

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. Its output is the
raw log of ksptest.py: one section per scene, one JSON entry per reading. extract.py reads it with the KSP.log of the
session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import automatic  # noqa: E402

if __name__ == "__main__":
    automatic.run_main(__doc__.splitlines()[0], automatic.PLANE)
