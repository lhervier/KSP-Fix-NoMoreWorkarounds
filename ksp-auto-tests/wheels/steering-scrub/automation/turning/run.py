"""Plays the protocol of "A rover and a crane turning".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install stock --log turning-stock.log.gz > turning-stock.txt

--install names the install KSP runs: stock (without this mod) or fix (with it, as installed). Both load
steering-scrub-rover-save-again (a rover of 0.6 t on four S2 wheels, at rest on the Mun) and
steering-scrub-crane-save-again (a crane of 19 t on six TR-2L wheels, three fuel tanks hanging under its arch, at the
same place), from the game
steering-scrub.

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It does what a player does: three times, load the save, wait until the craft lies still, hold the steering to the left
(the rover at full lock, then at 40 %; the crane at full lock), then release the brakes and hold the wheel throttle
(12 % for the rover, 100 % for the crane; set_controls).
SAS is off. It samples the craft and its wheels at every other physics step for 8 s from there (sample_members).

Its output is the raw log of ksptest.py: one section per run, one JSON entry per reading. extract.py reads it with the
KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import steeringscrub  # noqa: E402

if __name__ == "__main__":
    steeringscrub.run_main(__doc__.splitlines()[0], steeringscrub.TURNING)
