"""Sets up the install of KSPDIR for "Checking the statics: loading the same save", KSP closed.

    python setup.py --install stock         Kerbin and the runway of the KSC, without this mod
    python setup.py --install fix           the same, with this mod as installed
    python setup.py --install kk-stock      the Mun and a runway placed by Kerbal Konstructs, without this mod
    python setup.py --install kk-fix        the same, with this mod as installed

It writes the settings.cfg of the tests, and puts into GameData the mods of ../mods-<install>.txt: CKAN's by its
command line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub release
otherwise (--from-github: always); on kk-stock and kk-fix it also merges the two files of the runway into GameData.
With --no-install, it only checks that GameData holds ours as the list says. It asks before changing anything (--yes:
it does not).

The game statics must hold the saves the page loads: _setup/setup.py puts them there. Python 3 alone, and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402

if __name__ == "__main__":
    statics.GROUP.setup_page(__doc__.splitlines()[0], "loading")
