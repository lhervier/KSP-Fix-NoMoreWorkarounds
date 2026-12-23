"""Sets up the install of KSPDIR for every page of Wheel Creep: the sandbox game, the saves made without this
mod, and the saves a script makes again with this mod, validated.

    python setup.py                     every step, one after the other
    python setup.py --step 2            one step only

The steps, KSP closed at the start of each (a step that plays starts KSP from KSPDIR and quits it at its end):

    1   the game wheel-creep, its persistent.sfs from wheel-creep-parked-trike, and the save made without this mod
        (no script makes it): wheel-creep-parked-trike (WheelCreep Trike, a rover of about 200 kg on three RoveMax S2
        wheels, parked on Eve across a slope of 3 degrees, brakes on). A game already there is kept, its saves written
        again. It changes nothing but saves/.
    2   with this mod (../mods-fix.txt): wheel-creep-parked-trike-save-again, the trike saved again once at rest with
        this mod, what this mod wrote into the save taken out (run-save-again.py)

With --pages (run-all.py gives the pages it plays, each on its install), a step is skipped when none of them loads its
save. Step 2 writes the settings.cfg of the tests and puts the mods of the install fix into GameData: CKAN's by its
command line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub release
otherwise (--from-github: always). With --no-install, it only checks that GameData holds ours as its list says. Each
page's setup.py then puts the mods of its own install. It asks before changing anything (--yes: it does not).

Step 2 writes into --out its raw log (<page>-save-again.txt), the KSP.log of its session (.log.gz), the
Markdown of its extraction (.md) and the save it made (.sfs.zip), and stops when the validation of that save fails: the
trike not at rest, missing, a suspension whose setting changed. Python 3 alone, and CKAN.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import wheelcreep  # noqa: E402

if __name__ == "__main__":
    wheelcreep.construction.setup_main(wheelcreep, __doc__.splitlines()[0], HERE)
