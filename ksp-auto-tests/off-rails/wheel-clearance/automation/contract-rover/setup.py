"""Sets up the install of KSPDIR for "Checking a contract's rover with ReStock", KSP closed.

    python setup.py --install restock-stock       ReStock, without this mod
    python setup.py --install restock-fix         ReStock, with this mod as installed

It writes the settings.cfg of the tests, and puts into GameData the mods of ../mods-<install>.txt: CKAN's by its command
line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub release otherwise
(--from-github: always); with this mod, it sets logLevel = Debug in its WheelClearance node. With --no-install, it only
checks that GameData holds ours as the list says. It asks before changing anything (--yes: it does not).

The game wheel-clearance must hold the saves: _setup/setup.py puts them there. Python 3 alone, and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import wheelclearance  # noqa: E402

if __name__ == "__main__":
    wheelclearance.setup_page(__doc__.splitlines()[0], wheelclearance.ROVER)
