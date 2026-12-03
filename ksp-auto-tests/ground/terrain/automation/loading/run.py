"""Plays the protocol of "Checking the ground: loading the same save": a craft landed on bare ground, saved once, the
same save loaded again and again, on each world of the install.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log loads-stock.log.gz > loads-stock.txt

--install names the install KSP runs, and so the game and the saves loaded: terrain-loading-kerbin, -mun, -minmus
and -gilly on stock and fix; terrain-loading-moon and -earth on rss-stock and rss-fix. It starts KSP from KSPDIR when
none answers, and quits it at the end unless --keep-running is given.

For each load it does what a player does: load the save, wait until the craft lies still, watch the live line of
both instruments until their digits stop moving, then record in both: KSP Diag - Landed Vessel (On rails, where the
save puts the craft; Settled, where it comes to rest; Moved, the difference) and KSP Diag - Terrain Height (the
collision surface under the craft, and the height KSP computes for that spot). It never saves the game.

Its output is the raw log of ksptest.py: one section per load, "<series> load <n>", one JSON entry per reading.
extract.py reads it with the KSP.log of the session (--log), which tells where KSP moved the craft itself.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402


def main():
    parser = terrain.GROUP.run_arguments(__doc__.splitlines()[0], "loading")
    parser.add_argument("--loads", type=int, default=6, help="how many loads of each save")
    parser.add_argument("--save", nargs="+", help="other saves to load, without .sfs")
    options = parser.parse_args()
    terrain.play_loads(options, options.save or terrain.SAVES["loading"][options.install])


if __name__ == "__main__":
    main()
