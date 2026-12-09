"""Sets up the install of KSPDIR for "Scene changes", KSP closed.

    python setup.py --install career-stock        on Kerbin, without this mod
    python setup.py --install career-fix          on Kerbin, with this mod as installed, its Statics fix at logLevel = Debug
    python setup.py --install rss-career-stock    on Earth in Real Solar System, without this mod
    python setup.py --install rss-career-fix      on Earth, with this mod, its Statics fix at logLevel = Debug

It writes the settings.cfg of the tests, and puts into GameData the mods of the install, ../mods-<install>.txt (those
of stock and fix, or of rss-stock and rss-fix): CKAN's by its command line, ours built from their clone when it lies
next to the clone of this mod, taken from their GitHub release otherwise (--from-github: always). With --no-install,
it only checks that GameData holds ours as the list says. With this mod, it then sets logLevel = Debug in the Statics
node of its settings.cfg, every other node left as it is (with --no-install too): the page reads the lines the Statics
fix writes at that level. Then it writes the persistent.sfs of the career game of the install (statics-career, or
statics-rss-career on Earth) anew from career-with-the-parts, and puts its craft again: a run launches and recovers
craft, leaves a rover around the other body and a quicksave. It asks before changing GameData (--yes: it does not).

The game must be there: _setup/setup.py makes it. Python 3 alone, and CKAN.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import statics  # noqa: E402

if __name__ == "__main__":
    statics.setup_career_page(__doc__.splitlines()[0], statics.SCENE_CHANGES)
