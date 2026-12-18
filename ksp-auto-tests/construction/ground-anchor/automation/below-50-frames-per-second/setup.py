"""Sets up the install of KSPDIR for "Checking the anchor: below 50 frames per second", KSP closed.

    python setup.py --install stock         without this mod
    python setup.py --install fix           with this mod as installed

It writes the settings.cfg of the tests, and puts into GameData the mods of ../mods-<install>.txt: CKAN's by its command
line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub release otherwise
(--from-github: always). With this mod, it sets logLevel = Debug in its GroundAnchor node, for KSP.log to tell each
anchor it freezes as it is unpacked. With --no-install, it only checks that GameData holds ours as the list says. It
asks before changing anything (--yes: it does not).

It also sets FRAMERATE_LIMIT = 30 and SYNC_VBL = 0 in KSP's settings.cfg: KSP then runs at 30 frames per second, which
Unity would not follow with vertical sync on.

The game ground-anchor must hold ground-anchor-below-50-frames-per-second-save-again: _setup/setup.py makes it there.
Python 3 alone, and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import groundanchor  # noqa: E402

if __name__ == "__main__":
    groundanchor.setup_page(__doc__.splitlines()[0], groundanchor.BELOW_50)
