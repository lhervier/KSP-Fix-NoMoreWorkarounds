"""Sets up the install of KSPDIR for "Checking the coordinate space button", KSP closed.

    python setup.py --install stock         without this mod
    python setup.py --install fix           with this mod as installed

It writes the settings.cfg of the tests, VAB_USE_ANGLE_SNAP = True among them (the default: parts move and turn by
steps), and puts into GameData the mods of ../mods-<install>.txt: CKAN's by its command line, ours built from their
clone when it lies next to the clone of this mod, taken from their GitHub release otherwise (--from-github: always).
With this mod, it sets logLevel = Debug in its ConstructionButtons node, for KSP.log to tell each time it sets a
button. With --no-install, it only checks that GameData holds ours as the list says. It asks before changing anything
(--yes: it does not).

The game construction-buttons must hold construction-buttons-snap-button-save-again: _setup/setup.py makes it there.
Python 3 alone, and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructionbuttons  # noqa: E402

if __name__ == "__main__":
    constructionbuttons.setup_page(__doc__.splitlines()[0], constructionbuttons.COORD_PAGE)
