"""Sets up the install of KSPDIR for "Real Solar System: a CommNet ground station", KSP closed.

    python setup.py --install rss-stock     Real Solar System, without this mod
    python setup.py --install rss-fix       the same, with this mod as installed, its Statics fix at logLevel = Debug

It writes the settings.cfg of the tests, and puts into GameData the mods of the install, ../mods-<install>.txt: CKAN's
by its command line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub
release otherwise (--from-github: always). With --no-install, it only checks that GameData holds ours as the list says.
With this mod, it then sets logLevel = Debug in the Statics node of its settings.cfg, every other node left as it is
(with --no-install too): the page reads the lines the Statics fix writes at that level. It asks before changing
anything (--yes: it does not).

The game statics-rss must hold the save the page loads, statics-a-commnet-ground-station-earth: _setup/setup.py puts it
there. Python 3 alone, and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402

if __name__ == "__main__":
    statics.setup_page_with_statics_debug(__doc__.splitlines()[0], statics.COMMNET_STATION)
