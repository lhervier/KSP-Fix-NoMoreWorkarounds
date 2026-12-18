"""Plays the protocol of "Checking the anchor: anchoring a base": the ground anchor of Bill's inventory deployed on the
desert of Kerbin, alone, then, from the save again, with a battery of the rover on top of it; each saved and loaded
twice.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the same
--install), then run:

    python run.py --install stock --log anchoring-stock.log.gz > anchoring-stock.txt

--install names the install KSP runs: stock or fix, both loading ground-anchor-anchoring-save-again from the game
ground-anchor. It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It does what a player does, for each case: load the save and wait until every craft lies still; walk Bill 3 m away from
the rover; open his part action window, click the deploy icon of the anchor's slot, and deploy it as the jump key does
(deploy_ground_part), which waits until its screws are in; for the second case, pick the Place tool of the construction
panel, click a battery of the rover, and click on top of the anchor; read the anchor with both Diags, the anchor as
target; then twice: save the game as ground-anchor-edited, load that save, wait, read the anchor. The clicks go where
locate_part and read_inventories say the game shows the parts and the slots, the camera 7 m from Bill, heading 0 deg,
pitch 35 deg. The mouse pointer moves: nobody may use the mouse meanwhile.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading. extract.py reads it with the
KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import groundanchor  # noqa: E402

if __name__ == "__main__":
    groundanchor.run_main(__doc__.splitlines()[0], groundanchor.ANCHORING)
