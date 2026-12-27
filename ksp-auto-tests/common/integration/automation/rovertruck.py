"""What the scripts of "Integration: a rover on a truck" share, on top of integration.py: the gestures, the readings,
the tables and the claims.

Unlike the other two, this page plays in stock KSP too: a truck of 6 t on six TR-2L wheels, on the flat grass south of
the runway, and a small rover of 0.26 t on four RoveMax S2 wheels parked on its deck, brakes on, held by nothing. What
it shows is that the rover slides less when the truck sets off; at rest and in a turn, stock KSP holds it as well. One
save, integration-rover-on-a-truck, made with this mod and its settings taken out, the truck active: neither install
loads a suspension set by this mod.

Four scenes; the first two play one after the other, each other one loads the save again:

    parked      the truck braked, left alone
    warped      the same, after an hour on rails
    straight    the truck driven 150 m at 12 m/s, then braked
    turn        the truck brought to 10 m/s, then turned left for 5 s, throttle off, then braked. The same
                steering turns it twice as tight in stock KSP (Steering Scrub sets the angle of the wheels): each install
                has a steering of its own, for the same circle, so that the rover is pushed aside alike

What the scripts read, at every other physics step (sample_members): the position of the rover's root part, in the
frame of the truck's root part; how far the rover leans from the truck; the speed of the truck; the parts of each.
"""
import json
import math
import os
import statistics
import sys
import threading
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import integration as it  # noqa: E402
from integration import ksptest  # noqa: E402

PAGE = it.ROVER_ON_A_TRUCK
TRUCK, ROVER = "Truck", "Light Rover"
PARTS = {TRUCK: 42, ROVER: 8}
PARKED, WARPED, STRAIGHT, TURN = "parked", "warped", "straight", "turn"
SCENES = (PARKED, WARPED, STRAIGHT, TURN)
SECONDS = {PARKED: 20, WARPED: 20, STRAIGHT: 34, TURN: 25}
DRIVE = dict(heading=90, speed=12, distance=150)
# The turn: full throttle to TURN_FROM m/s (at most RUN_UP_S seconds), then the throttle let go and the
# steering held for TURN_S seconds.
TURN_FROM, RUN_UP_S, TURN_S = 10, 15, 5
TURN_STEER = {"stock": 0.25, "fix": 1.0}
# One sample every other physics step: 25 a second.
INTERVAL = 2
# The rover is off the deck once its root part is this much lower against the truck than where it stood (m): the deck
# is 1.4 m above the ground.
FALLEN = 0.5
# The rover's slide is read from this many seconds after physics starts on.
SETTLE_S = 1


# --- Playing -----------------------------------------------------------------------------------------------------

READS = [("p", "rootPart.transform.position"), ("up", "rootPart.transform.up"), ("parts", "parts.Count"),
         ("speed", "horizontalSrfSpeed")]
TRUCK_AXES = [("right", "rootPart.transform.right"), ("fwd", "rootPart.transform.forward")]


def start_sampling(ksp, seconds):
    """Starts sampling both vessels for seconds, in a thread; returns a function that waits for it and returns the
    table."""
    path = os.path.join(ksp, it.SAMPLES_FILE)
    reads = [dict(type="Vessel", match=it.match(vessel), member=member, label=prefix + name)
             for prefix, vessel, members in (("r_", ROVER, READS), ("t_", TRUCK, READS + TRUCK_AXES))
             for name, member in members]
    done = {}

    def work():
        try:
            ksptest.call("sample_members", reads=reads, every="physics", interval=INTERVAL, seconds=seconds,
                         frames=5000, path=path)
        except Exception as e:  # noqa: BLE001 -- raised again in the main thread
            done["error"] = e

    thread = threading.Thread(target=work)
    thread.start()

    def join():
        thread.join()
        if "error" in done:
            raise done["error"]
        with open(path, encoding="utf-8") as f:
            table = json.load(f)
        os.remove(path)
        return table
    return join


def turn(steer):
    """The truck brought to TURN_FROM m/s, then turned left, then braked."""
    ksptest.call("set_controls", brakes=False, wheel_throttle=1)
    began = time.time()
    while ksptest.call("get_state")["vessel"]["surfaceSpeed"] < TURN_FROM and time.time() - began < RUN_UP_S:
        time.sleep(0.1)
    ksptest.call("set_controls", wheel_throttle=0, wheel_steer=steer)
    ksptest.wait(TURN_S)
    ksptest.call("set_controls", wheel_throttle=0, wheel_steer=0, brakes=True)


