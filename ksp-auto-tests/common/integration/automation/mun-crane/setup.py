"""Sets up the install of KSPDIR for "Integration: a crane on the Mun", KSP closed.

    python setup.py --install fix           with this mod as installed

An integration test plays this mod whole on a player's vessels: with this mod only. It writes the settings.cfg of the
tests, and puts into GameData the mods of ../mods-fix.txt: CKAN's by its command line, ours built from their clone when
it lies next to the clone of this mod, taken from their GitHub release otherwise (--from-github: always). With
--no-install, it only checks that GameData holds ours as the list says. It asks before changing anything (--yes: it
does not).

The game integration must hold integration-mun-crane: _setup/setup.py puts it there. Python 3 alone, and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import integration  # noqa: E402

if __name__ == "__main__":
    integration.setup_page(__doc__.splitlines()[0], integration.MUN_CRANE)
