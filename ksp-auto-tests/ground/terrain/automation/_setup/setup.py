"""Sets up the install of KSPDIR for every page of "Checking the ground" and its non-regression test under Kopernicus:
the three sandbox games, the saves the pages load, made by hand (no script makes them), and the craft the flight
launches, in Ships/VAB of every game.

    python setup.py

    terrain             the four stock worlds; its persistent.sfs from terrain-loading-kerbin
    terrain-kopernicus  the same worlds under Kopernicus; its persistent.sfs from
                        terrain-a-landed-craft-reloaded-in-flight-kerbin
    terrain-rss         the Moon and Earth of Real Solar System; its persistent.sfs from terrain-loading-moon

A game already there is kept, its saves and crafts written again. It changes nothing but saves/: each page's setup.py puts the
mods of its install. It asks before changing anything (--yes: it does not). Python 3 alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402


def main():
    parser = ksptest.setup_arguments(__doc__.splitlines()[0])
    parser.add_argument("--out", help="ignored: no step of this setup plays (run-all.py gives it to every _setup)")
    parser.add_argument("--port", type=int, default=ksptest.PORT, help="ignored, as --out")
    options = parser.parse_args()
    ksp = ksptest.ksp_folder()
    ksptest.confirm(ksp, ["the games %s, and their saves" % ", ".join(terrain.PROVIDED)], options.yes)
    terrain.GROUP.put_games(ksp)
    ksptest.say("done: %s" % ", ".join(terrain.PROVIDED))


if __name__ == "__main__":
    main()