def play(ksp, folder, save, install):
    """The four scenes. In each, the rover is sampled from before the truck moves until it stands again."""
    for scene in SCENES:
        ksptest.section(scene)
        if scene == WARPED:
            ksptest.read("warp_to", seconds=it.WARP_SECONDS)
        else:
            ksptest.read("load_save", folder=folder, save=save)
            ksptest.hide_diag_windows()
        join = start_sampling(ksp, SECONDS[scene])
        try:
            if scene == STRAIGHT:
                ksptest.wait(1)
                ksptest.read("drive", **DRIVE)
            elif scene == TURN:
                ksptest.wait(1)
                turn(TURN_STEER[install])
        finally:
            table = join()
            ksptest.entry("samples", {"label": scene, "columns": table["columns"], "rows": table["rows"]})
        ksptest.call("set_controls", wheel_throttle=None, wheel_steer=None)


def run_main(description):
    """The main of run.py."""
    options = it.GROUP.run_arguments(description, PAGE).parse_args()
    ksp = ksptest.begin(options)
    folder = it.GROUP.folder(options)
    ksptest.open_game(folder)
    for save in it.GROUP.saves[PAGE][options.install]:
        play(ksp, folder, save, options.install)
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def rows_of(data):
    """The samples as dicts: time, the rover's place in the truck's frame (right, up, forward, in m), its lean from the
    truck (degrees), the truck's speed, the parts of each. A sample the rover is missing from (destroyed) has no place."""
    at = {name: n for n, name in enumerate(data["columns"])}
    found = []
    for raw in data["rows"]:
        v = {name: raw[n] for name, n in at.items()}
        r = {"time": v["time"], "speed": v["t_speed"], "place": None, "lean": None,
             "rover": v["r_parts"], "truck": v["t_parts"]}
        if isinstance(v["r_p"], list) and isinstance(v["t_p"], list):
            d = [x - y for x, y in zip(v["r_p"], v["t_p"])]
            r["place"] = [dot(d, v[k]) for k in ("t_right", "t_up", "t_fwd")]
            r["lean"] = math.degrees(math.acos(max(-1.0, min(1.0, dot(v["r_up"], v["t_up"])))))
        found.append(r)
    return found


def cm(v):
    return "none" if v is None else "%.1f cm" % (v * 100)


def number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def circle(data):
    """The circle the truck turns on: its median radius (m) and push aside (m/s²), over the samples where it turns
    by more than 5 degrees a second; None twice when it never does."""
    at = {name: n for n, name in enumerate(data["columns"])}
    found = []
    for a, b in zip(data["rows"], data["rows"][10:]):
        turned = math.acos(max(-1.0, min(1.0, dot(a[at["t_fwd"]], b[at["t_fwd"]])))) / (b[at["time"]] - a[at["time"]])
        if turned > math.radians(5):
            found.append((a[at["t_speed"]] / turned, a[at["t_speed"]] * turned))
    if len(found) < 25:
        return None, None
    return statistics.median(r for r, _ in found), statistics.median(p for _, p in found)


def summary(rows):
    """One scene: how far the rover ended from where it was parked on the deck, the farthest it went, its largest lean,
    whether and when it left the deck; the top speed of the truck; the parts of each at the end. The slide and the lean
    stop where the rover leaves the deck."""
    if not rows:
        return None
    t0 = rows[0]["time"]
    kept = [r for r in rows if r["time"] - t0 >= SETTLE_S]
    start = next((r["place"] for r in kept if r["place"]), None)
    off = next((r["time"] - t0 for r in kept if start and (not r["place"] or r["place"][1] < start[1] - FALLEN)), None)
    deck = [r for r in kept if start and r["place"] and (off is None or r["time"] - t0 < off)]
    slides = [math.hypot(r["place"][0] - start[0], r["place"][2] - start[2]) for r in deck]
    parts = [r["rover"] if number(r["rover"]) else 0 for r in rows], [r["truck"] if number(r["truck"]) else 0 for r in rows]
    return dict(slid=slides[-1] if slides and off is None else None, farthest=max(slides) if slides else None,
                lean=max((r["lean"] for r in deck), default=None), off=off,
                speed=max((r["speed"] for r in rows if number(r["speed"])), default=None),
                rover=parts[0][-1], truck=parts[1][-1])


