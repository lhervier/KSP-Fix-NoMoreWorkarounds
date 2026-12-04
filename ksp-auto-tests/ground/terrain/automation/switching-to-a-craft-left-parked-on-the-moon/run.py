"""Plays the protocol of "Real Solar System: switching to a craft left parked, on the Moon": the protocol of "Checking
the culprit: switching to a craft far away", on the Moon of Real Solar System, the capsule too far away to be loaded.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install rss-stock --log switches-rss-stock.log.gz > switches-rss-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. Each round loads
terrain-switching-to-a-craft-left-parked-on-the-moon, which opens on the rover with the capsule as its target, about
3 km away: beyond 2500 m, not loaded. It records in both instruments, KSP Diag - Landed Vessel and KSP Diag - Terrain
Height, three seconds after the scene opens (line 1: nothing to read). Then it switches to the capsule as Switch To
of the map view does, the game opening the flight again on it, waits four seconds and for the digits of both
instruments to stop moving, and records again (line 2). It never saves the game.

Its output is the raw log of ksptest.py: one section per line, "round <n> line <k>", one JSON entry per reading.
extract.py reads it with the KSP.log of the session (--log), which also tells when Real Solar System's ground
workaround ran, and whether it moved a craft.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402


def main():
    parser = terrain.GROUP.run_arguments(__doc__.splitlines()[0], terrain.SWITCHED)
    parser.add_argument("--rounds", type=int, default=6, help="how many rounds")
    options = parser.parse_args()
    terrain.play_switches(options, terrain.SAVES[terrain.SWITCHED][options.install][0])


if __name__ == "__main__":
    main()
