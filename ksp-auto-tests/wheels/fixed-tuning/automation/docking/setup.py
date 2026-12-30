"""Sets up the install of KSPDIR for "Checking the culprit: a rover docking to a base standing on girders", KSP closed.

    python setup.py --install stock         without this mod
    python setup.py --install fix           with this mod as installed

It writes the settings.cfg of the tests, and puts into GameData the mods of ../mods-<install>.txt: CKAN's by its command
line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub release otherwise
(--from-github: always). With --no-install, it only checks that GameData holds ours as the list says. It asks before
changing anything (--yes: it does not).

The game fixed-tuning must hold what the install loads: _setup/setup.py puts it there (steps 1 and 4). Python 3 alone,
and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import fixedtuning  # noqa: E402

if __name__ == "__main__":
    fixedtuning.setup_page(__doc__.splitlines()[0], fixedtuning.DOCK)
