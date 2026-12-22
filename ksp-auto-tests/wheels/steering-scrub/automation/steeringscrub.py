"""What the scripts of the pages of Steering Scrub share, on top of ksptest.py: the installs, the game and its saves,
the scenes, the gestures of the pages, the vessel and its wheels sampled at every other physics step, the turn geometry
asks for, the tables and the claims.

Two installs, one game: stock (without this mod) and fix (with it, as installed). Both play the sandbox game
steering-scrub. This mod is checked whole: no install turns one of its fixes off. Steering Scrub writes nothing to
KSP.log once it is installed: its settings are left as they are.

Two saves, made on stock, and made again with this mod by _setup/, both at rest, brakes on, at the same place of the Mun
(latitude -0.015, longitude -59.25, a slope of 1 degree): a rover of 0.6 t on four S2 wheels, all of them steered
(rover), and a crane of 19 t on six TR-2L wheels, all of them steered, in two rows 9.2 m apart, three fuel tanks hanging
under its arch (crane).

Three pages, checked:

    turning     the rover, its steering held at full lock then at 40 %, and the crane at full lock: set off from
                standstill
    crab        the rover, the steering of its rear wheels inverted in their window, its steering held at 70 %: set off
                from standstill
    car         the rover as a front-wheel-drive car, the steering and the motor of its rear wheels off in their window:
                full lock, 40 %, then full lock in reverse, set off from standstill

What the scripts read: the vessel at every other physics step (sample_members): its velocity over the ground, its axes,
and of each wheel whether it touches the ground, its steering angle, its maximum one at that speed, and the sideways
force of its tyre; KSP.log, for this mod, the wheels the game damages and the parts that explode.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import steeringscrub
    from steeringscrub import ksptest
"""
import math
import os
import statistics
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "construction"))
import construction  # noqa: E402
from construction import read_markdown, first  # noqa: E402,F401
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "damper-bounce", "automation"))
import damperbounce  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "end-stop-slide", "automation"))
from endstopslide import cross, dot, flat, metres, percent, speed, unit  # noqa: E402,F401

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
GROUP_FOLDER = os.path.dirname(AUTOMATION)
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt"}
WITH_THIS_MOD = {"fix"}
GAME = "steering-scrub"

# The pages, and their scenes: one save each.
TURNING, CRAB, CAR = "turning", "crab", "car"
ROVER, CRANE = "rover", "crane"
# Each scene's save made on stock (the starting point), and the save _setup/setup.py makes from it with this mod,
# which both installs load.
START = {scene: "steering-scrub-" + scene for scene in (ROVER, CRANE)}
SAVE_AGAIN = {scene: START[scene] + "-save-again" for scene in START}
STEPS = [ROVER, CRANE]
FOLDER = os.path.join(GROUP_FOLDER, "checking", TURNING)

PROVIDED = {GAME: [os.path.join(FOLDER, START[scene] + ".sfs.zip") for scene in STEPS]}
SAVES = {TURNING: {i: [SAVE_AGAIN[ROVER], SAVE_AGAIN[CRANE]] for i in INSTALLS},
         CRAB: {i: [SAVE_AGAIN[ROVER]] for i in INSTALLS},
         CAR: {i: [SAVE_AGAIN[ROVER]] for i in INSTALLS}}

GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME)

# The craft of each save, as the game names them, and their parts.
LANDED = {ROVER: [("SteeringScrub Rover", "20")], CRANE: [("SteeringScrub Crane", "54")]}
# The wheels of each craft by persistent id (the same in the saves made again), and their place from the centre of
# mass, in metres: ahead of it, and to its left (read in game, 2026-12-22).
WHEELS = {ROVER: {1071015205: (0.38, 0.97), 1643845989: (0.38, -0.96), 4146492474: (-0.64, 0.98),
                  3913981411: (-0.64, -0.97)},
          CRANE: {290937103: (-1.61, -4.57), 1389039191: (1.59, -4.57), 3086203544: (-0.01, -4.57),
                  3494868774: (1.59, 4.60), 1714545229: (-1.61, 4.60), 1759942361: (-0.01, 4.60)}}
