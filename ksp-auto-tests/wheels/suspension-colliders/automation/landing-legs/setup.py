"""Sets up the install of KSPDIR for "Kerbal Planetary Base Systems: landing legs", KSP closed.

    python setup.py --install kpbs-stock    Kerbal Planetary Base Systems, without this mod
    python setup.py --install kpbs-fix      Kerbal Planetary Base Systems, with this mod as installed

It does what the setup.py of lone-wheel does, with the mods of ../mods-<install>.txt, and writes the persistent.sfs of
the game anew: this page launches its two crafts, and loads no save. _setup/setup.py puts them into the game. Python 3
alone, and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import suspensioncolliders  # noqa: E402

if __name__ == "__main__":
    suspensioncolliders.setup_page(__doc__.splitlines()[0], suspensioncolliders.LEGS)
