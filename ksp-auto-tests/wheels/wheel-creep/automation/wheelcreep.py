"""What the scripts of the pages of Wheel Creep share, on top of ksptest.py: the installs, the game and its save, the
rovers sampled, the tables and the claims.

Three installs, one game: stock (without this mod), fix (with it, as installed) and fix-off (with it, enabled = false
in its WheelCreep node). The third is an exception to the rule of the other pages, which check this mod whole: on
stock, the rovers of the pages do not even stay on their wheels (they are thrown off the ground as they load, the
defect of other fixes of this mod), and the rotation this fix stops only shows once those are fixed. fix-off shows it;
fix shows it stopped. The setup of a page sets logLevel = Debug in the WheelCreep node, and enabled = false on
fix-off.

Two saves, made by hand, and made again with this mod by _setup/, their suspensions set for the mass
they carry: WheelCreep Trike, a rover of about 200 kg on three RoveMax S2 wheels, parked on Eve across a slope of 3
degrees, and WheelCreep Rover, a rover of 14 t on six TR-2L wheels, parked on Eve on the side of a hollow, brakes on.

Two pages:

    parked-trike        checked: the trike, brakes on, left alone for ten minutes
    released-rover      checked: the rover, its brakes released, rolling to and fro in its hollow for 25 s

What the scripts read: the heading of the trike on the navball (get_state), 12 s after the load, then 5 and 10 minutes
later (30 s after the load only, on stock); and at every few physics steps (sample_members) the position of its three
wheels, whether their tyre touches the ground and the load on it, the trike's speed over the ground, its mass and its
gravity (the same for the rover, at the end of its two stages); and KSP.log, for this fix and the flights started.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import wheelcreep
"""
import argparse
import json
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "construction"))
import construction  # noqa: E402
from construction import read_markdown, first  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "damper-bounce", "automation"))
import damperbounce  # noqa: E402

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
GROUP_FOLDER = os.path.dirname(AUTOMATION)
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt", "fix-off": "mods-fix-off.txt"}
WITH_THIS_MOD = {"fix"}
THIS_MOD_INSTALLED = {"fix", "fix-off"}
TURNED_OFF = {"fix-off"}
GAME = "wheel-creep"
NODE = "WheelCreep"

TRIKE = "parked-trike"
ROVER = "released-rover"
STEPS = [TRIKE, ROVER]
START = {page: "wheel-creep-" + page for page in STEPS}
SAVE_AGAIN = {page: START[page] + "-save-again" for page in STEPS}
FOLDERS = {page: os.path.join(GROUP_FOLDER, "checking", page) for page in STEPS}
PROVIDED = {GAME: [os.path.join(FOLDERS[page], START[page] + ".sfs.zip") for page in STEPS]}
SAVES = {page: {install: [SAVE_AGAIN[page]] for install in INSTALLS} for page in STEPS}
GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME)

# The vessel of each save: its name, its part count, its wheels (persistent ids); the three of its wheels whose plane
# tells its tilt, not in line; and the title of its table.
LANDED = {TRIKE: [("WheelCreep Trike", "7")], ROVER: [("WheelCreep Rover", "26")]}
WHEELS = {TRIKE: [1142815800, 2431374773, 2754713754],
          ROVER: [2354308804, 4203441213, 2708989852, 2257907680, 333027746, 4146954288]}
PLANE = {TRIKE: (0, 1, 2), ROVER: (0, 2, 3)}
TITLES = {TRIKE: "The trike", ROVER: "The rover"}

# The stages of a run, by page and install: (label, seconds sampled, physics steps between two samples). The heading is
# read at the end of each. On stock, the trike is over in seconds: 30 s tell it.
LOADED = "first seconds"
FIRST = "the next 5 minutes"
SECOND = "the 5 minutes after"
BRAKED = "brakes on, 5 seconds"
RELEASED = "brakes off, the 25 seconds after"
PARKED = [(LOADED, 12, 5), (FIRST, 300, 50), (SECOND, 300, 50)]
ROLLED = [(BRAKED, 5, 5), (RELEASED, 25, 5)]
STAGES = {TRIKE: {"stock": [(LOADED, 30, 5)], "fix": PARKED, "fix-off": PARKED},
          ROVER: {install: ROLLED for install in INSTALLS}}
