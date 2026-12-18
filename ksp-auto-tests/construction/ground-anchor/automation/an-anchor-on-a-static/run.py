"""Plays the protocol of "An anchor on a static": on the runway of the KSC, then on that of the Desert Airfield, an
anchor deployed alone and one under a battery, then the game saved and loaded three times.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install stock --log an-anchor-on-a-static-stock.log.gz > an-anchor-on-a-static-stock.txt

--install names the install KSP runs: stock or fix, both loading ground-anchor-static-runway-save-again and
ground-anchor-static-desert-airfield-save-again from the game ground-anchor. It starts KSP from KSPDIR when none
answers, and quits it at the end unless --keep-running is given.

It does what a player does, on each runway: load the save and wait until every craft lies still; twice: open the
construction panel, click the slot of an anchor in the cabin's inventory, then an empty slot of Bill's, close the panel,
walk Bill away from the rover (3 m, then 2 m aside), open his part action window, click the deploy icon of the anchor's
slot, and deploy it as the jump key does (deploy_ground_part); then pick the Place tool, click a battery of the rover,
and click on top of the second anchor; read both anchors with both Diags, each as target; then three times: save the
game as ground-anchor-edited, load that save, wait, read both anchors. The clicks go where locate_part and
read_inventories say the game shows the parts and the slots, the camera 7 m from Bill, heading 0 deg, pitch 35 deg. The
mouse pointer moves: nobody may use the mouse meanwhile.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading. extract.py reads it with the
KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import groundanchor  # noqa: E402

if __name__ == "__main__":
    groundanchor.run_main(__doc__.splitlines()[0], groundanchor.STATIC)
