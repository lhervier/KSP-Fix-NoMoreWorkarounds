"""Sets up the install of KSPDIR for every page of End-Stop Slide: the sandbox game, the saves made without this mod,
and the saves a script makes again with this mod, validated.

    python setup.py                     every step, one after the other
    python setup.py --step 2            one step only

The steps, KSP closed at the start of each (a step that plays starts KSP from KSPDIR and quits it at its end):

    1   the game end-stop-slide, its persistent.sfs from end-stop-slide-rover, and the saves made without this mod (no
        script makes them): end-stop-slide-rover (a rover of 2.4 t on four TR-2L wheels at rest on flat ground near the
        space centre), end-stop-slide-rover-slope (the same, braked on a slope of about 20 degrees west of it), both on
        the springs the game gives them, and end-stop-slide-lander (a lander on four LT-1 legs hanging from three launch
        clamps on the runway, its springs at their softest). A game already there is kept, its saves written again. It
        changes nothing but saves/.
    2   with this mod (../mods-fix.txt): end-stop-slide-rover-save-again, its craft saved again once at rest with this
        mod, what this mod wrote into the save taken out (run-save-again.py)
    3   the same for end-stop-slide-rover-slope-save-again
    4   the same for end-stop-slide-lander-save-again

With --pages (run-all.py gives the pages it plays, each on its install), a step is skipped when none of them loads its
save. Steps 2 to 4 write the settings.cfg of the tests and put the mods of the install fix into GameData: CKAN's by its
line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub release otherwise
(--from-github: always). With --no-install, it only checks that GameData holds ours as its list says. Each page's
setup.py then puts the mods of its own install. It asks before changing anything (--yes: it does not).

Steps 2 to 4 write into --out their raw log (<scene>-save-again.txt), the KSP.log of their session (.log.gz), the
Markdown of their extraction (.md) and the save they made (.sfs.zip), and stop when the validation of that save fails: a
craft not at rest or missing, a suspension whose setting changed. Python 3 alone, and CKAN.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import endstopslide  # noqa: E402

if __name__ == "__main__":
    endstopslide.construction.setup_main(endstopslide, __doc__.splitlines()[0], HERE)
