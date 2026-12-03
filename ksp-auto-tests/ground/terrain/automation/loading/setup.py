"""Sets up the install of KSPDIR for "Checking the ground: loading the same save", KSP closed.

    python setup.py --install stock         the four stock worlds, without this mod
    python setup.py --install fix           the same, with this mod as installed
    python setup.py --install rss-stock     the Moon and Earth of Real Solar System, without this mod
    python setup.py --install rss-fix       the same, with this mod as installed

It writes the settings.cfg of the tests, and puts into GameData the mods of ../mods-<install>.txt: CKAN's by its
command line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub release
otherwise (--from-github: always). With --no-install, it only checks that GameData holds ours as the list says. It
asks before changing anything (--yes: it does not).

The game of the install (terrain, or terrain-rss) must hold the saves the page loads: _setup/setup.py puts them
there. Python 3 alone, and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402

if __name__ == "__main__":
    terrain.GROUP.setup_page(__doc__.splitlines()[0], "loading")
