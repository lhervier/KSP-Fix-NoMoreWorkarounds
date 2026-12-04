"""Plays the protocol of "Real Solar System: coming back to a craft left parked, on the Moon": the protocol of
"Checking the culprit: coming back to a craft left parked", on the Moon of Real Solar System, in one single flight.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install rss-stock --log trips-rss-stock.log.gz > trips-rss-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It loads
terrain-coming-back-to-a-craft-left-parked-on-the-moon once and never changes scene. The save opens on the rover,
25 m south of the parked capsule, which is already its target. It turns on the cheat Infinite Electricity first, for
the rover; it changes nothing on the parked capsule.

The rover drives due south and back at 10 m/s at most, the last 150 m home at 2 m/s: set for the low gravity of the
Moon, it tips over at 8 m/s speeding up without the traction control and the motor limit of the save, and brakes over
long distances. Each round trip records in both instruments, KSP Diag - Landed Vessel and KSP Diag - Terrain Height,
at five stops, the five lines of the protocol: 1, beside the capsule; 2, about 700 m away, the capsule packed; 3,
2600 m away, the capsule unloaded (nothing to read); 4, on the way back at 2000 m, the capsule loaded again, still
packed; 5, back on the rover's starting spot, a few seconds after physics took the capsule over, once the digits
have stopped moving. It never saves the game.

Its output is the raw log of ksptest.py: one section per line, "trip <n> line <k>", one JSON entry per reading.
extract.py reads it with the KSP.log of the session (--log), which also tells when Real Solar System's ground
workaround ran, and whether it moved a craft.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402


def main():
    parser = terrain.GROUP.run_arguments(__doc__.splitlines()[0], terrain.PARKED)
    parser.add_argument("--trips", type=int, default=6, help="how many round trips")
    options = parser.parse_args()
    terrain.play_trips(options, terrain.SAVES[terrain.PARKED][options.install][0], heading=180.0, speed=10,
                       slow_from=150, home_speed=2)


if __name__ == "__main__":
    main()