# The stages the brakes are released at the start of.
RELEASES = {RELEASED}
# The rover rolling: its turn is told every so many seconds; it has rolled once faster than ROLLING m/s; and its turn as
# it goes through rest is taken from REST_S before its slowest to REST_S after.
EVERY_S = 5
ROLLING = 0.5
REST_S = 1
# A trike tilted more than this from the ground's plane is over; the speed at the end is the median over these seconds.
TIPPED_DEG = 30
LAST_S = 10
SAMPLES_FILE = "wheel-creep-samples.json"

LOG = [("Wheel Creep on", r"\[NMW/WheelCreep\] WheelCreep installed"),
       ("Wheel Creep turned off", r"\[NMW/WheelCreep\] enabled False"),
       ("initializing flight mode", r"initializing flight mode")]


# --- Setting up --------------------------------------------------------------------------------------------------

def setup_page(description, page):
    """The setup of a page: GROUP.setup_page; then, on an install with this mod, logLevel = Debug in its node, and on
    fix-off, enabled = false."""
    GROUP.setup_page(description, page)
    if "--list-installs" in sys.argv[1:]:
        return
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--install")
    install = parser.parse_known_args()[0].install
    if install in THIS_MOD_INSTALLED:
        construction.set_log_level(ksptest.ksp_folder(), NODE)
    if install in TURNED_OFF:
        construction.set_node_value(ksptest.ksp_folder(), NODE, "enabled", "false")


# --- Playing -----------------------------------------------------------------------------------------------------

VESSEL = [("up", "upAxis"), ("speed", "horizontalSrfSpeed"), ("mass", "totalMass"),
          ("g", "graviticAcceleration.magnitude")]
WHEEL = [("position", "transform.position"), ("grounded", "Wheel.currentState.grounded"),
         ("load", "Wheel.currentState.hit.force")]


def reads(page):
    """The members sample_members reads: the trike's, then each wheel's (w0_load...)."""
    found = [dict(type="FlightGlobals", member="ActiveVessel." + member, label=name) for name, member in VESSEL]
    for n, part in enumerate(WHEELS[page]):
        found += [dict(type="ModuleWheelBase", member=member, match="part.persistentId=%d" % part,
                       label="w%d_%s" % (n, name)) for name, member in WHEEL]
    return found


def sample(ksp, page, stage, seconds, interval):
    """Samples the vessel for seconds; the table goes to the raw log under stage."""
    path = os.path.join(ksp, SAMPLES_FILE)
    ksptest.call("sample_members", reads=reads(page), every="physics", interval=interval, seconds=seconds,
                 frames=5000, path=path)
    with open(path, encoding="utf-8") as f:
        table = json.load(f)
    os.remove(path)
    ksptest.entry("samples", {"stage": stage, "columns": table["columns"], "rows": table["rows"]})


def load(folder, save):
    """Loads save, the windows of the Diags hidden, sets every suspension for the mass it carries now, as a player does
    (Current, in the Suspensions window of Fixed Tuning), and waits until the vessel lies still (_setup)."""
    ksptest.read("load_save", folder=folder, save=save)
    ksptest.hide_diag_windows()
    for piece in ksptest.call("suspension_pieces_read")["pieces"]:
        answer = ksptest.call("suspension_piece_set", pieceId=piece["id"], action="current")
        ksptest.entry("set", {"piece": piece["id"], "action": "current", "result": answer.get("result")})
    ksptest.wait_for_rest(speed=0.005, least=10, most=120)


