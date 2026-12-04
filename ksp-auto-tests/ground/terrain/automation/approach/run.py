"""Plays the protocol of "Checking the culprit: coming back to a craft left parked": in one single flight, a rover
drives away from a parked craft until the game unloads it, then back until physics takes it over again, round trip
after round trip.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log trips-stock.log.gz > trips-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It loads
terrain-approach once and never changes scene. The save opens on the rover, 26 m south of the parked craft, which is
already its target. It turns on the cheat Infinite Electricity first, for the rover: the round trips empty its
batteries faster than its panels fill them; it changes nothing on the parked craft.

Each round trip records in both instruments, KSP Diag - Landed Vessel and KSP Diag - Terrain Height, at five stops,
the five lines of the protocol: 1, beside the craft; 2, about 700 m away, the craft packed; 3, 2600 m away, the craft
unloaded (nothing to read); 4, on the way back at 2000 m, the craft loaded again, still packed; 5, back on the rover's
starting spot, a few seconds after physics took the craft over, once the digits have stopped moving. It never saves
the game.

Its output is the raw log of ksptest.py: one section per line, "trip <n> line <k>", one JSON entry per reading.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402


def main():
    parser = terrain.GROUP.run_arguments(__doc__.splitlines()[0], "approach")
    parser.add_argument("--trips", type=int, default=6, help="how many round trips")
    options = parser.parse_args()
    # The rover drives due south and back at 15 m/s at most, and the last 80 m home at 5 m/s.
    terrain.play_trips(options, terrain.SAVES["approach"][options.install][0], heading=180.0, speed=15, slow_from=80,
                       home_speed=5)


if __name__ == "__main__":
    main()
