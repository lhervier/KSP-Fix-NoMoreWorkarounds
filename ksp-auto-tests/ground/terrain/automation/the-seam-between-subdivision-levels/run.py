"""Plays the protocol of "The seam between subdivision levels": a rocket on the launchpad, reverted to launch again
and again, KSP Diag - Terrain Quads read at every load, two screenshots at the loads worth looking at.

It drives KSP through KSP-Util-MCPServer, a mod that answers HTTP requests on 127.0.0.1, and needs nothing but
Python 3: no AI, no package to install. Set the install up first (_setup/setup.py once, then setup.py here with the
same --install), then run:

    python run.py --install stock --log reverts-stock.log.gz > reverts-stock.txt

It starts KSP from KSPDIR when none answers, and quits it at the end unless --keep-running is given. It opens the game
of the install at the space centre (terrain, or terrain-rss under Real Solar System), sets the clock to daylight over
the seam, and launches Diag3-Rocket from the Vehicle Assembly Building onto the launchpad: Kerbin's, or Cape
Canaveral's on the Earth of Real Solar System. The launch is load 1; every load after it is a Revert to Launch, which
goes back to that time. At each load it waits for the reading of KSP Diag - Terrain Quads to stop changing (the seams
are all built by then), and writes it to the raw log.

A load is worth looking at when, at the largest gap, the finer quad is above the coarser one, its vertex out of the
sea, the step at least --min-step: the opening of the seam then faces a camera standing beyond it. At the first
--candidates such loads, it shows the yellow line of the largest gap only, sets the camera about --beyond metres past
the foot of the line and --height metres above it, looking back towards the craft, hides the game's interface as F2
does, and takes a screenshot; then draws the seams too and takes a second one, the camera unmoved. Both go to the
Screenshots folder of KSP, as JPEG, seam-<install>-load<n>-largest-gap.jpg and -seams.jpg; the raw log names them,
and extract.py --images copies them next to the page.

Its output is the raw log of ksptest.py: a section "launch"; a section "load <n>" per load, its entry "reading" (what
the window shows, and the seconds it took to stop changing) and an entry "screenshot" per screenshot taken. It saves
no save of its own (KSP writes persistent.sfs as the craft is launched).
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import terrain  # noqa: E402
from terrain import ksptest  # noqa: E402

# By body: the time of the launch, for daylight over the seam (seconds), and the smallest step worth looking at (mm),
# a step the page found to show on a screenshot at its size, 1280 x 720 (2026-10-04 on Kerbin, 2026-11 on Earth).
BODIES = {"kerbin": {"ut": 3600.0, "min_step": 50.0}, "earth": {"ut": 64800.0, "min_step": 500.0}}
CRAFT = os.path.basename(terrain.CRAFTS[terrain.SEAM][0])


def body_of(install):
    """The body an install plays: the Earth under Real Solar System, Kerbin otherwise."""
    return "earth" if install.startswith("rss") else "kerbin"


def shown(reading):
    """What the window shows of a reading, to the tenth of a millimetre it shows gaps at: a craft at rest on the
    launchpad still moves by much less than that, and so does the distance to the largest gap."""
    largest = reading.get("largest") or {}
    return (reading.get("seams"), reading.get("fineQuads"), reading.get("coarseQuads"), reading.get("sharedVertices"),
            round(reading.get("meanGapMm", 0.0), 1), round(reading.get("maxGapMm", 0.0), 1), largest.get("fineQuad"),
            largest.get("fineSide"), round(largest.get("verticalMm", 0.0), 1), largest.get("finerAbove"))


def settled_reading(most=60.0, every=4.0):
    """Waits for the seams to be built: the window showing the same reading every seconds apart, as a tester waits for
    its figures to stop changing. Returns the reading, with the seconds it took ("settledAfter"; "timeout" when it
    still changed after most seconds)."""
    last, waited = None, 0.0
    while waited <= most:
        reading = ksptest.call("terrainquads_read")
        if reading.get("largest"):
            if last is not None and shown(reading) == shown(last):
                reading["settledAfter"] = waited
                return reading
            last = reading
        ksptest.wait(every)
        waited += every
    last = dict(last or {})
    last["timeout"] = True
    return last


def worth_looking_at(largest, min_step):
    """The opening of the seam faces a camera standing beyond it, out of the sea, by at least min_step."""
    return bool(largest) and largest["finerAbove"] and not largest["underSea"] and largest["verticalMm"] >= min_step


def shoot(install, load, reading, options):
    """Takes the two screenshots of a load, the camera beyond the foot of the yellow line looking back towards the
    craft: the yellow line only, then the seams too. Writes an entry "camera", then one "screenshot" per file."""
    largest = reading["largest"]
    ksptest.call("terrainquads_set_display", display="marker")
    # The camera turns round the craft and looks along its heading: standing beyond the foot of the line and looking
    # back at the craft, it looks the other way. Its pitch puts it --height metres above the foot of the line, the
    # ground dropping away with the curve of the body over that distance.
    vessel = ksptest.call("get_state")["vessel"]
    radius = ksptest.call("get_terrain", latitude=largest["latitude"], longitude=largest["longitude"])["radius"]
    # The camera does not stand where it is asked: some 3 % of the distance closer to the craft (about 250 m at 8 km on
    # Kerbin, 1 km at 31 km on Earth, seen on the screenshots, 2026-10-04), most likely pulled in by the game because
    # the straight line from the craft to it runs under the terrain on the way. Asked that much further, it stands
    # about --beyond metres past the foot of the line.
    distance = largest["distanceKm"] * 1000.0 * (1.0 + options.pulled_in) + options.beyond
    rise = largest["altitude"] + options.height - vessel["altitude"] + distance ** 2 / (2.0 * radius)
    pitch = math.degrees(math.atan2(rise, distance))
    # Aimed at the craft, the camera has the foot of the line below its view: the aim lowered, as dragging with the
    # middle mouse button does, by the angle the foot lies under the craft seen from the camera.
    aim = math.degrees(math.atan2(options.height, options.beyond)) - pitch
    camera = {"heading": (largest["headingFromVessel"] + 180.0) % 360.0, "pitch": pitch, "distance": distance,
              "aim_heading": 0, "aim_pitch": aim}
    ksptest.call("set_camera", **camera)
    ksptest.entry("camera", camera)
    # The game's interface hidden, as F2 does: the navball stands where the foot of the line falls. The window of KSP
    # Diag - Terrain Quads shows, for the screenshots only: it gives the reading they were taken at.
    ksptest.call("set_ui", visible=False)
    ksptest.call("terrainquads_show_window", visible=True)
    ksptest.wait(3)
    for kind, display in (("largest-gap", None), ("seams", "everything")):
        if display:
            ksptest.call("terrainquads_set_display", display=display)
            ksptest.wait(1)
        name = "seam-%s-load%d-%s.jpg" % (install, load, kind)
        # Only the name goes to the raw log: the folder is that of the KSP the run played in.
        ksptest.call("screenshot", path=os.path.join("Screenshots", name), quality=options.quality,
                     return_image=False)
        ksptest.entry("screenshot", {"load": load, "kind": kind, "file": name})
    ksptest.call("terrainquads_set_display", display="marker")
    ksptest.call("terrainquads_show_window", visible=False)
    ksptest.call("set_ui", visible=True)


def main():
    parser = terrain.GROUP.run_arguments(__doc__.splitlines()[0], terrain.SEAM)
    parser.add_argument("--loads", type=int, default=40, help="how many loads, the launch included (default 40)")
    parser.add_argument("--candidates", type=int, default=4,
                        help="at how many loads worth looking at to take the two screenshots (default 4)")
    parser.add_argument("--min-step", type=float,
                        help="the smallest step worth looking at, in mm (default: 50 on Kerbin, 500 on the Earth)")
    parser.add_argument("--beyond", type=float, default=50.0,
                        help="how far beyond the foot of the yellow line the camera stands, in metres")
    parser.add_argument("--height", type=float, default=20.0,
                        help="how high above the foot of the yellow line the camera stands, in metres")
    parser.add_argument("--pulled-in", type=float, default=0.03,
                        help="how much closer to the craft the game puts the camera, as a fraction of its distance")
    parser.add_argument("--quality", type=int, default=85, help="the JPEG quality of the screenshots (default 85)")
    options = parser.parse_args()
    body = body_of(options.install)
    min_step = options.min_step if options.min_step is not None else BODIES[body]["min_step"]

    ksptest.begin(options)
    folder = terrain.GROUP.folder(options)
    ksptest.section("launch")
    ksptest.entry("protocol", {"install": options.install, "body": body, "ut": BODIES[body]["ut"],
                               "loads": options.loads, "candidates": options.candidates, "minStepMm": min_step})
    # From the space centre, whatever the scene: a craft is launched from there. Every revert goes back to the time of
    # the launch: set it to daylight once, before.
    ksptest.call("open_game", folder=folder)
    ksptest.read("set_time", ut=BODIES[body]["ut"])
    ksptest.read("launch_vessel", craft="VAB/" + CRAFT, site="LaunchPad")
    ksptest.call("terrainquads_move_window", x=0, y=40)
    ksptest.call("terrainquads_show_window", visible=False)

    shot = 0
    for load in range(1, options.loads + 1):
        ksptest.section("load %d" % load)
        if load > 1:
            ksptest.call("revert_to_launch")
        reading = settled_reading()
        ksptest.entry("reading", reading)
        largest = reading.get("largest")
        if largest:
            ksptest.note("load %d: step %.1f mm (%s), %.1f km away, %s" % (
                load, largest["verticalMm"], "finer above" if largest["finerAbove"] else "finer below",
                largest.get("distanceKm", float("nan")), "under the sea" if largest["underSea"] else "on land"))
        if shot < options.candidates and worth_looking_at(largest, min_step):
            shoot(options.install, load, reading, options)
            shot += 1
    ksptest.finish(options)


if __name__ == "__main__":
    main()