def run_main(description, page):
    """The main of a page's run.py: the save loaded, nothing touched but the brakes, released at the start of the
    stages of RELEASES; the vessel sampled stage after stage, its heading read at the end of each."""
    options = GROUP.run_arguments(description, page).parse_args()
    ksp = ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    ksptest.section(page)
    ksptest.read("load_save", folder=folder, save=GROUP.saves[page][options.install][0], brief=True)
    for stage, seconds, interval in STAGES[page][options.install]:
        if stage in RELEASES:
            ksptest.read("set_controls", brakes=False)
        sample(ksp, page, stage, seconds, interval)
        ksptest.entry("stage", {"stage": stage})
        ksptest.read("get_state")
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

def sub(a, b):
    return [x - y for x, y in zip(a, b)]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def tilt(row, plane):
    """How far the plane of three wheels leans from the horizontal, in degrees."""
    p = [row["w%d_position" % n] for n in plane]
    normal = cross(sub(p[1], p[0]), sub(p[2], p[0]))
    size = math.sqrt(dot(normal, normal)) * math.sqrt(dot(row["up"], row["up"]))
    if not size:
        return None
    return math.degrees(math.acos(min(1.0, abs(dot(normal, row["up"])) / size)))


def rows_of(data, wheels, plane):
    """The samples of a stage, as dicts: time, what VESSEL and WHEEL read, the tilt of the vessel, how many tyres touch
    the ground, and the share of its weight its tyres carry."""
    at = {name: n for n, name in enumerate(data["columns"])}
    found = []
    for raw in data["rows"]:
        r = {name: raw[at[name]] for name in at}
        if not all(isinstance(r.get("w%d_position" % n), list) for n in range(wheels)):
            continue
        r["tilt"] = tilt(r, plane)
        r["on ground"] = sum(1 for n in range(wheels) if r["w%d_grounded" % n] is True)
        weight = (r["mass"] or 0) * (r["g"] or 0)
        r["carried"] = (sum(r["w%d_load" % n] or 0 for n in range(wheels)) / weight) if weight else None
        found.append(r)
    return found


def median(values):
    values = sorted(v for v in values if v is not None)
    if not values:
        return None
    middle = len(values) // 2
    return values[middle] if len(values) % 2 else (values[middle - 1] + values[middle]) / 2


def headings(entries):
    """The heading on the navball at the end of each stage, by stage, from the get_state after its marker."""
    found, stage = {}, None
    for e in entries:
        if e["source"] == "stage":
            stage = e["data"]["stage"]
        elif e["source"] == "get_state" and stage is not None:
            vessel = e["data"].get("vessel") or {}
            found[stage] = vessel.get("heading")
            stage = None
    return found


def turned(before, after):
    """The turn from heading before to heading after, in degrees, between -180 and 180."""
    if before is None or after is None:
        return None
    return (after - before + 180) % 360 - 180


def swung(before, after):
    """The turn of the vessel between two samples, in degrees, from its first wheel to its third seen from above,
    positive as the heading grows: finer than the navball. The axes of Unity are left-handed."""
    a, b = [sub(r["w2_position"], r["w0_position"]) for r in (before, after)]
    up = before["up"]
    size = math.sqrt(dot(up, up))
    up = [x / size for x in up]
    a, b = [sub(v, [dot(v, up) * x for x in up]) for v in (a, b)]
    return math.degrees(math.atan2(dot(cross(a, b), up), dot(a, b)))


