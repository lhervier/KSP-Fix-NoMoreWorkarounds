"""Plays the protocol of "Features: legs off the ground".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here), then run:

    python run.py --install fix --log off-ground-fix.log.gz > off-ground-fix.txt

It loads damper-bounce-landing-leg-save-again: a lander on eight LT-1 legs, four of them off the ground, Bill beside it.
It reads the lander in automatic; then, in the Suspensions window, puts it in manual, unticks the four legs off the
ground and presses Current; saves the game and loads it again. It reads the window and each leg at each step.

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. Its output is the
raw log of ksptest.py: one section per scene, one JSON entry per reading. extract.py reads it with the KSP.log of the
session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import automatic  # noqa: E402

if __name__ == "__main__":
    automatic.run_main(__doc__.splitlines()[0], automatic.OFF_GROUND)
