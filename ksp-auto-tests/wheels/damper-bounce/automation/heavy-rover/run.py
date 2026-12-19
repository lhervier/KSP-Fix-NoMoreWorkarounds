"""Plays the protocol of "Checking the culprit: a heavy rover on Eve": the rover loaded on Eve, and watched for 30 s
from the moment physics runs.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install stock --log heavy-rover-stock.log.gz > heavy-rover-stock.txt

--install names the install KSP runs: stock and fix load damper-bounce-heavy-rover-save-again (a rover of 14 t on six
TR-2L wheels, three tanks of ore on board), parallax-stock and parallax-fix damper-bounce-bulldozer-save-again (the same
with a blade of 3.5 t in place of one of the tanks), all from the game damper-bounce.

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It does what a player does: load the save, and watch. It samples the rover at every other physics step for 30 s from the
moment physics runs (sample_members): its horizontal speed over the ground, its altitude, whether it touches the ground,
its parts.

Its output is the raw log of ksptest.py: one section per scene, one JSON entry per reading. extract.py reads it with the
KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import damperbounce  # noqa: E402

if __name__ == "__main__":
    damperbounce.run_main(__doc__.splitlines()[0], damperbounce.HEAVY)
