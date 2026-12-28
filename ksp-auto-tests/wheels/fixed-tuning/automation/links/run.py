"""Plays the protocol of "Features: who carries whom".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here), then run:

    python run.py --install fix --log links-fix.log.gz > links-fix.txt

It loads fixed-tuning-tank-graze (a probe with a leg, docked to a fuel tank), says in the window that the probe carries the
tank, saves the game and loads it, and undocks; then integration-mun-crane (a crane on six wheels on the Mun, docked to the
tanker it holds), and says that the crane carries the tanker. It reads the Suspensions window at each step, and what
the ports keep.

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. Its output is the
raw log of ksptest.py: one section per scene, one JSON entry per reading. extract.py reads it with the KSP.log of the
session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import automatic  # noqa: E402

if __name__ == "__main__":
    automatic.run_main(__doc__.splitlines()[0], automatic.LINKS)
