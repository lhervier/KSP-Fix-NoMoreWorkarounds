"""Sets up the install of KSPDIR for "Checking the culprit: a trike parked across a slope", KSP closed.

    python setup.py --install stock         without this mod
    python setup.py --install fix           with this mod as installed
    python setup.py --install fix-off       with this mod, this fix turned off

It writes the settings.cfg of the tests and puts into GameData the mods of ../mods-<install>.txt (fix-off: those of
fix): CKAN's by its command line, ours built from their clone when it lies next to the clone of this mod, taken from
their GitHub release otherwise (--from-github: always). With this mod, it sets logLevel = Debug in its WheelCreep
node; on fix-off, enabled = false too. With --no-install, it only checks that GameData holds ours as the list says.
It asks before changing anything (--yes: it does not).

The game wheel-creep must hold the save the install loads: _setup/setup.py makes it there. Python 3 alone, and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import wheelcreep  # noqa: E402

if __name__ == "__main__":
    wheelcreep.setup_page(__doc__.splitlines()[0], wheelcreep.TRIKE)
