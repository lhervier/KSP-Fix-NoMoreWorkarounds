"""Plays the protocol of "Checking the culprit: a lone wheel on the runway".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install stock --log lone-wheel-stock.log.gz > lone-wheel-stock.txt

--install names the install KSP runs: stock (without this mod) or fix (with it, as installed). Both load
suspension-colliders-lone-wheel-save-again (parts lying alone on the runway, two TR-2L wheels among them), from the
game suspension-colliders. It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is
given.

It does what a player does, three times in a row: load the save, and touch nothing for 50 s. The first wheel is on the
springs the game gives it, the second on springs set by hand, as the save holds them. It samples both wheels together
over the last 20 s (sample_members): their height, their vertical speed, their lean, their suspension.

Its output is the raw log of ksptest.py: one JSON entry per reading. extract.py reads it with the KSP.log of the session
(--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import suspensioncolliders  # noqa: E402

if __name__ == "__main__":
    suspensioncolliders.run_main(__doc__.splitlines()[0], suspensioncolliders.RUNWAY)
