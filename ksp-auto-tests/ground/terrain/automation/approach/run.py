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
from terrain import ksptest  # noqa: E402

# The rover drives south and back, at this top speed (m/s), and slows down over the last stretch home.
HEADING, SPEED, SLOW_FROM, HOME_SPEED = 180.0, 15, 80, 5


def distance_to_target():
    return [v for v in ksptest.call("list_vessels") if v["target"]][0]["distance"]


def record(trip, line):
    """One line of the protocol: Record in both instruments, and the distance from the rover to the parked craft."""
    ksptest.section("trip %d line %d" % (trip, line))
    ksptest.read("landedvessel_record")
    ksptest.read("terrainheight_record")
    ksptest.entry("distance", round(distance_to_target(), 1))


def main():
    parser = terrain.GROUP.run_arguments(__doc__.splitlines()[0], "approach")
    parser.add_argument("--trips", type=int, default=6, help="how many round trips")
    options = parser.parse_args()
    away, back = HEADING, (HEADING + 180) % 360

    ksptest.begin(options)
    folder = terrain.GROUP.folder(options)
    ksptest.open_game(folder)
    ksptest.section("load")
    ksptest.read("load_save", folder=folder, save=terrain.SAVES["approach"][options.install][0])
    ksptest.call("set_cheats", infinite_electricity=True)
    for instrument in terrain.INSTRUMENTS:
        ksptest.call(instrument + "_clear")
        ksptest.call(instrument + "_show_window", visible=False)
    rover = ksptest.call("get_state")["vessel"]
    home = (rover["latitude"], rover["longitude"])
    ksptest.wait(5)

    for trip in range(1, options.trips + 1):
        # Line 1: beside the craft.
        terrain.wait_for_digits("terrainheight")
        record(trip, 1)
        # Line 2: past 350 m, the craft packed again.
        ksptest.call("drive", heading=away, speed=SPEED, distance=700)
        ksptest.wait(2)
        record(trip, 2)
        # Line 3: past 2500 m, the craft unloaded.
        ksptest.call("drive", heading=away, speed=SPEED, distance=1900)
        ksptest.wait(2)
        record(trip, 3)
        # Turn round beyond 3 km. Line 4: back under 2250 m, the craft loaded again, still packed.
        ksptest.call("drive", heading=away, speed=SPEED, distance=500)
        ksptest.call("drive", heading=back, speed=SPEED, distance=distance_to_target() - 2000)
        ksptest.wait(3)
        record(trip, 4)
        # Line 5: back on the starting spot, the craft handed over to physics a few seconds ago.
        ksptest.call("drive", heading=back, speed=SPEED, distance=distance_to_target() - SLOW_FROM)
        ksptest.call("drive_to", latitude=home[0], longitude=home[1], speed=HOME_SPEED, tolerance=1)
        ksptest.wait(4)
        terrain.wait_for_digits("terrainheight")
        record(trip, 5)
    ksptest.finish(options)


if __name__ == "__main__":
    main()
