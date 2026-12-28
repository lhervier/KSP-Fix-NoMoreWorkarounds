"""Plays the protocol of "Features: a tall lander with its tanks full".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here), then run:

    python run.py --install fix --log tall-lander-fix.log.gz > tall-lander-fix.txt

It launches fixed-tuning-tall-lander.craft (a cabin and a small tank on a decoupler over a long tank on four LT-2 legs), and stands it
upright on open ground west of the space centre in five states: its tanks full, in automatic, set for Full, and with the
game's springs; then 5 % of fuel in its long tank, in automatic and with the game's springs. It reads how far it leans
from the vertical and the Suspensions window each time.

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. Its output is the
raw log of ksptest.py: one section per scene, one JSON entry per reading. extract.py reads it with the KSP.log of the
session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import automatic  # noqa: E402

if __name__ == "__main__":
    automatic.run_main(__doc__.splitlines()[0], automatic.TALL)