REAR = [4146492474, 3913981411]

# The runs of each page: (label, scene, steering, positive to the left, wheel throttle).
RUNS = {TURNING: [("rover, full lock", ROVER, 1.0, 0.12), ("rover, 40 %", ROVER, 0.4, 0.12),
                  ("crane, full lock", CRANE, 1.0, 1.0)],
        CRAB: [("rover, 70 %", ROVER, 0.7, 0.12)],
        CAR: [("car, full lock", ROVER, 1.0, 0.12), ("car, 40 %", ROVER, 0.4, 0.12),
              ("car, full lock, reverse", ROVER, 1.0, -0.12)]}
# How long the wheels are given to turn before the throttle, and how long the vessel is sampled from there; the end of
# it the turn is read over, once under way.
STEER_S, SECONDS, READ_S = 2.5, 8, 5
# One sample every other physics step: 25 a second.
INTERVAL = 2
SAMPLES_FILE = "steering-scrub-samples.json"

LOG = [("Steering Scrub on", r"\[NMW/SteeringScrub\] enabled True"),
       ("Steering Scrub installed", r"\[NMW/SteeringScrub\] SteeringScrub installed"),
       ("wheel damaged", r"and damaged wheel\."),
       ("exploded", r"Exploded!!"),
       ("initializing flight mode", r"initializing flight mode")]


# --- Setting up --------------------------------------------------------------------------------------------------

def setup_page(description, page):
    """The setup of a page: GROUP.setup_page."""
    GROUP.setup_page(description, page)


# --- Playing -----------------------------------------------------------------------------------------------------

VESSEL = [("vx", "srf_velocity.x"), ("vy", "srf_velocity.y"), ("vz", "srf_velocity.z"),
          ("fx", "ReferenceTransform.up.x"), ("fy", "ReferenceTransform.up.y"), ("fz", "ReferenceTransform.up.z"),
          ("ux", "upAxis.x"), ("uy", "upAxis.y"), ("uz", "upAxis.z"),
          ("nx", "north.x"), ("ny", "north.y"), ("nz", "north.z"),
          ("speed", "horizontalSrfSpeed"), ("parts", "parts.Count")]
WHEEL = [("grounded", "Wheel.currentState.grounded"), ("angle", "Wheel.currentState.steerAngle"),
         ("limit", "Wheel.maxSteerAngle"), ("side", "Wheel.currentState.tireForce.x")]


def sample(ksp, label, scene, steer, fixed=()):
    """Samples the vessel and its wheels every other physics step for SECONDS; the table goes to the raw log,
    with the wheels that do not steer (fixed)."""
    import json
    path = os.path.join(ksp, SAMPLES_FILE)
    reads = [dict(type="FlightGlobals", member="ActiveVessel." + member, label=name) for name, member in VESSEL]
    for n, part in enumerate(WHEELS[scene]):
        reads += [dict(type="ModuleWheelBase", member=member, match="part.persistentId=%d" % part,
                       label="w%d_%s" % (n, name)) for name, member in WHEEL]
    ksptest.call("sample_members", reads=reads, every="physics", interval=INTERVAL, seconds=SECONDS, frames=2000,
                 path=path)
    with open(path, encoding="utf-8") as f:
        table = json.load(f)
    os.remove(path)
    ksptest.entry("samples", {"label": label, "scene": scene, "steer": steer, "fixed": list(fixed),
                              "columns": table["columns"], "rows": table["rows"]})


def load(folder, save):
    """Loads save, the windows of the Diags hidden, and waits until the craft lies still."""
    ksptest.read("load_save", folder=folder, save=save)
    ksptest.hide_diag_windows()
    ksptest.wait_for_rest(speed=0.005, least=5, most=60)


