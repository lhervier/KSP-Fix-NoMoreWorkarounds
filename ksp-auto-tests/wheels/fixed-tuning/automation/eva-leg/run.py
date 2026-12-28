"""Plays the protocol of "Features: a leg put back in EVA construction".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here), then run:

    python run.py --install fix --log eva-leg-fix.log.gz > eva-leg-fix.txt

It loads damper-bounce-landing-leg-save-again (a lander on eight LT-05 legs, Bill beside it) three times, and Bill takes a leg off
with the Place tool and puts it back on the tank: every leg in automatic; the others set by the player; that leg alone set by the
player (then saved and loaded again). The settings of the player are written into the legs by the script. It reads every
leg before and after.

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. Its output is the
raw log of ksptest.py: one section per scene, one JSON entry per reading. extract.py reads it with the KSP.log of the
session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import automatic  # noqa: E402

if __name__ == "__main__":
    automatic.run_main(__doc__.splitlines()[0], automatic.EVA_LEG)