def print_roll(found):
    """The rover once released: how far it has turned and how fast it goes, every EVERY_S seconds; then its slowest,
    once it has rolled, and its turn as it goes through it."""
    start = found[0]["time"]
    rows, wanted = [], EVERY_S
    for r in found:
        if r["time"] - start >= wanted - 0.06:
            rows.append(["%d s" % wanted, "%+.2f°" % swung(found[0], r), "%.2f m/s" % r["speed"]])
            wanted += EVERY_S
    print("\n## The rover, brakes off\n")
    print(ksptest.table(["after", "turned since the brakes were released", "speed over the ground"], rows))
    print("\n## Going through rest\n")
    rolled = next((n for n, r in enumerate(found) if r["speed"] > ROLLING), None)
    slowing = found[rolled:] if rolled is not None else []
    inside = [r for r in slowing if start + 5 < r["time"] < found[-1]["time"] - REST_S]
    most = max(abs(swung(found[0], r)) for r in found)
    line = ["not read"] * 3
    if inside:
        slowest = min(inside, key=lambda r: r["speed"])
        near = [r for r in found if abs(r["time"] - slowest["time"]) <= REST_S]
        line = ["%.1f s" % (slowest["time"] - start), "%.3f m/s" % slowest["speed"],
                "%+.2f°" % swung(near[0], near[-1])]
    print(ksptest.table(["slowest after", "speed then", "turned in the %d s around it" % (2 * REST_S),
                         "turned at the most"], [line + ["%.2f°" % most]]))


def cell(value, form):
    return "not read" if value is None else form % value


def extract_main(page):
    """The main of a page's extract.py: argv is <raw log> <KSP.log>. The table of the vessel, a row per stage, and for
    the rover how it rolled, which the page shows, then a section the page does not show, for the validation."""
    raw, log = sys.argv[1:3]
    entries = [e for _, es in ksptest.parse_log(raw) for e in es]
    sampled = [e["data"] for e in entries if e["source"] == "samples"]
    heading = headings(entries)
    wheels = len(WHEELS[page])
    rows, before, start, rolling = [], None, None, None
    for data in sampled:
        stage = data["stage"]
        found = rows_of(data, wheels, PLANE[page])
        if stage in RELEASES and found:
            rolling = found
        if start is None and found:
            start = found[0]["time"]
        last = [r for r in found if r["time"] >= found[-1]["time"] - LAST_S] if found else []
        tipped = next((r["time"] - start for r in found if (r["tilt"] or 0) > TIPPED_DEG), None)
        all_on = 100.0 * sum(1 for r in found if r["on ground"] == wheels) / len(found) if found else None
        carried = median([r["carried"] for r in found])
        speed = median([r["speed"] for r in last])
        rows.append([stage, cell(heading.get(stage), "%.3f°"), cell(turned(before, heading.get(stage)), "%+.4f°"),
                     cell(all_on, "%.0f %%"), cell(None if carried is None else carried * 100, "%.0f %%"),
                     cell(found[-1]["tilt"] if found else None, "%.1f°"),
                     "never" if found and tipped is None else cell(tipped, "%.1f s"),
                     cell(None if speed is None else speed * 1000, "%.3f mm/s")])
        before = heading.get(stage)
    print("## %s\n" % TITLES[page])
    print(ksptest.table(["stage", "heading at its end", "turned during it", "all tyres on the ground",
                         "weight carried by the tyres", "tilt at its end", "tipped over after",
                         "speed over the ground at its end"], rows))
    if rolling:
        print_roll(rolling)
    print("\n## Validation only\n\n### KSP.log\n")
    print(ksptest.table(["line", "count"], [[n, len(ksptest.log_lines(log, p))] for n, p in LOG]))
    print("\n### Samples\n")
    print(ksptest.table(["stage", "samples", "seconds"], [
        [d["stage"], len(d["rows"]),
         "%.1f" % (d["rows"][-1][d["columns"].index("time")] - d["rows"][0][d["columns"].index("time")])
         if d["rows"] else "0"] for d in sampled]))


# --- Validating --------------------------------------------------------------------------------------------------

