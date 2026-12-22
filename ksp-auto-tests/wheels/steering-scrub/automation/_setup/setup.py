"""Sets up the install of KSPDIR for every page of Steering Scrub: the sandbox game, the saves made without this mod,
and the saves a script makes again with this mod, validated.

    python setup.py                     every step, one after the other
    python setup.py --step 2            one step only

The steps, KSP closed at the start of each (a step that plays starts KSP from KSPDIR and quits it at its end):

    1   the game steering-scrub, its persistent.sfs from steering-scrub-rover, and the saves made without this mod (no
        script makes them), both at rest on the Mun, brakes on: steering-scrub-rover (a rover of 0.6 t on four S2
        wheels) and steering-scrub-crane (a crane of 19 t on six TR-2L wheels, three fuel tanks hanging under its arch).
        A game already there is kept, its saves written again. It changes nothing but saves/.
    2   with this mod (../mods-fix.txt): steering-scrub-rover-save-again, its craft saved again once at rest with this
        mod, what this mod wrote into the save taken out (run-save-again.py)
    3   the same for steering-scrub-crane-save-again

With --pages (run-all.py gives the pages it plays, each on its install), a step is skipped when none of them loads its
save. Steps 2 and 3 write the settings.cfg of the tests and put the mods of the install fix into GameData: CKAN's by its
line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub release otherwise
(--from-github: always). With --no-install, it only checks that GameData holds ours as its list says. Each page's
setup.py then puts the mods of its own install. It asks before changing anything (--yes: it does not).

Steps 2 and 3 write into --out their raw log (<scene>-save-again.txt), the KSP.log of their session (.log.gz), the
Markdown of their extraction (.md) and the save they made (.sfs.zip), and stop when the validation of that save fails: a
craft not at rest or missing, a suspension whose setting changed. Python 3 alone, and CKAN.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import steeringscrub  # noqa: E402

if __name__ == "__main__":
    steeringscrub.construction.setup_main(steeringscrub, __doc__.splitlines()[0], HERE)
