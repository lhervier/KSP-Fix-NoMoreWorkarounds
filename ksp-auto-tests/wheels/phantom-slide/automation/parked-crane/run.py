"""Plays the protocol of "Checking the culprit: a crane parked on the Mun".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install fix --log parked-crane-fix.log.gz > parked-crane-fix.txt

--install names the install KSP runs: stock (without this mod) or fix (with it, as installed). Both load
phantom-slide-parked-crane-save-again (SuspensionBounce Crane, parked on the Mun, brakes on), from the game
phantom-slide. It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It does what a player does: load the save, and touch nothing for six minutes. All along, it samples the crane
(sample_members): the position of its six wheels, whether their tyre touches the ground and the load on it, its parts,
its mass and its gravity. At the end, for ten seconds, it reads at every physics step the velocity the physics gives for
each wheel and where that wheel is, then the load and the force of each tyre (suspension_read of KSP Diag - Suspension).

Its output is the raw log of ksptest.py: one JSON entry per reading. extract.py reads it with the KSP.log of the session
(--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import phantomslide  # noqa: E402

if __name__ == "__main__":
    phantomslide.run_main(__doc__.splitlines()[0], phantomslide.CRANE)
