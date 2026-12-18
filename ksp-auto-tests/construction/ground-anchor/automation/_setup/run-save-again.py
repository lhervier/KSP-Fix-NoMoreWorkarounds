"""Makes the save a page of Ground Anchor loads, with this mod: the save made by hand on stock, loaded with this mod,
and saved again once every craft has come to rest. Steps 2 to 5 of setup.py, which runs it.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. setup.py sets the install up (fix: this mod as installed), then runs:

    python run-save-again.py --save ground-anchor-anchoring --saved ground-anchor-anchoring-save-again
        --page anchoring --log save-again.log.gz > save-again.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It does what a player does: load the save, wait until every craft lies still, then save the game. Before saving, it
lists the craft loaded and, for below-50-frames-per-second, records its base with KSP Diag - Landed Vessel (Moved: where
it came to rest, from where the save put it) and KSP Diag - Terrain Height. Then it takes out of the save what this mod
wrote into it: without this mod, KSP loads it as it would the save it started from. Last, it reads both saves from the
disk.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading. extract-save-again.py reads
it with the KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import groundanchor  # noqa: E402

if __name__ == "__main__":
    groundanchor.construction.run_save_again_main(groundanchor, __doc__.splitlines()[0])
