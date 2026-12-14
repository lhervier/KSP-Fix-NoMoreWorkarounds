"""Sets up the install of KSPDIR for every page of "Checking the scatter" and its scripted non-regression tests: the
sandbox game and the saves made by hand.

    python setup.py

One step, KSP closed: the game scatter, its persistent.sfs from scatter-loading-kerbin, and the saves made by hand (no
script makes them): scatter-loading-kerbin and scatter-loading-mun (the loading page), scatter-driving-kerbin (the
driving page), scatter-flight (the flight page), scatter-the-scatter-holders (The scatter holders),
scatter-a-cactus-across-a-move (A cactus across a move of the world); and the game
scatter-kopernicus, played under Kopernicus and under Parallax Continued, with scatter-scatter-with-colliders
(Scatter with colliders), its persistent.sfs from it, scatter-parallax-rocks (the page of a rock of Parallax),
rock-flips-mun-bob and rock-flips-nmw (the limit: a rock of Parallax that comes and goes), and the copies of the saves
of the loading and driving pages played under BurstPQS, scatter-burst-pqs-loading-kerbin and -mun, and
scatter-burst-pqs-driving-kerbin (the page under BurstPQS). A
game already there is kept, its saves written again. It changes nothing but saves/, and installs no mod: each page's
setup.py puts the mods of its install. It asks before changing anything (--yes: it does not). Python 3 alone.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import scatter  # noqa: E402
from scatter import ksptest  # noqa: E402


def main():
    parser = ksptest.setup_arguments(__doc__.splitlines()[0])
    parser.add_argument("--out", default="setup-results", help="unused: no step here plays")
    parser.add_argument("--port", type=int, default=ksptest.PORT, help="unused: no step here plays")
    options = parser.parse_args()
    ksp = ksptest.ksp_folder()
    ksptest.confirm(ksp, ["the game %s and its saves" % ", ".join(scatter.PROVIDED)], options.yes)
    if ksptest.ksp_running():
        raise SystemExit("quit KSP first")
    ksptest.say("--- step 1: the game and the saves no script makes")
    scatter.GROUP.put_games(ksp)
    ksptest.say("done")


if __name__ == "__main__":
    main()
