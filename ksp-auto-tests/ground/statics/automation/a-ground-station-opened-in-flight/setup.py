"""Sets up the install of KSPDIR for "Kerbal Konstructs: a ground station opened in flight", KSP closed.

    python setup.py --install kk-career-stock   Kerbal Konstructs, without this mod
    python setup.py --install kk-career-fix     the same, with this mod as installed, its Statics fix at logLevel = Debug

It writes the settings.cfg of the tests, puts into GameData the mods of the install, ../mods-<install>.txt: CKAN's
by its command line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub
release otherwise (--from-github: always), and merges into GameData the two files of the ground station of Kerbal
Konstructs, a water tower 31 m east of the launchpad. With --no-install, it only checks that GameData holds ours as
the list says. With this mod, it then sets logLevel = Debug in the Statics node of its settings.cfg, every other node
left as it is (with --no-install too): the page reads the lines the Statics fix writes at that level. Last, it writes
anew the persistent.sfs of the career game statics-kk-career from the save of the page, and the save itself: a run
spends funds to open the station. It asks before changing anything (--yes: it does not).

The game statics-kk-career must be there: _setup/setup.py makes it. Python 3 alone, and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402

if __name__ == "__main__":
    statics.setup_kk_career_page(__doc__.splitlines()[0], statics.GROUND_STATION_OPENED)
