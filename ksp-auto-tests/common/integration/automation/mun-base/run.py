"""Plays the protocol of "Integration: a base on the Mun".

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here), then run:

    python run.py --install fix --log mun-base-fix.log.gz > mun-base-fix.txt

It loads integration-mun-base from the game integration: a player's base of 750 parts on the Mun, made with this mod
(25 vessels docked into it, a lander and a tanker on their legs among them, 19 robotic parts). It starts KSP from KSPDIR when none answers, and quits it at the end unless
--keep-running is given.

First the save is loaded, left a minute and saved with this mod, as a player's game. Then three stages, each as
physics starts on the vessel: that save loaded; the vessel warped an hour on rails; the game saved and loaded
again. At each: the vessel sampled for a minute (speed, vertical speed, parts), its shape read at the start and the end
of that minute and a minute later, with the place of its root part on the Mun, its robotic parts and its Suspensions
window.

Its output is the raw log of ksptest.py: one section per stage, one JSON entry per reading. extract.py reads it with the
KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import integration  # noqa: E402

if __name__ == "__main__":
    integration.run_main(__doc__.splitlines()[0], integration.MUN_BASE)
