"""Sets up the install of KSPDIR for "Checking the culprit: a heavy rover on Eve", KSP closed.

    python setup.py --install stock         without this mod: the heavy rover
    python setup.py --install fix           with this mod as installed: the heavy rover
    python setup.py --install parallax-stock    without this mod, with Parallax and KSP-Mod-Bulldozer: the bulldozer
    python setup.py --install parallax-fix      the same with this mod as installed

It writes the settings.cfg of the tests, and puts into GameData the mods of ../mods-<install>.txt: CKAN's by its command
line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub release otherwise
(--from-github: always). With this mod, it sets logLevel = Debug in its DamperBounce node, for KSP.log to tell each
damper it bounds. With --no-install, it only checks that GameData holds ours as the list says. It asks before changing
anything (--yes: it does not).

The game damper-bounce must hold the saves the install loads: _setup/setup.py makes them there. Python 3 alone, and
CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import damperbounce  # noqa: E402

if __name__ == "__main__":
    damperbounce.setup_page(__doc__.splitlines()[0], damperbounce.HEAVY)
