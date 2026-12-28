"""Sets up the install of KSPDIR for "Features: a leg put back in EVA construction", KSP closed.

    python setup.py --install fix           with this mod as installed

A Features page checks what this mod adds to the game: it is played with this mod only. It writes the settings.cfg of
the tests, and puts into GameData the mods of ../mods-fix.txt: CKAN's by its command line, ours built from their clone
when it lies next to the clone of this mod, taken from their GitHub release otherwise (--from-github: always). With
--no-install, it only checks that GameData holds ours as the list says. It asks before changing anything (--yes: it
does not).

The game fixed-tuning must hold the saves and the craft of the page: _setup/setup.py puts them. Python 3 alone, and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import automatic  # noqa: E402
import fixedtuning  # noqa: E402

if __name__ == "__main__":
    fixedtuning.setup_page(__doc__.splitlines()[0], automatic.EVA_LEG)
