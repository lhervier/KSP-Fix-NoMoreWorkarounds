"""Sets up the install of KSPDIR for "BurstPQS: the bodies it leaves to stock", KSP closed.

    python setup.py --install burstpqs-rss-stock  Real Solar System with BurstPQS, without this mod
    python setup.py --install burstpqs-rss-fix    the same, with this mod as installed

It writes the settings.cfg of the tests, and puts into GameData the mods of ../mods-<install>.txt: CKAN's by its
command line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub release
otherwise (--from-github: always). With --no-install, it only checks that GameData holds ours as the list says. It
asks before changing anything (--yes: it does not).

The game terrain-rss must hold the saves the page loads, saved again with this mod by step 3 of
_setup/setup.py. Python 3 alone, and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402

if __name__ == "__main__":
    terrain.GROUP.setup_page(__doc__.splitlines()[0], terrain.LEFT)
