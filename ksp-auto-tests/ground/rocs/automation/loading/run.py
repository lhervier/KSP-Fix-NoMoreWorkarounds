"""Plays the protocol of "Checking the ROCs: loading the same save": Jebediah Kerman standing on a Mun stone, the same
save loaded again and again.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log loads-stock.log.gz > loads-stock.txt

--install names the install KSP runs: stock or fix, both loading rocs-loading-save-again from the game rocs. It starts
KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given.

For each load it does what a player does: load the save, wait until the kerbal and the pod lie still, watch the live
line of both instruments until their digits stop moving, then record in both: KSP Diag - Landed Vessel (On rails,
where the save puts the kerbal; Settled, where it comes to rest on the stone; Moved, the difference) and KSP Diag -
Terrain Height (the collision surface under the kerbal, and the height KSP computes for that spot). It never saves the
game.

Its output is the raw log of ksptest.py: one section per load, "mun load <n>", one JSON entry per reading. extract.py
reads it with the KSP.log of the session (--log), which tells where KSP moved the kerbal itself.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import rocs  # noqa: E402


def main():
    parser = rocs.GROUP.run_arguments(__doc__.splitlines()[0], rocs.LOADING)
    parser.add_argument("--loads", type=int, default=rocs.LOADING_LOADS, help="how many loads of the save")
    options = parser.parse_args()
    save, = rocs.SAVES[rocs.LOADING][options.install]
    rocs.play_loads(options, save)


if __name__ == "__main__":
    main()
