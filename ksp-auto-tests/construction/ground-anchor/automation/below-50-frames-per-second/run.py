"""Plays the protocol of "Checking the anchor: below 50 frames per second": a base deployed on the Desert Airfield, an
anchor and a battery on top of it, loaded ten times, KSP capped at 30 frames per second.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install stock --log below-50-frames-per-second-stock.log.gz > below-50-frames-per-second-stock.txt

--install names the install KSP runs: stock or fix, both loading ground-anchor-below-50-frames-per-second-save-again
from the game ground-anchor. It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running
is given.

It does what a player does: load the save and wait until every craft lies still; measure the frame rate; read the base
with both Diags, its anchor as target; then nine times: save the game as ground-anchor-edited, load that save, wait,
read the base. The mouse pointer moves: nobody may use the mouse meanwhile.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading. extract.py reads it with the
KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import groundanchor  # noqa: E402

if __name__ == "__main__":
    groundanchor.run_main(__doc__.splitlines()[0], groundanchor.BELOW_50)
