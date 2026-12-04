"""Plays the protocol of "Checking the ground: driving on while the world moves": a rover alone on the grass south of
the runway of the KSC drives due south, and the ground under it is read on a spot just before a shift of the floating
origin, then on that same spot again once the origin has shifted.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log shifts-kerbin-stock.log.gz > shifts-kerbin-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It loads the save
of the install once (terrain-driving-kerbin, or terrain-driving-earth under Real Solar System), turns on Infinite
Electricity, waits for the origin of the world to be on the rover, and never changes scene again. Then, for each shift
of the origin (--shifts):

    line 1   it drives due south until the rover is --before metres from the origin, the last 20 m at a walking
             pace, waits for the digits of KSP Diag - Terrain Height to stop moving, and records in both instruments,
             KSP Diag - Terrain Height and KSP Diag - Floating Origin;
    line 2   it creeps on until the origin shifts, drives back to the spot of line 1 in reverse (within --tolerance
             metres), waits for the digits, and records again.

It never saves the game. Its output is the raw log of ksptest.py: one section per line, "shift <n> line <k>", one JSON
entry per reading, the position of the rover included.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402

# The game moves the origin of the world onto the craft flown once it is this far from it (FloatingOrigin.threshold).
SHIFT_M = 500.0


def record(shift, line):
    """One line of the protocol: the digits still, Record in both instruments, and where the rover stands."""
    ksptest.section("shift %d line %d" % (shift, line))
    ksptest.entry("digits", {"terrainheight": terrain.wait_for_digits("terrainheight")})
    ksptest.read("terrainheight_record")
    ksptest.read("floatingorigin_record")
    vessel = ksptest.call("get_state")["vessel"]
    position = {"latitude": vessel["latitude"], "longitude": vessel["longitude"]}
    ksptest.entry("position", position)
    return position


def main():
    parser = terrain.GROUP.run_arguments(__doc__.splitlines()[0], "driving")
    parser.add_argument("--shifts", type=int, default=3, help="how many shifts of the origin")
    parser.add_argument("--before", type=float, default=499.0,
                        help="how far from the origin the rover stops for line 1, in metres (under %g)" % SHIFT_M)
    parser.add_argument("--tolerance", type=float, default=0.05,
                        help="how close to the spot of line 1 the rover stops for line 2, in metres")
    options = parser.parse_args()

    ksptest.begin(options)
    folder = terrain.GROUP.folder(options)
    ksptest.open_game(folder)
    ksptest.section("load")
    ksptest.read("load_save", folder=folder, save=terrain.SAVES["driving"][options.install][0])
    ksptest.read("set_cheats", infinite_electricity=True)
    # The game moves the origin as the scene opens, more than once on Earth: wait for it to be on the rover.
    waited = 0
    while ksptest.call("get_floating_origin")["distance"] > 100 and waited < 60:
        ksptest.wait(1)
        waited += 1
    ksptest.read("get_floating_origin")
    for instrument in ("terrainheight", "floatingorigin"):
        ksptest.call(instrument + "_clear")
        ksptest.call(instrument + "_show_window", visible=False)

    for shift in range(1, options.shifts + 1):
        # Line 1: due south until the origin, behind the rover, is --before metres away. The last 20 m at a walking
        # pace: the rover does not stop within a metre from 15 m/s.
        distance = ksptest.call("get_floating_origin")["distance"]
        if distance < options.before - 20:
            ksptest.call("drive", heading=180, speed=15, distance=options.before - 20 - distance)
        distance = ksptest.call("get_floating_origin")["distance"]
        if distance < options.before:
            ksptest.call("drive", heading=180, speed=1, distance=options.before - distance)
        spot = record(shift, 1)

        # Line 2: on until the origin shifts, then back onto the spot of line 1.
        ksptest.section("shift %d drive" % shift)
        moved = ksptest.read("drive", heading=180, speed=1, distance=50, until_shift=True)
        if moved.get("stoppedBecause") != "shift":
            raise SystemExit("the origin of the world did not shift")
        ksptest.read("drive_to", latitude=spot["latitude"], longitude=spot["longitude"], speed=1,
                     tolerance=options.tolerance)
        record(shift, 2)
    ksptest.finish(options)


if __name__ == "__main__":
    main()
