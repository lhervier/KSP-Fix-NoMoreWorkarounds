"""Sets up the install of KSPDIR for "A static turning with its body", KSP closed.

    python setup.py --install stock       the stock system, without this mod
    python setup.py --install fix         the stock system, with this mod as installed, its Statics fix at logLevel = Debug
    python setup.py --install rss-stock   Real Solar System, without this mod
    python setup.py --install rss-fix     Real Solar System, with this mod, its Statics fix at logLevel = Debug
    python setup.py --install opm-stock   Outer Planets Mod, without this mod
    python setup.py --install opm-fix     Outer Planets Mod, with this mod, its Statics fix at logLevel = Debug

It writes the settings.cfg of the tests, and puts into GameData the mods of the install, ../mods-<install>.txt: CKAN's
by its command line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub
release otherwise (--from-github: always). With --no-install, it only checks that GameData holds ours as the list says.
It writes the persistent.sfs of the game of the install (statics, statics-rss or statics-opm) anew, as _setup made it:
the rover launched takes its crew from the game. With this mod, it then sets logLevel = Debug in the Statics node of
its settings.cfg, every other node left as it is (with --no-install too): the page reads the lines the Statics fix
writes at that level. It asks before changing anything (--yes: it does not).

The game must hold the rover the page launches, Diag2-Rover in Ships/VAB: _setup/setup.py puts it there. Python 3
alone, and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402

if __name__ == "__main__":
    statics.setup_page_with_statics_debug(__doc__.splitlines()[0], statics.TURNING)
