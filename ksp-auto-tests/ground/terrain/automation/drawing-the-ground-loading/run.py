"""Plays "Deferred: drawing the ground", loading the same save: the protocol of "Checking the ground: loading the same
save" on the four stock worlds, Deferred installed.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install deferred-stock --log loads-deferred-stock.log.gz > loads-deferred-stock.txt

It loads terrain-drawing-the-ground-kerbin, -mun, -minmus and -gilly, the saves of the loading page under other
names, six times each. It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is
given. For each load it does what a player does: load the save, wait until the craft lies still, watch the live line
of both instruments, KSP Diag - Landed Vessel and KSP Diag - Terrain Height, until their digits stop moving, then
record in both. It never saves the game.

Its output is the raw log of ksptest.py: one section per load, "<series> load <n>", one JSON entry per reading.
extract.py reads it with the KSP.log of the session (--log), which tells where KSP moved the craft itself, and that
Deferred was loaded.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402


def main():
    parser = terrain.GROUP.run_arguments(__doc__.splitlines()[0], terrain.DRAWN_LOADING)
    parser.add_argument("--loads", type=int, default=6, help="how many loads of each save")
    parser.add_argument("--save", nargs="+", help="other saves to load, without .sfs")
    options = parser.parse_args()
    terrain.play_loads(options, options.save or terrain.SAVES[terrain.DRAWN_LOADING][options.install])


if __name__ == "__main__":
    main()
