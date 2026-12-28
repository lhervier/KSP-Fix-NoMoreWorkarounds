"""Plays the protocol of "Features: automatic worked out again".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here), then run:

    python run.py --install fix --log reworked-fix.log.gz > reworked-fix.txt

It launches the game's Two-Stage Lander and puts it in orbit of the Mun, Jool, the Sun and Eve; it alters a spring there,
saves the game and loads it again. Then it launches the game's Rover + Skycrane onto the runway and lets its skycrane go,
its engines lit; then the same craft, its rover put in manual in the VAB, onto the launch pad. It reads the Suspensions
window at each step.

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. Its output is the
raw log of ksptest.py: one section per scene, one JSON entry per reading. extract.py reads it with the KSP.log of the
session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import automatic  # noqa: E402

if __name__ == "__main__":
    automatic.run_main(__doc__.splitlines()[0], automatic.REWORKED)
