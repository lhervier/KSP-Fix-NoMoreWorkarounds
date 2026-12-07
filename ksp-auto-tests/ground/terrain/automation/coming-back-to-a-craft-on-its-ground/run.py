"""Plays "Parallax: coming back to a craft on its ground": the protocol of "Checking the culprit: coming back to a craft
left parked" in the tundra of Kerbin, Parallax Continued installed, in one single flight.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install parallax-stock --log trips-parallax-stock.log.gz > trips-parallax-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It loads
terrain-coming-back-to-a-craft-on-its-ground, the two craft of the approach page at 72 degrees north, once and never
changes scene; it turns on the cheat Infinite Electricity first, for the rover. The rover drives south-east, where
Parallax grows nothing a rover can hit, and back, at 15 m/s at most, the last 80 m home at 5 m/s, and each round trip
records in both instruments, KSP Diag - Landed Vessel and KSP Diag - Terrain Height, at the five lines of the
protocol. It never saves the game.

Its output is the raw log of ksptest.py: one section per line, "trip <n> line <k>", one JSON entry per reading.
extract.py reads it with the KSP.log of the session (--log), which also tells that Parallax was loaded.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402


def main():
    parser = terrain.GROUP.run_arguments(__doc__.splitlines()[0], terrain.COMING_BACK)
    parser.add_argument("--trips", type=int, default=6, help="how many round trips")
    options = parser.parse_args()
    terrain.play_trips(options, terrain.SAVES[terrain.COMING_BACK][options.install][0], heading=135.0, speed=15,
                       slow_from=80, home_speed=5)


if __name__ == "__main__":
    main()