def switch(parts, module, field, wanted):
    """Sets a switch of the wheels as a player does, in the window of each: the game sets the wheel's symmetry pair
    alike, a wheel already as wanted is left."""
    def state(part):
        return ksptest.call("get_member", type=module, match="part.persistentId=%d" % part,
                            member=field).get("value") in (True, "True")
    for part in parts:
        if state(part) != wanted:
            ksptest.call("part_menu", action="open", part=part)
            ksptest.wait(1)
            ksptest.call("click_part_menu_field", part=part, field=field)
            ksptest.call("part_menu", action="close")
    states = {str(part): state(part) for part in parts}
    ksptest.entry(field, states)
    if set(states.values()) != {wanted}:
        raise SystemExit("%s of the wheels is not %s: %s" % (field, wanted, states))


def play(ksp, folder, page):
    """Each run of the page: the save loaded, the craft at rest, SAS off; for crab, its rear wheels inverted, for
    car, their steering and their motor off; then the
    steering held, the brakes released, and the throttle held while the craft is sampled."""
    for label, scene, steer, throttle in RUNS[page]:
        ksptest.section(label)
        load(folder, SAVE_AGAIN[scene])
        ksptest.call("set_flight", sas=False)
        if page == CRAB:
            switch(REAR, "ModuleWheelSteering", "steeringInvert", True)
        elif page == CAR:
            switch(REAR, "ModuleWheelSteering", "steeringEnabled", False)
            switch(REAR, "ModuleWheelMotor", "motorEnabled", False)
        ksptest.read("set_controls", brakes=True, wheel_steer=steer, wheel_throttle=0)
        ksptest.wait(STEER_S)
        ksptest.read("set_controls", brakes=False, wheel_steer=steer, wheel_throttle=throttle)
        try:
            sample(ksp, label, scene, steer, REAR if page == CAR else ())
        finally:
            ksptest.call("set_controls", brakes=True, wheel_steer=None, wheel_throttle=None)
        ksptest.read("list_vessels", loaded=True)


def run_main(description, page):
    """The main of a page's run.py: its runs, in turn."""
    options = GROUP.run_arguments(description, page).parse_args()
    ksp = ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    play(ksp, folder, page)
    ksptest.finish(options)


# --- The turn geometry asks for ----------------------------------------------------------------------------------

def geometry(scene, steer, limits, fixed=()):
    """The tightest turn every wheel of the craft can point at, its steering held at steer (positive to the left), the
    maximum angle of each wheel in limits (degrees): the radius of the circle its centre of mass follows, and the angle
    of each wheel (degrees, negative to the left, as the game reads them). With wheels that do not steer (fixed), the
    centre is level with them."""
    side = 1 if steer > 0 else -1
    wheels = [(ahead, left * side, math.tan(math.radians(abs(steer) * limit)))
              for (part, (ahead, left)), limit in zip(WHEELS[scene].items(), limits) if part not in fixed]

    def aside(centre):
        return max(left + abs(ahead - centre) / slope for ahead, left, slope in wheels)
    if fixed:
        centre = statistics.mean(WHEELS[scene][part][0] for part in fixed)
    else:
        centre = min((n / 1000 for n in range(-3000, 3001)), key=aside)
    out = aside(centre)
    return math.hypot(out, centre), [-side * math.degrees(math.atan2(ahead - centre, out - left))
                                     for ahead, left in WHEELS[scene].values()]


# --- Extracting --------------------------------------------------------------------------------------------------

def samples(sections):
    """The tables of samples of a run, in order."""
    return [e["data"] for _, es in sections for e in es if e["source"] == "samples"]


