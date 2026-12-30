"""Plays the protocol of "Features: automatic in the hangar".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here), then run:

    python run.py --install fix --log editor-fix.log.gz > editor-fix.txt

It opens the VAB, loads the game's Two-Stage Lander (four radial tanks with a leg each, held by decouplers to the
ascent stage), says one leg carries nothing but its tank, sets another by hand (the Mun, a damping ratio of 0.4, 77
kN/m), saves the craft, loads it again and launches it. It reads the Suspensions window at each step.

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. Its output is the
raw log of ksptest.py: one section per scene, one JSON entry per reading. extract.py reads it with the KSP.log of the
session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import automatic  # noqa: E402

if __name__ == "__main__":
    automatic.run_main(__doc__.splitlines()[0], automatic.EDITOR)
