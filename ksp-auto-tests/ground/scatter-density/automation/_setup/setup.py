"""Sets up the install of KSPDIR for every page of "Checking the scatter density": the sandbox game and the save made by
hand.

    python setup.py

One step, KSP closed: the game scatter-density, its persistent.sfs from scatter-density-back-from-a-beach, and that
save (no script makes it). A game already there is kept, its save written again. It changes nothing but saves/, and
installs no mod: each page's setup.py puts the mods of its install. It asks before changing anything (--yes: it does
not). Python 3 alone.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import scatterdensity  # noqa: E402
from scatterdensity import ksptest  # noqa: E402


def main():
    parser = ksptest.setup_arguments(__doc__.splitlines()[0])
    parser.add_argument("--out", default="setup-results", help="unused: no step here plays")
    parser.add_argument("--port", type=int, default=ksptest.PORT, help="unused: no step here plays")
    options = parser.parse_args()
    ksp = ksptest.ksp_folder()
    ksptest.confirm(ksp, ["the game %s and its save" % ", ".join(scatterdensity.PROVIDED)], options.yes)
    if ksptest.ksp_running():
        raise SystemExit("quit KSP first")
    ksptest.say("--- step 1: the game and the save no script makes")
    scatterdensity.GROUP.put_games(ksp)
    ksptest.say("done")


if __name__ == "__main__":
    main()
