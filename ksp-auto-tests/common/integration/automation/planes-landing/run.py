"""Plays the protocol of "Integration: planes landing".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install mechjeb-fix --log planes-landing-mechjeb-fix.log.gz > planes-landing-mechjeb-fix.txt

--install names the install KSP runs: mechjeb-stock (without this mod) or mechjeb-fix (with it, as installed), both with
MechJeb. It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It writes
MechJeb's settings file anew before each plane.

Two planes, about four minutes each: the save loaded, the plane in the air 13 km from the runway; ten seconds later, the
button of MechJeb's autoland clicked and SAS turned off; from 100 m of altitude down, the plane and its landing gears
sampled at every physics step, for 45 s, to its stop. Leave the mouse and the window of KSP alone meanwhile.

Its output is the raw log of ksptest.py: one section per plane, one JSON entry per reading. extract.py reads it with the
KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import planes  # noqa: E402

if __name__ == "__main__":
    planes.run_main(__doc__.splitlines()[0])
