"""Plays the protocol of "Checking the culprit: a light probe on the runway".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install stock --log light-probe-stock.log.gz > light-probe-stock.txt

--install names the install KSP runs: stock (without this mod) or fix (with it, as installed). Both play
the craft damper-bounce-light-probe.craft (an OKTO2 probe core on three LT-05 micro landing struts, about 100 kg), launched onto the runway, in the game damper-bounce.

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It does what a player does: launch the craft onto the runway from the space centre, as its launch dialog does
(launched as they are, its suspensions, in automatic, are set by this mod at the first physics step, from the probe's mass
shared equally among its legs; the game sets them without it). It samples the probe and its legs at every other
physics step for 20 s from the moment physics runs (sample_members): its speed over the ground, its vertical speed,
its parts, and of each leg whether it touches the ground.

Its output is the raw log of ksptest.py: one section per scene, one JSON entry per reading. extract.py reads it with the
KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import lightvessels  # noqa: E402

if __name__ == "__main__":
    lightvessels.run_main(__doc__.splitlines()[0], lightvessels.PROBE)