def rows_of(data):
    """The samples as dicts: time, speed, parts, each wheel; then worked out: the heading of the nose (degrees), and the
    speed over the ground along it and to its left."""
    at = {name: n for n, name in enumerate(data["columns"])}
    found = []
    for raw in data["rows"]:
        r = {name: raw[at[name]] for name in ["time"] + [n for n, _ in VESSEL]}
        if any(not isinstance(v, (int, float)) for v in r.values()):
            continue
        r["wheels"] = [{name: raw[at["w%d_%s" % (n, name)]] for name, _ in WHEEL}
                       for n in range(len(WHEELS[data["scene"]]))]
        velocity, nose, up, north = [[r[k + c] for c in "xyz"] for k in ("v", "f", "u", "n")]
        up = unit(up)
        north = unit(flat(north, up))
        nose = unit(flat(nose, up))
        r["heading"] = math.degrees(math.atan2(dot(nose, cross(up, north)), dot(nose, north))) % 360
        ground = flat(velocity, up)
        r["along"], r["left"] = dot(ground, nose), -dot(ground, cross(up, nose))
        found.append(r)
    return found


def turned(rows):
    """How far the heading turned over rows, in degrees, positive to the left, its steps unwrapped."""
    return -sum((b["heading"] - a["heading"] + 180) % 360 - 180 for a, b in zip(rows, rows[1:]))


def path(rows):
    """How far the craft went over rows, along its way, in metres."""
    return sum((a["speed"] + b["speed"]) / 2 * (b["time"] - a["time"]) for a, b in zip(rows, rows[1:]))


def median_of(rows, n, key):
    return statistics.median(r["wheels"][n][key] or 0 for r in rows)


def summary(data):
    """A run: over its last READ_S seconds, the radius of its turn, that geometry gives for the maximum angles the
    wheels had, the farthest a wheel points from geometry, the sideways force of the tyres summed (median), the way it
    goes from its nose (degrees, positive to the left); over all of it, how far it went and turned, its speed at the
    end, the share of the steps with a wheel off the ground, its parts."""
    rows = rows_of(data)
    kept = [r for r in rows if r["time"] >= rows[-1]["time"] - READ_S]
    count = len(kept[0]["wheels"])
    angles = [median_of(kept, n, "angle") for n in range(count)]
    limits = [median_of(kept, n, "limit") for n in range(count)]
    radius, wanted = geometry(data["scene"], data["steer"], limits, data.get("fixed", ()))
    turn = math.radians(abs(turned(kept)))
    return dict(rows=rows, radius=path(kept) / turn if turn > 0.01 else None, wanted=radius, angles=angles,
                limits=limits, off=max(abs(a - w) for a, w in zip(angles, wanted)),
                side=statistics.median(sum(abs(w["side"] or 0) for w in r["wheels"]) for r in kept),
                way=math.degrees(math.atan2(sum(r["left"] for r in kept), sum(r["along"] for r in kept))),
                path=path(rows), turned=turned(rows), end=rows[-1]["speed"],
                lifted=sum(1 for r in rows if not all(w["grounded"] for w in r["wheels"])) / len(rows),
                parts=(int(rows[0]["parts"]), int(rows[-1]["parts"])))


def extract(raw, log, page):
    """The Markdown of a run of page: the table the page shows, then a section the page does not show, for the
    validation (validate.py reads every table)."""
    found = [(data["label"], data, summary(data)) for data in samples(ksptest.parse_log(raw))]
    if page in (TURNING, CAR):
        print("## Turning")
        print()
        print(ksptest.table(
            ["run", "radius geometry gives", "radius", "farthest wheel from geometry", "turned in %d s" % SECONDS,
             "speed at the end", "sideways force of the tyres", "a wheel off the ground"],
            [[label, "%.2f m" % s["wanted"], "none" if s["radius"] is None else "%.2f m" % s["radius"],
              "%.1f°" % s["off"], "%.0f°" % s["turned"], speed(s["end"]), "%.2f kN" % s["side"], percent(s["lifted"])]
             for label, _, s in found]))
    else:
        print("## Sideways")
        print()
        print(ksptest.table(
            ["run", "way it goes, from its nose", "distance in %d s" % SECONDS, "turned in %d s" % SECONDS,
             "speed at the end", "sideways force of the tyres", "a wheel off the ground"],
            [[label, "%.1f°" % s["way"], "%.2f m" % s["path"], "%.1f°" % s["turned"], speed(s["end"]),
              "%.2f kN" % s["side"], percent(s["lifted"])] for label, _, s in found]))
    print()
    print("### The angles")
    print()
    print(ksptest.table(["run", "wheel", "ahead", "left", "angle", "maximum angle"], [
        [label, part, "%.2f m" % ahead, "%.2f m" % left, "%.1f°" % s["angles"][n], "%.1f°" % s["limits"][n]]
        for label, data, s in found for n, (part, (ahead, left)) in enumerate(WHEELS[data["scene"]].items())]))
    print()
    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in LOG]))
    print()
    print("### Samples")
    print()
    print(ksptest.table(["run", "samples", "seconds", "parts"], [
        [label, len(s["rows"]), "%.1f" % (s["rows"][-1]["time"] - s["rows"][0]["time"]), "%d of %d" % s["parts"][::-1]]
        for label, _, s in found]))


