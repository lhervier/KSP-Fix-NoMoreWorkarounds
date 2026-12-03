"""Sets up the install of KSPDIR for "Checking parts lying alone: a wheel dropped in EVA construction", KSP closed.

    python setup.py --install stock
    python setup.py --install fix

--install names the install: stock, without this mod; fix, this mod as installed. It writes the settings.cfg of the
tests, and puts into GameData the mods of ../mods-stock.txt or ../mods-fix.txt: CKAN's by its command line, ours
built from their clone when it lies next to the clone of this mod, taken from their GitHub release otherwise
(--from-github: always). With --no-install, it only checks that GameData holds ours as the list says. It asks before
changing anything (--yes: it does not).

The game lone-parts must hold the save the page loads: _setup/setup.py makes it. Python 3 alone, and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import loneparts  # noqa: E402

if __name__ == "__main__":
    loneparts.setup_page(__doc__.splitlines()[0], "wheel-drop")
