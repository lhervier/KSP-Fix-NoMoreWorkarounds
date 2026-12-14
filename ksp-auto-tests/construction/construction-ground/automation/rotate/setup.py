"""Sets up the install of KSPDIR for "Checking the ground: turning a part into it", KSP closed.

    python setup.py --install stock         without this mod
    python setup.py --install fix           with this mod as installed

It writes the settings.cfg of the tests, and puts into GameData the mods of ../mods-<install>.txt: CKAN's by its
command line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub release
otherwise (--from-github: always). With this mod, it sets logLevel = Debug in its ConstructionGround node, for
KSP.log to tell where the ground stopped the segment. With --no-install, it only checks that GameData holds ours as
the list says. It asks before changing anything (--yes: it does not).

The game construction-ground must hold construction-ground-rotate-save-again: _setup/setup.py makes it there. Python 3
alone, and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionground  # noqa: E402

if __name__ == "__main__":
    constructionground.setup_page(__doc__.splitlines()[0], constructionground.ROTATE)
