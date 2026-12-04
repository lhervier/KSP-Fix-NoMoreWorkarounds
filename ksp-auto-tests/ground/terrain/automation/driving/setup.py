"""Sets up the install of KSPDIR for "Checking the ground: driving on while the world moves", KSP closed.

    python setup.py --install stock         without this mod
    python setup.py --install fix           with this mod as installed
    python setup.py --install rss-stock     on Earth, Real Solar System without this mod (rss-fix: with it)

It writes the settings.cfg of the tests, and puts into GameData the mods of the install, ../mods-<install>.txt: CKAN's
by its command line, ours built from their clone when it lies next to the clone of this mod, taken from their
GitHub release otherwise (--from-github: always). With --no-install, it only checks that GameData holds ours as the
list says. It asks before changing anything (--yes: it does not).

The game of the install must hold the save the page loads: terrain-driving-kerbin in terrain (stock, fix),
terrain-driving-earth in terrain-rss (rss-stock, rss-fix); _setup/setup.py puts them there. Python 3 alone,
and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402

if __name__ == "__main__":
    terrain.GROUP.setup_page(__doc__.splitlines()[0], "driving")
