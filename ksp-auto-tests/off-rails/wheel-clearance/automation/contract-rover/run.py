"""Plays the protocol of "Checking a contract's rover with ReStock".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install restock-stock --log contract-rover-restock-stock.log.gz > contract-rover-restock-stock.txt

--install names the install KSP runs: restock-stock (without this mod) or restock-fix (with it, as installed). It
starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It loads wheel-clearance-contract-rover three times in a row (the unfinished rover of a contract, on Minmus, never
loaded: KSP sets it down on the ground as physics starts), and touches nothing.
It samples the rover at every other physics step for 30 s from the moment physics runs (sample_members): its speed, the
height of its root part, how far it leans, its parts, which of its wheels touch the ground.

Its output is the raw log of ksptest.py: one section per save, one JSON entry per reading. extract.py reads it with the
KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import wheelclearance  # noqa: E402

if __name__ == "__main__":
    wheelclearance.run_main(__doc__.splitlines()[0], wheelclearance.ROVER)
