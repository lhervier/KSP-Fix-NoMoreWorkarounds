"""Sets up the install of KSPDIR for "A cactus across a move of the world", KSP closed.

    python setup.py --install stock         without this mod
    python setup.py --install fix           with this mod as installed

It writes the settings.cfg of the tests, the scatter at full density (PLANET_SCATTER_FACTOR = 1: at the density of
the tests, half of it, the cactus of the save does not grow), and puts into GameData the mods of the install,
../mods-<install>.txt: CKAN's by its command line, ours built from their clone when it lies next to the clone of this
mod, taken from their GitHub release otherwise (--from-github: always). With --no-install, it only checks that GameData holds ours as the list
says. It asks before changing anything (--yes: it does not).

The game scatter must hold the save the page loads, scatter-a-cactus-across-a-move: _setup/setup.py puts it there.
Python 3 alone, and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import scatter  # noqa: E402

if __name__ == "__main__":
    scatter.setup_page_with_scatter_factor(__doc__.splitlines()[0], scatter.CACTUS, scatter.CACTUS_SCATTER_FACTOR)
