"""Sets up the install of KSPDIR for "Parallax: a rock that comes and goes", KSP closed.

    python setup.py --install parallax-colliders-stock    with Parallax Continued, without this mod
    python setup.py --install parallax-colliders-fix      the same, with this mod as installed

It writes the settings.cfg of the tests, and puts into GameData the mods of the install, ../mods-<install>.txt: CKAN's
by its command line (Parallax Continued and what it requires at their latest version), ours built from their clone
when it lies next to the clone of this mod, taken from their GitHub release otherwise (--from-github: always), KSP
Diag - Colliders among them. With --no-install, it only checks that GameData holds ours as the list says. It asks
before changing anything (--yes: it does not).

The game scatter-kopernicus must hold the saves the page loads, rock-flips-mun-bob and rock-flips-nmw: _setup/setup.py
puts them there. Python 3 alone, and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import scatter  # noqa: E402

if __name__ == "__main__":
    scatter.GROUP.setup_page(__doc__.splitlines()[0], scatter.FLIPS)
