"""Plays the protocol of "Checking the culprit: a light rover on Eve".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install stock --log light-rover-stock.log.gz > light-rover-stock.txt

--install names the install KSP runs: stock (without this mod) or fix (with it, as installed). Both play
damper-bounce-light-rover-eve-save-again (a rover of a quarter of a ton on four RoveMax S2 wheels at rest on Eve), in the game damper-bounce.

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It does what a player does: load the save (its suspensions in automatic: this mod sets them as it loads, from
the rover's mass shared equally among its wheels; the game sets them without it). It samples the rover and its wheels
at every other physics step for 30 s from the moment physics runs (sample_members): its speed over the ground, its
vertical speed, its parts, and of each wheel whether it touches the ground.

Its output is the raw log of ksptest.py: one section per scene, one JSON entry per reading. extract.py reads it with the
KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import lightvessels  # noqa: E402

if __name__ == "__main__":
    lightvessels.run_main(__doc__.splitlines()[0], lightvessels.ROVER)
