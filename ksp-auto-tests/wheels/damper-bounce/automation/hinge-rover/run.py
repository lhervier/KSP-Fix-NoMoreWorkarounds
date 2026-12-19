"""Plays the protocol of "Checking the culprit: a rover lowered onto its wheels on Eve": the rover held up on its
hinges, lowered onto its wheels by its KAL-1000 played backwards, and watched for 45 s.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install stock --log hinge-rover-stock.log.gz > hinge-rover-stock.txt

--install names the install KSP runs: stock loads damper-bounce-hinge-rover-save-again (its springs left to the game)
then damper-bounce-hinge-rover-springs-by-hand-save-again (springs at their stiffest, dampers at their softest, set by
hand); fix loads the first, all from the game damper-bounce.

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It does what a player does: load the save and let the rover come to rest on its hinges; open the window of its KAL-1000,
set its play speed to 100 %, its direction backwards, and play. From that click, it samples the rover at every other
physics step for 45 s (sample_members): its horizontal speed over the ground, its altitude, whether it touches the
ground, its parts.

Its output is the raw log of ksptest.py: one section per scene, one JSON entry per reading. extract.py reads it with the
KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import damperbounce  # noqa: E402

if __name__ == "__main__":
    damperbounce.run_main(__doc__.splitlines()[0], damperbounce.HINGE)
