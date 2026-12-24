"""Makes the save a page of Tyre Lag loads, with this mod: the save made without it, loaded with this mod,
and saved again once every craft has come to rest. Step 2 of setup.py, which runs it.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. setup.py sets the install up (fix: this mod as installed), then runs:

    python run-save-again.py --save tyre-lag-struck-probe --saved tyre-lag-struck-probe-save-again
        --page struck-probe --log save-again.log.gz > save-again.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It does what a player does: load the save, make the probe the active vessel, set its suspensions in the Suspensions
window for the mass they carry now (Current), go back to the pusher, wait until both lie still, then save the game.
Before saving, it lists the craft loaded. Then it takes out of the save what this mod wrote into it, but the setting
of the suspensions (ModuleSuspensionTuning), which this mod reads back and the game leaves alone without this mod.
Last, it reads both saves from the disk: their craft, the game's own setting of every suspension, and this mod's.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading. extract-save-again.py reads
it with the KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import tyrelag  # noqa: E402

if __name__ == "__main__":
    tyrelag.construction.run_save_again_main(tyrelag, __doc__.splitlines()[0])
