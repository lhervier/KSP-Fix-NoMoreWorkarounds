"""Sets up the install of KSPDIR for "Checking the culprit: launching from a launch pad of Making History", KSP closed.

    python setup.py --install stock         without this mod
    python setup.py --install fix           with this mod as installed

It writes the settings.cfg of the tests, and puts into GameData the mods of the install, ../mods-<install>.txt: CKAN's
by its command line, ours built from their clone when it lies next to the clone of this mod, taken from their
GitHub release otherwise (--from-github: always). With --no-install, it only checks that GameData holds ours as the
list says. It writes the persistent.sfs of the game statics anew, as _setup made it: the capsule launched takes its
crew from the game. It asks before changing anything (--yes: it does not).

The install must have the Making History expansion (GameData/SquadExpansion), whose Desert Launch Site the page
launches from; the game must hold the capsule, Capsule in Ships/VAB: _setup/setup.py puts it there. Python 3 alone,
and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402

if __name__ == "__main__":
    statics.GROUP.setup_page(__doc__.splitlines()[0], "launch-pad")
