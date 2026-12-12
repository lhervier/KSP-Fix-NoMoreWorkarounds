"""Sets up the install of KSPDIR for "Kopernicus: scatter with colliders", KSP closed.

    python setup.py --install kopernicus-stock      Kopernicus and its collider patch, without this mod
    python setup.py --install kopernicus-fix        the same, with this mod as installed

It writes the settings.cfg of the tests, and puts into GameData the mods of the install, ../mods-<install>.txt: CKAN's
by its command line (Kopernicus, what it requires and the Stock Scatter Collider Enabler Patch at their latest
version), ours built from their clone when it lies next to the clone of this mod, taken from their GitHub release
otherwise (--from-github: always). With --no-install, it only checks that GameData holds ours as the list says. It asks
before changing anything (--yes: it does not). Then it sets the scatter to full density, PLANET_SCATTER_FACTOR = 1,
where the tests play it at half: the save was made at full density, and the boulder the kerbal stands on grows at no
other.

The game scatter-kopernicus must hold the save the page loads, scatter-scatter-with-colliders: _setup/setup.py puts it
there. Python 3 alone, and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import scatter  # noqa: E402

if __name__ == "__main__":
    scatter.setup_page_with_scatter_factor(__doc__.splitlines()[0], scatter.COLLIDERS, scatter.COLLIDERS_SCATTER_FACTOR)
