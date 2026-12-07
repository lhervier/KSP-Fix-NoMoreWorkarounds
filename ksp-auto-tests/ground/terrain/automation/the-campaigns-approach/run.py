"""Plays "BurstPQS: the campaigns" (coming back to a craft left parked): the protocol of "Checking the culprit: coming
back to a craft left parked" on Kerbin, BurstPQS installed.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install burstpqs-fix --log trips-burstpqs-fix.log.gz > trips-burstpqs-fix.txt

It loads terrain-the-campaigns-approach, the save of the approach page under another name, once, and drives the rover
round trips (--trips) away from the capsule and back, in a single flight, recording in KSP Diag - Landed Vessel
and KSP Diag - Terrain Height at the five lines of each trip (terrain.play_trips). It starts KSP from KSPDIR
when none answers, and quits it at the end unless --keep-running is given. It never saves the game.

Its output is the raw log of ksptest.py: one section per line, "trip <n> line <k>", one JSON entry per reading.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402


def main():
    parser = terrain.GROUP.run_arguments(__doc__.splitlines()[0], terrain.CAMPAIGNS_APPROACH)
    parser.add_argument("--trips", type=int, default=6, help="how many round trips")
    options = parser.parse_args()
    terrain.play_trips(options, terrain.SAVES[terrain.CAMPAIGNS_APPROACH][options.install][0])


if __name__ == "__main__":
    main()
