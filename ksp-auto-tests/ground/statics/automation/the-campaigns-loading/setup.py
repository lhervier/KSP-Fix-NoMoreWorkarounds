"""Sets up the install of KSPDIR for "BurstPQS: the campaigns, the statics" (loading the same save), KSP closed.

    python setup.py --install burstpqs-stock     Kerbin and the runway of the KSC, BurstPQS installed, without this mod
    python setup.py --install burstpqs-fix       the same, with this mod as installed
    python setup.py --install burstpqs-kk-stock  the Mun and a runway placed by Kerbal Konstructs, BurstPQS installed, without this mod
    python setup.py --install burstpqs-kk-fix    the same, with this mod as installed

It writes the settings.cfg of the tests, and puts into GameData the mods of ../mods-<install>.txt: CKAN's by its
command line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub
release otherwise (--from-github: always); on burstpqs-kk-stock and burstpqs-kk-fix it also merges the files of the
statics Kerbal Konstructs places on the Mun into GameData, the runway among them. With --no-install, it only checks
that GameData holds ours as the list says. It asks before changing anything (--yes: it does not).

The game statics must hold the saves the page loads, statics-the-campaigns-loading-kerbin and -mun: _setup/setup.py
puts them there. Python 3 alone, and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402

if __name__ == "__main__":
    statics.GROUP.setup_page(__doc__.splitlines()[0], statics.CAMPAIGNS_LOADING)
