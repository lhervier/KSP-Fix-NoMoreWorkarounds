"""Sets up the install of KSPDIR for every page of "Checking Construction Panel Hover": the sandbox game, the save made
on stock, and the save a script makes again with this mod, validated.

    python setup.py                     every step, one after the other
    python setup.py --step 2            one step only

The steps, KSP closed at the start of each (a step that plays starts KSP from KSPDIR and quits it at its end):

    1   the game construction-panel-hover, its persistent.sfs from construction-panel-hover-over-the-window, and that
        save, made on stock (no script makes it). A game already there is kept, its save written again. It changes
        nothing but saves/.
    2   with this mod (../mods-fix.txt): construction-panel-hover-over-the-window-save-again, Rover A, Bill and
        Jebediah saved again once at rest with this mod, what this mod wrote into the save taken out (run-save-again.py)

With --pages (run-all.py gives the pages it plays, each on its install), step 2 is skipped when none of them loads its
save. Step 2 writes the settings.cfg of the tests and puts the mods of its install into GameData: CKAN's by its command
line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub release
otherwise (--from-github: always). With --no-install, it only checks that GameData holds ours as its list says. Each
page's setup.py then puts the mods of its own install. It asks before changing anything (--yes: it does not).

Step 2 writes into --out its raw log (<page>-save-again.txt), the KSP.log of its session (.log.gz), the Markdown of its
extraction (.md) and the save it made (.sfs.zip), and stops when the validation of that save fails: a craft not at
rest, a part missing from Rover A, or Bill no longer standing idle. The save it makes differs from the one published
by a fraction of a millimetre: where a craft comes to rest varies a little from one load to the next. Python 3 alone,
and CKAN.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import constructionpanelhover  # noqa: E402

if __name__ == "__main__":
    constructionpanelhover.construction.setup_main(constructionpanelhover, __doc__.splitlines()[0], HERE)
