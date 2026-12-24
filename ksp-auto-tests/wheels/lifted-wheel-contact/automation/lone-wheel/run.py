"""Plays the protocol of "Checking the culprit: a lone wheel on the Mun".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install stock --log lone-wheel-stock.log.gz > lone-wheel-stock.txt

--install names the install KSP runs: stock (without this mod) or fix (with it, as installed). Both load
lifted-wheel-contact-lone-wheel (parts lying alone on the Mun, two TR-2L wheels among them), from the game
lifted-wheel-contact. It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is
given.

It does what a player does, five times in a row: load the save, touch nothing for 30 s, go to the tracking station,
which saves the game. It samples both wheels at every physics step of the 30 s (sample_members), then reads in
persistent.sfs the situation of each part lying alone: the one the tracking station lists.

Its output is the raw log of ksptest.py: one JSON entry per reading. extract.py reads it with the KSP.log of the session
(--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import liftedwheelcontact  # noqa: E402

if __name__ == "__main__":
    liftedwheelcontact.run_main(__doc__.splitlines()[0], liftedwheelcontact.LONE)
