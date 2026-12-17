"""Sets up the install of KSPDIR for every page of "Checking Construction Ground": the sandbox game, the saves made by
hand, and the saves a script makes again with this mod, validated.

    python setup.py                     every step, one after the other
    python setup.py --step 2            one step only

The steps, KSP closed at the start of each (a step that plays starts KSP from KSPDIR and quits it at its end):

    1   the game construction-ground, its persistent.sfs from construction-ground-move, and the saves made by hand on
        stock (no script makes them): construction-ground-move, and construction-ground-rotate, a copy of it. A game
        already there is kept, its saves written again. It changes nothing but saves/.
    2   with this mod (../mods-fix.txt): construction-ground-move-save-again, the base, Bill and the pod saved again
        once at rest with this mod, what this mod wrote into the save taken out (run-save-again.py)
    3   the same for construction-ground-rotate-save-again

With --pages (run-all.py gives the pages it plays, each on its install), a step is skipped when none of them loads its
save. Steps 2 and 3 write the settings.cfg of the tests and puts the mods of its install into GameData: CKAN's by its command
line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub release
otherwise (--from-github: always). With --no-install, it only checks that GameData holds ours as its list says. Each
page's setup.py then puts the mods of its own install. It asks before changing anything (--yes: it does not).

Steps 2 and 3 write into --out their raw log (<page>-save-again.txt), the KSP.log of their session (.log.gz), the
Markdown of their extraction (.md) and the save they made (.sfs.zip), and stop when the validation of that save fails:
a craft not at rest, or the anchor moved. The save they make differs from the one published by a fraction of a
millimetre: where a craft comes to rest varies a little from one load to the next. Python 3 alone, and CKAN.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import constructionground  # noqa: E402

if __name__ == "__main__":
    constructionground.construction.setup_main(constructionground, __doc__.splitlines()[0], HERE)
