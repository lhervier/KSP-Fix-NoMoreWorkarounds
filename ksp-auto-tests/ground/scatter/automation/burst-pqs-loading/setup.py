"""Sets up the install of KSPDIR for "Checking the scatter: under BurstPQS" (loading the same save), KSP closed.

    python setup.py --install burstpqs-stock      with BurstPQS, without this mod
    python setup.py --install burstpqs-fix        the same, with this mod as installed

It writes the settings.cfg of the tests, and puts into GameData the mods of the install, ../mods-<install>.txt: CKAN's
by its command line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub
release otherwise (--from-github: always). With --no-install, it only checks that GameData holds ours as the list says.
It asks before changing anything (--yes: it does not).

The game scatter-kopernicus must hold the saves the page loads, scatter-burst-pqs-loading-kerbin and
scatter-burst-pqs-loading-mun: _setup/setup.py puts them there. Python 3 alone, and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import scatter  # noqa: E402

if __name__ == "__main__":
    scatter.GROUP.setup_page(__doc__.splitlines()[0], scatter.BURSTPQS_LOADING)
