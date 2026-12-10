"""Sets up the install of KSPDIR for "BurstPQS: the campaigns, the statics" (time warp, in flight), KSP closed.

    python setup.py --install burstpqs-kk-stock  BurstPQS and Kerbal Konstructs installed, without this mod
    python setup.py --install burstpqs-kk-fix    the same, with this mod as installed, its Statics fix at logLevel = Debug

It writes the settings.cfg of the tests, and puts into GameData the mods of ../mods-<install>.txt: CKAN's by its
command line, ours built from their clone when it lies next to the clone of this mod, taken from their GitHub
release otherwise (--from-github: always); it also merges the files of the statics Kerbal Konstructs places on the
Mun into GameData, the launch pad of this protocol among them. With --no-install, it only checks that GameData holds
ours as the list says. With this mod, it then sets logLevel = Debug in the Statics node of its settings.cfg, every
other node left as it is (with --no-install too): the claims of the page read the lines the Statics fix writes at
that level. It asks before changing anything (--yes: it does not).

It writes the persistent.sfs of the game statics anew, as _setup made it: the rover launched takes its crew from the
game. The game must hold the save the page loads, statics-the-campaigns-time-warp-mun, and the rover it launches,
Diag2-Rover in Ships/VAB: _setup/setup.py puts them there. Python 3 alone, and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402

if __name__ == "__main__":
    statics.setup_page_with_statics_debug(__doc__.splitlines()[0], statics.CAMPAIGNS_TIME_WARP)
