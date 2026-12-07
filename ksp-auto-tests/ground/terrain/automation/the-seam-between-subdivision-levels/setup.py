"""Sets up the install of KSPDIR for "The seam between subdivision levels", KSP closed.

    python setup.py --install stock         Kerbin, without this mod
    python setup.py --install fix           Kerbin, with this mod as installed
    python setup.py --install rss-stock     Earth, Real Solar System, without this mod
    python setup.py --install rss-fix       Earth, Real Solar System, with this mod as installed

It writes the settings.cfg of the tests, and puts into GameData the mods of the install's mods.txt in ..: CKAN's by
its command line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub
release otherwise (--from-github: always). With --no-install, it only checks that GameData holds ours as the list
says. It asks before changing anything (--yes: it does not).

The game (terrain, or terrain-rss under Real Solar System) must hold the craft the page launches, Diag3-Rocket, in
Ships/VAB: _setup/setup.py puts it there. Python 3 alone, and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402

if __name__ == "__main__":
    terrain.GROUP.setup_page(__doc__.splitlines()[0], terrain.SEAM)
