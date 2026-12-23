"""Makes the save a page of Suspension Colliders loads, with this mod: the save made without it, loaded with this mod,
and saved again once every craft has come to rest. Steps 2 and 3 of setup.py, which runs it.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. setup.py sets the install up (fix: this mod as installed), then runs:

    python run-save-again.py --save suspension-colliders-lone-wheel --saved suspension-colliders-lone-wheel-save-again
        --page lone-wheel --log save-again.log.gz > save-again.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It does what a player does: load the save, wait until every craft lies still, then save the game. Before saving, it
lists the craft loaded. Then it takes out of the save what this mod wrote into it, the ModuleSuspensionTuning of each
wheel among it: without this mod, KSP loads it as it would the save it started from. Last, it reads both saves from
the disk: their craft, and the setting of every suspension.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading. extract-save-again.py reads
it with the KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import suspensioncolliders  # noqa: E402

if __name__ == "__main__":
    suspensioncolliders.construction.run_save_again_main(suspensioncolliders, __doc__.splitlines()[0])