def check_common(checks, tables, page, install):
    """The claims of every install: this fix on with it, off on fix-off, absent without this mod; one flight started
    at least; every stage sampled for the time it lasts."""
    log = {r["line"]: ksptest.number(r["count"]) for r in tables.get("KSP.log", [[]])[0]}
    on = 1 if install in WITH_THIS_MOD else 0
    off = 1 if install in TURNED_OFF else 0
    checks.check("KSP.log: Wheel Creep on %d time(s)" % on, log.get("Wheel Creep on") == on, fix=bool(on),
                 detail="%s" % log.get("Wheel Creep on"))
    checks.check("KSP.log: Wheel Creep turned off %d time(s)" % off, log.get("Wheel Creep turned off") == off,
                 detail="%s" % log.get("Wheel Creep turned off"))
    checks.check("KSP.log: a flight started", (log.get("initializing flight mode") or 0) >= 1,
                 detail="%s" % log.get("initializing flight mode"))
    sampled = tables.get("Samples", [[]])[0]
    wanted = STAGES[page][install]
    checks.check("%d stage(s) sampled for their time" % len(wanted), len(sampled) == len(wanted) and
                 all((ksptest.number(r["seconds"]) or 0) >= s * 0.8 for r, (_, s, _) in zip(sampled, wanted)),
                 fix=install in WITH_THIS_MOD,
                 detail=", ".join("%s: %s s" % (r["stage"], r["seconds"]) for r in sampled))


def validate_main(description, page, validate):
    """The main of a page's validate.py: argv is <Markdown of extract.py> --install <install>. validate checks
    the rows of the table, by stage."""
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(INSTALLS))
    options = parser.parse_args()
    tables = read_markdown(options.markdown)
    checks = ksptest.Checks()
    check_common(checks, tables, page, options.install)
    validate(checks, {r["stage"]: r for r in tables.get(TITLES[page], [[]])[0]}, options.install, tables)
    checks.exit()


# --- The save made again with this mod (_setup/, construction.py) -------------------------------------------------

# What is taken out of the save: what terrain.py takes out. The setting of the suspensions stays.
terrain_module = construction.terrain_module
read_scene = damperbounce.read_scene
extract_scene = damperbounce.extract_scene
in_save = damperbounce.in_save
SAVED_CLAIM = "the save holds the rover, landed, as the save it started from"


def check_scene(checks, tables, page):
    """The rover loaded."""
    loaded = sorted(r["vessel"] for r in tables.get("Saved again with this mod", [[]])[0])
    checks.check("the rover loaded", loaded == [name for name, _ in LANDED[page]], detail=", ".join(loaded))


def saved_wanted(page):
    """The rover."""
    return LANDED[page]


def tunings(path):
    """The setting this mod keeps in each suspension of a save, in the order of the file: tunedHow, springRate and
    tunedMass of its ModuleSuspensionTuning."""
    found, setting = [], None
    with open(path, encoding="utf-8") as f:
        for line in f:
            key, _, value = (x.strip() for x in line.partition("="))
            if key == "name":
                setting = {} if value == damperbounce.TUNING else None
                if setting is not None:
                    found.append(setting)
            elif setting is not None and key in ("tunedHow", "springRate", "tunedMass"):
                setting[key] = value
    return found


def read_files(start, saved):
    """The game's setting of every suspension in both saves, and this mod's in the save made again."""
    return dict(damperbounce.read_files(start, saved), tunings=tunings(saved))


def extract_files(files, page):
    """The game's setting of every suspension in both saves, then this mod's in the save made again."""
    damperbounce.extract_files(files, page)
    print("\n### Set for the mass they carry\n")
    print(ksptest.table(["suspension", "set for", "spring", "mass"], [
        [n + 1, t.get("tunedHow") or "none", t.get("springRate"), t.get("tunedMass")]
        for n, t in enumerate((files or {}).get("tunings") or [])]))


def check_tuned(checks, tables, page, count):
    """The game's own setting of every suspension unchanged; this mod's, set for the current mass, on each of count."""
    damperbounce.check_files(checks, tables, page)
    rows = tables.get("Set for the mass they carry", [[]])[0]
    checks.check("the %d suspensions set for the mass they carry now" % count,
                 len(rows) == count and all(r["set for"] == "current" for r in rows),
                 detail=", ".join("%s: %s t" % (r["set for"], r["mass"]) for r in rows) or "none")


def check_files(checks, tables, page):
    """Every suspension of the rover, as check_tuned says."""
    check_tuned(checks, tables, page, len(WHEELS[page]))