def extract_main():
    """The main of extract.py: argv is <raw log> <KSP.log>. Prints the table of the page, then what only validate.py
    reads."""
    raw, log = sys.argv[1], sys.argv[2]
    tables = [(e["data"]["label"], e["data"]) for title, es in ksptest.parse_log(raw) if title in SCENES
              for e in es if e["source"] == "samples"]
    rows, sampled = [], []
    for label, data in tables:
        found = rows_of(data)
        s = summary(found)
        if s is None:
            continue
        radius, push = circle(data)
        rows.append([label, "on the deck" if s["off"] is None else "off after %.1f s" % s["off"], cm(s["slid"]),
                     cm(s["farthest"]), "none" if s["lean"] is None else "%.1f°" % s["lean"], it.speed(s["speed"]),
                     "none" if radius is None else "%.1f m" % radius,
                     "none" if push is None else "%.2f m/s²" % push, s["rover"], s["truck"]])
        sampled.append([label, len(found), "%.1f" % (found[-1]["time"] - found[0]["time"])])
    print("## The rover on the deck")
    print()
    print(ksptest.table(["scene", "rover", "slid, at the end", "slid, at the farthest", "leaned, at most",
                         "top speed of the truck", "radius of the turn", "push aside", "parts of the rover", "parts of the truck"], rows))
    print()
    print("## Non-regression only")
    print()
    print("### Samples")
    print()
    print(ksptest.table(["scene", "samples", "seconds"], sampled))
    print()
    print("### KSP.log")
    print()
    counts = [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in it.LOG[:-1]]
    print(ksptest.table(["line", "count"], counts + [[it.LOG[-1][0], len(it.exceptions(log))]]))


# --- Validating --------------------------------------------------------------------------------------------------

def check(checks, tables, install, limits):
    """The claims of the page. limits: slide, {scene: the farthest slide, in cm};
    speeds, those the truck must reach, in m/s; radius, the smallest and the largest of the turn, in m."""
    fixed = install == "fix"
    log = {r["line"]: r["count"] for r in it.rows_of(tables, "KSP.log")}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Fixed Tuning on %s time(s)" % wanted, log.get("Fixed Tuning on") == wanted, fix=fixed,
                 detail=str(log.get("Fixed Tuning on")))
    checks.check("KSP.log: 3 flights started", log.get("initializing flight mode") == "3",
                 detail=str(log.get("initializing flight mode")))
    checks.check("KSP.log: no exception", log.get("exceptions") == "0", detail=str(log.get("exceptions")))
    sampled = {r["scene"]: it.first(r["seconds"]) or 0 for r in it.rows_of(tables, "Samples")}
    checks.check("every scene sampled for as long as asked",
                 all(sampled.get(s, 0) >= SECONDS[s] * 0.8 for s in SCENES), detail=str(sampled))
    rows = {r["scene"]: r for r in it.rows_of(tables, "The rover on the deck")}
    checks.check("the truck keeps its %d parts" % PARTS[TRUCK],
                 all(rows.get(s, {}).get("parts of the truck") == str(PARTS[TRUCK]) for s in SCENES))
    for scene, least in limits["speeds"].items():
        reached = it.first(rows.get(scene, {}).get("top speed of the truck", ""))
        checks.check("%s: the truck reaches %g m/s" % (scene, least), reached is not None and reached >= least,
                     detail=str(reached))
    low, high = limits["radius"]
    radius = it.first(rows.get(TURN, {}).get("radius of the turn", ""))
    checks.check("turn: the truck turns on a circle of %g to %g m, the same in both installs" % (low, high),
                 radius is not None and low <= radius <= high, detail=str(radius))
    for scene in SCENES:
        r = rows.get(scene, {})
        checks.check("%s: the rover is still on the deck, whole" % scene,
                     r.get("rover") == "on the deck" and r.get("parts of the rover") == str(PARTS[ROVER]),
                     detail="%s, %s parts" % (r.get("rover"), r.get("parts of the rover")))
        far = it.first(r.get("slid, at the farthest", ""))
        limit = limits["slide"][scene]
        checks.check("%s: it slides less than %g cm" % (scene, limit), r.get("rover") == "on the deck"
                     and far is not None and far < limit, fix=scene == STRAIGHT, detail=str(r.get("slid, at the farthest")))


def validate_main(description, limits):
    """The main of validate.py: argv is <Markdown of extract.py> --install <install>."""
    import argparse
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(it.SAVES[PAGE]))
    options = parser.parse_args()
    checks = ksptest.Checks()
    check(checks, it.read_markdown(options.markdown), options.install, limits)
    checks.exit()
