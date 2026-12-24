"""Makes the save a page of Terrain Grip loads, with this mod: the save made without it, loaded with this mod,
and saved again once every craft has come to rest. Steps 2 to 5 of setup.py, which runs it.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but Python 3:
no AI, no package to install. setup.py sets the install up (fix: this mod as installed), then runs:

    python run-save-again.py --save terrain-grip-legs-on-grass --saved terrain-grip-legs-on-grass-save-again
        --page legs-on-grass --log save-again.log.gz > save-again.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

It does what a player does: load the save, make the rocket or the rover the active vessel, set its suspensions in the
Suspensions window for the mass they carry now (Current), go back to Valentina, wait until both lie still, then save
the game. On the ice, the vessel slides on with this mod: it waits for Valentina alone, and saves the vessel sliding.
Before saving, it lists the craft loaded. Then it takes out of the save what this mod wrote into it, but the setting of
the suspensions (ModuleSuspensionTuning), which this mod reads back and the game leaves alone without this mod. Last,
it reads both saves from the disk: their craft, the game's own setting of every suspension, and this mod's.

Its output is the raw log of ksptest.py: one section per step, one JSON entry per reading. extract-save-again.py reads
it with the KSP.log of the session (--log).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import terraingrip  # noqa: E402

if __name__ == "__main__":
    terraingrip.construction.run_save_again_main(terraingrip, __doc__.splitlines()[0])