def extract_main(page):
    """The main of a page's extract.py: argv is <raw log> <KSP.log>."""
    extract(sys.argv[1], sys.argv[2], page)


# --- Validating --------------------------------------------------------------------------------------------------

def check_common(checks, tables, install, page):
    """The claims of every page that do not depend on what this mod promises: this mod on with it, off without it;
    every save loaded, every run sampled for as long as asked, every part kept."""
    fixed = install in WITH_THIS_MOD
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Steering Scrub installed %s time(s)" % wanted,
                 log.get("Steering Scrub installed") == wanted, fix=fixed,
                 detail=log.get("Steering Scrub installed", "not read"))
    loads = len(RUNS[page])
    checks.check("KSP.log: %d load(s) of a save" % loads, log.get("initializing flight mode") == str(loads),
                 detail=log.get("initializing flight mode", "not read"))
    checks.check("KSP.log: nothing exploded, no wheel damaged",
                 log.get("exploded") == "0" and log.get("wheel damaged") == "0",
                 detail="%s, %s" % (log.get("exploded", "not read"), log.get("wheel damaged", "not read")))
    sampled = tables.get("Samples", [[]])[0]
    checks.check("%d run(s) sampled for %d s" % (loads, SECONDS),
                 len(sampled) == loads and all((ksptest.number(r["seconds"]) or 0) > SECONDS * 0.8 for r in sampled),
                 detail="; ".join("%s: %s s" % (r["run"], r["seconds"]) for r in sampled))
    checks.check("every part kept", bool(sampled) and all(len(set(r["parts"].split(" of "))) == 1 for r in sampled),
                 detail="; ".join(r["parts"] for r in sampled))


def runs(tables, title):
    """The rows of a table by run."""
    return {r["run"]: r for r in tables.get(title, [[]])[0]}


def validate_main(description, check):
    """The main of a page's validate.py: check(checks, tables, fixed, install) adds the claims."""
    import argparse
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(INSTALLS))
    options = parser.parse_args()
    checks = ksptest.Checks()
    check(checks, read_markdown(options.markdown), options.install in WITH_THIS_MOD, options.install)
    checks.exit()


# --- The save made again with this mod (_setup/, construction.py) -------------------------------------------------

SAVED_CLAIM = "the save holds the craft of the save it started from"
terrain_module = damperbounce.terrain_module
read_scene = damperbounce.read_scene
extract_scene = damperbounce.extract_scene
in_save = damperbounce.in_save
read_files = damperbounce.read_files
extract_files = damperbounce.extract_files
check_files = damperbounce.check_files


def check_scene(checks, tables, page):
    """Every craft of the save loaded."""
    loaded = sorted(r["vessel"] for r in tables.get("Saved again with this mod", [[]])[0])
    checks.check("every craft of the save loaded", loaded == sorted(name for name, _ in LANDED[page]),
                 detail=", ".join(loaded))


def saved_wanted(page):
    """The landed craft of the save."""
    return LANDED[page]
