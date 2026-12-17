"""Sets up the install of KSPDIR for "Checking other screen sizes and interface scales: 1280 x 720, the time display
alone at 150 %", KSP closed.

    python setup.py --install stock         without this mod
    python setup.py --install fix           with this mod as installed

It writes the settings.cfg of the tests, the next alarm hidden (ALARM_ROW_DISPLAYED_FLIGHT = False), the window and
the scales of 1280 x 720, the time display alone at 150 % (UI_SCALE_TIME = 1.5), and puts into GameData the mods of
../mods-<install>.txt: CKAN's by its command line, ours built from their clone when it lies next to the clone of this
mod, taken from their GitHub release otherwise (--from-github: always). With this mod, it sets logLevel = Debug in its
ConstructionToolbar node, for KSP.log to tell each drawer filtered and each move of the construction mode. With
--no-install, it only checks that GameData holds ours as the list says. It asks before changing anything (--yes: it
does not).

The game construction-toolbar must hold construction-toolbar-tools-save-again: _setup/setup.py makes it there. Python
3 alone, and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import constructiontoolbar  # noqa: E402


if __name__ == "__main__":
    constructiontoolbar.setup_page(__doc__.splitlines()[0], "time-150")
