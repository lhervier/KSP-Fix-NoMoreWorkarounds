"""Sets up the install of KSPDIR for every page of "Checking Construction Drift": the sandbox game, the saves made by
hand, and the saves a script makes again with this mod, validated.

    python setup.py                     every step, one after the other
    python setup.py --step 2            one step only

The steps, KSP closed at the start of each (a step that plays starts KSP from KSPDIR and quits it at its end):

    1   the game construction-drift, its persistent.sfs from construction-drift-translate, and the saves made by hand
        on stock (no script makes them): construction-drift-translate, and construction-drift-attach and
        construction-drift-rotate, copies of it. A game already there is kept, its saves written again. It changes
        nothing but saves/.
    2   with this mod (../mods-fix.txt): construction-drift-translate-save-again, the arm and Bill saved again once at
        rest with this mod, what this mod wrote into the save taken out (run-save-again.py)
    3   the same for the page attach: construction-drift-attach-save-again
    4   the same for the page rotate: construction-drift-rotate-save-again

With --pages (run-all.py gives the pages it plays, each on its install), a step is skipped when none of them loads its
save. Steps 2 to 4 write the settings.cfg of the tests and put the mods of its install into GameData: CKAN's by its
command line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub release
otherwise (--from-github: always). With --no-install, it only checks that GameData holds ours as its list says. Each
page's setup.py then puts the mods of its own install. It asks before changing anything (--yes: it does not).

Steps 2 to 4 write into --out their raw log (<page>-save-again.txt), the KSP.log of its session (.log.gz), the
Markdown of its extraction (.md) and the save it made (.sfs.zip), and stop when the validation of that save fails: a
craft not at rest, or the TD-12 off its node. The save it makes differs from the one published by a fraction of a
millimetre: where a craft comes to rest varies a little from one load to the next. Python 3 alone, and CKAN.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import constructiondrift  # noqa: E402

if __name__ == "__main__":
    constructiondrift.construction.setup_main(constructiondrift, __doc__.splitlines()[0], HERE)
