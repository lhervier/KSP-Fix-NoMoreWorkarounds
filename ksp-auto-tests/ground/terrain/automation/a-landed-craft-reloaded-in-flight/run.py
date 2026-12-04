"""Plays the protocol of "Kopernicus: a landed craft reloaded in flight": the protocol of "Checking the ground: loading
the same save", under Kopernicus, on the four stock worlds.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install kopernicus-stock --log reloads-kopernicus-stock.log.gz > reloads-kopernicus-stock.txt

--install names the install KSP runs, kopernicus-stock or kopernicus-fix; both load, from the game terrain-kopernicus,
terrain-a-landed-craft-reloaded-in-flight-kerbin, -mun, -minmus and -gilly. It starts KSP from KSPDIR when none
answers, and quits it at the end unless --keep-running is given.

For each load it does what a player does: load the save, wait until the craft lies still, watch the live line of
both instruments until their digits stop moving, then record in both: KSP Diag - Landed Vessel (On rails, where the
save puts the craft; Settled, where it comes to rest; Moved, the difference; Highest, how far above On rails it
went) and KSP Diag - Terrain Height (the collision surface under the craft, and the height KSP computes for that
spot). It never saves the game.

Its output is the raw log of ksptest.py: one section per load, "<series> load <n>", one JSON entry per reading.
extract.py reads it with the KSP.log of the session (--log), which tells where KSP moved the craft itself, which
release of Kopernicus ran, and what this mod did with the terrain of each body.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402


def main():
    parser = terrain.GROUP.run_arguments(__doc__.splitlines()[0], terrain.RELOADED)
    parser.add_argument("--loads", type=int, default=6, help="how many loads of each save")
    parser.add_argument("--save", nargs="+", help="other saves to load, without .sfs")
    options = parser.parse_args()
    terrain.play_loads(options, options.save or terrain.SAVES[terrain.RELOADED][options.install])


if __name__ == "__main__":
    main()
