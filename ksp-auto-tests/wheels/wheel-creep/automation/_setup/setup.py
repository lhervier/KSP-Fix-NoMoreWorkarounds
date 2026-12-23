"""Sets up the install of KSPDIR for every page of Wheel Creep: the sandbox game, the saves made without this mod, and
the saves a script makes again with this mod, validated.

    python setup.py                     every step, one after the other
    python setup.py --step 2            one step only

The steps, KSP closed at the start of each (a step that plays starts KSP from KSPDIR and quits it at its end):

    1   the game wheel-creep, its persistent.sfs from wheel-creep-parked-trike, and the saves no script makes:
        wheel-creep-parked-trike (WheelCreep Trike, a rover of about 200 kg on three RoveMax S2 wheels, parked on Eve
        across a slope of 3 degrees, brakes on) and wheel-creep-released-rover (WheelCreep Rover, a rover of 14 t on six
        TR-2L wheels, parked on Eve on the side of a hollow, brakes on). A game already there is kept, its saves written
        again. It changes nothing but saves/.
    2   with this mod (../mods-fix.txt): wheel-creep-parked-trike-save-again, the trike saved again with this mod, its
        suspensions set for the mass they carry and the trike at rest, what else this mod wrote into the save taken out
        (run-save-again.py)
    3   the same for the rover: wheel-creep-released-rover-save-again

With --pages (run-all.py gives the pages it plays, each on its install), a step is skipped when none of them loads its
save. Steps 2 and 3 write the settings.cfg of the tests and put the mods of the install fix into GameData: CKAN's by its
command line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub release
otherwise (--from-github: always). With --no-install, they only check that GameData holds ours as its list says. Each
page's setup.py then puts the mods of its own install. It asks before changing anything (--yes: it does not).

Each writes into --out its raw log (<page>-save-again.txt), the KSP.log of its session (.log.gz), the Markdown of its
extraction (.md) and the save it made (.sfs.zip), and stops when the validation of that save fails: the rover not at
rest, missing, a suspension whose setting changed. Python 3 alone, and CKAN.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import wheelcreep  # noqa: E402

if __name__ == "__main__":
    wheelcreep.construction.setup_main(wheelcreep, __doc__.splitlines()[0], HERE)
