"""What the scripts of the integration tests share, on top of ksptest.py: the install, the game and its save, the
gestures, the readings, the tables and the claims.

An integration test plays this mod whole on a vessel of a player, not on a bench made for one fix: what it shows is
that the fixes hold together. The base and the crane are played with this mod only: in stock KSP, they blow apart; so is
undocking-one-pair, which guards against a regression. rover-on-a-truck and planes-landing are played in stock KSP too.

Two installs, one game: stock (without this mod) and fix (this mod, as installed), the sandbox game integration; the
same two with MechJeb, mechjeb-stock and mechjeb-fix, for planes-landing. Five saves, loaded as made:

    integration-mun-base    on the Mun, a player's base of 750 parts, made with this mod and played with it
                            (Base Mu 01 - Harraud: trusses, a ground anchor, 19 robotic parts, 25 pieces docked
                            together, among them a lander on four LT-05 and a tanker of 80 t on four LT-2)
    integration-mun-crane   on the Mun, the crane of the bench of Vessel Bodies (SuspensionBounce Crane, 112 parts,
                            six TR-2L wheels, three pistons and two hinges, a tanker of 19.5 t hanging from its 1P4
                            piston), made without this mod: its suspensions in automatic
    integration-rover-on-a-truck    on flat grass, a truck of 6 t and a rover of 0.26 t parked on its deck, no setting of
                            this mod in it
    integration-aeris-3a, integration-stearwing-a300    two planes of the game in the air 13 km from the runway, made in
                            stock KSP

and two crafts, UndockBouncer and DecoupleBouncer, launched by undocking-one-pair.

One page each. The scripts of rover-on-a-truck are described in rovertruck.py, those of planes-landing in planes.py and
autoland.py, those of undocking-one-pair in onepair.py; the other two are played the same way:

    mun-base, mun-crane     the save loaded, left a minute and saved with this mod, then that save loaded (the stage
                            loaded); then the vessel warped an hour on rails; then saved and loaded again. At each of
                            the three, the vessel sampled for a minute, read at its start and its end, then a minute
                            later: its parts, its speed, its shape, its robotic parts, its suspensions.

What the scripts read: the vessel's speed over the ground, vertical speed and parts, five times a second
(sample_members); its shape: every part's position in the frame of its root part (get_member, every part in the same
frame); the place of its root part on the Mun (its latitude, longitude and altitude); each robotic part's position
(its angle or extension, and its target); its Suspensions window (suspension_pieces_read, and the warning it holds);
KSP.log, for this mod, the parts that explode, each load of a save and the exceptions.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import integration
"""
import io
import json
import math
import os
import re
import statistics
import sys
import zipfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "construction"))
import construction  # noqa: E402,F401
from construction import read_markdown, first  # noqa: E402,F401

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
GROUP_FOLDER = os.path.dirname(AUTOMATION)
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt",
            "mechjeb-stock": "mods-mechjeb-stock.txt", "mechjeb-fix": "mods-mechjeb-fix.txt"}
GAME = "integration"

MUN_BASE, MUN_CRANE, ROVER_ON_A_TRUCK = "mun-base", "mun-crane", "rover-on-a-truck"
PAGES = (MUN_BASE, MUN_CRANE, ROVER_ON_A_TRUCK)
START = {page: "integration-" + page for page in PAGES}
# The planes MechJeb lands: one page, a save per plane.
PLANES_LANDING = "planes-landing"
PLANES = ("integration-aeris-3a", "integration-stearwing-a300")
# The crafts that undock one pair of two: launched, no save loaded.
ONE_PAIR = "undocking-one-pair"
CRAFTS = {ONE_PAIR: [os.path.join(GROUP_FOLDER, ONE_PAIR, name + ".craft") for name in ("UndockBouncer", "DecoupleBouncer")]}
FOLDERS = {page: os.path.join(GROUP_FOLDER, page) for page in PAGES}
# No save is made again by _setup: each run saves its vessel with this mod first (see PREPARE_SECONDS).
STEPS = []
PROVIDED = {GAME: [os.path.join(FOLDERS[page], START[page] + ".sfs.zip") for page in PAGES] +
            [os.path.join(GROUP_FOLDER, PLANES_LANDING, save + ".sfs.zip") for save in PLANES]}
# In stock KSP, the base and the crane blow apart: with this mod only. The truck and its rover play in both.
SAVES = {page: {"fix": [START[page]]} for page in PAGES}
SAVES[ROVER_ON_A_TRUCK]["stock"] = [START[ROVER_ON_A_TRUCK]]
SAVES[PLANES_LANDING] = {"mechjeb-stock": list(PLANES), "mechjeb-fix": list(PLANES)}
SAVES[ONE_PAIR] = {"fix": []}
GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME, crafts=CRAFTS)

# The vessel of each page, as the game names it, and its parts.
BASE, CRANE = "Base Mu 01 - Harraud", "SuspensionBounce Crane"
VESSEL = {MUN_BASE: BASE, MUN_CRANE: CRANE}
PARTS = {BASE: 750, CRANE: 112}
# Their robotic parts, by persistent id, and the module that moves each.
PISTON, HINGE, ROTOR = "ModuleRoboticServoPiston", "ModuleRoboticServoHinge", "ModuleRoboticRotationServo"
ROBOTICS = {
    BASE: [(1681813295, ROTOR), (3415385660, HINGE), (1441306498, ROTOR), (2234008135, HINGE), (2130596289, PISTON),
           (3443314269, HINGE), (1768196483, PISTON), (3950341652, HINGE), (4064654352, PISTON), (2564510394, HINGE),
           (2323811336, ROTOR), (680170685, HINGE), (4129357183, HINGE), (2774659958, PISTON), (2158970983, ROTOR),
           (734456471, HINGE), (1351438824, PISTON), (4289811947, HINGE), (3243168290, HINGE)],
    CRANE: [(1748300280, PISTON), (3779702283, HINGE), (2827207477, PISTON), (3378134106, HINGE),
            (1920469597, PISTON)]}
# What the physics leaves swinging, a Clamp-O-Tron Jr. of 20 kg held between pieces of tens of tonnes (known, left
# alone): the shape is read without the parts of the save's part tree from this part down. On the base, the tanker of
# 80 t docked at the end of a robotic arm (two rotors, two pistons, five hinges: 74 parts), which rocks on it after time
# warp or a load; on the crane, the 1P4 piston and the crane beyond it (47 parts), which the tanker hanging from the
# piston, the crane's root, pulls out or lets back by 6 cm from one load to the next. Their robotic parts are read all
# the same, one by one.
LEFT_ALONE = {MUN_BASE: (2323811336, "the tanker and the robotic arm it is docked to"),
              MUN_CRANE: (1748300280, "the 1P4 piston and the crane beyond it")}
POSITION = {PISTON: ("currentExtension", "targetExtension"), HINGE: ("currentAngle", "targetAngle"),
            ROTOR: ("currentAngle", "targetAngle")}
UNIT = {PISTON: "m", HINGE: "°", ROTOR: "°"}

# The three times physics starts on the vessels, the sections of the raw log.
PREPARED, LOADED, WARPED, RELOADED = "saved with this mod", "loaded", "after time warp", "loaded again"
STAGES = (LOADED, WARPED, RELOADED)
# How long the vessels are warped on rails, in seconds of game time; the save made before loading again.
WARP_SECONDS = 3600
# The save is first loaded, left to settle for PREPARE_SECONDS, and saved with this mod: the base comes from a game played
# with an older build, the crane from one without this mod; loaded from it as it is, the tanker docked to the base
# rocks (a period of about 7 s, 10 to 15 cm against the root), and the crane, its suspensions set at once, settles 10
# cm (2026-12-21). Saved with this mod and loaded again, the base lies still: a player's game saved once.
PREPARE_SECONDS = 60
WITH_THIS_MOD, AGAIN = "-with-this-mod", "-saved"
# How long the vessels are sampled from the start of physics, then how long after that they are read again.
SAMPLE_SECONDS = 60
LATER_SECONDS = 60
# The speed is read from this many seconds on: the first second, the vessels sink onto their legs and wheels.
SETTLE_S = 5
# One sample every ten physics steps: five a second.
INTERVAL = 10
SAMPLES_FILE = "integration-samples.json"
# The Suspensions window's warning (see Fixed Tuning).
WINDOW = ["watch.Stiff", "watch.Soft", "IconWarns", "WarningsPosted", "LastWarning"]

# What KSP.log says: this mod once at startup (its Fixed Tuning, as the line that says it), the parts that explode,
# each load of a save, and the exceptions (but the one KSP Community Fixes throws on purpose as it takes the loader over).
LOG = [("Fixed Tuning on", r"\[NMW/FixedTuning\] enabled True"),
       ("exploded", r"Exploded!!"),
       ("initializing flight mode", r"initializing flight mode"),
       ("exceptions", r"^\[EXC (?!.*this is intended)")]
# The line from which KSP quits: the exceptions the game throws as it takes its flight apart are not counted.
QUITTING = r"\[KSPUtilMCPServer\] Quitting KSP"


# --- Setting up --------------------------------------------------------------------------------------------------

def setup_page(description, page):
    """The setup of a page: GROUP.setup_page."""
    GROUP.setup_page(description, page)


# --- Playing -----------------------------------------------------------------------------------------------------

def value(answer):
    """The value of a get_member answer read with member."""
    return answer.get("value", answer) if isinstance(answer, dict) else answer


def match(vessel):
    return "vesselName=" + vessel


def sample(ksp, label, vessel, seconds):
    """Samples the vessel five times a second for seconds: speed over the ground, vertical speed, parts."""
    path = os.path.join(ksp, SAMPLES_FILE)
    reads = [dict(type="Vessel", match=match(vessel), member=member, label=name)
             for name, member in (("speed", "srfSpeed"), ("vertical", "verticalSpeed"), ("parts", "parts.Count"))]
    ksptest.call("sample_members", reads=reads, every="physics", interval=INTERVAL, seconds=seconds, frames=5000,
                 path=path)
    with open(path, encoding="utf-8") as f:
        table = json.load(f)
    os.remove(path)
    ksptest.entry("samples", {"label": label, "columns": table["columns"], "rows": table["rows"]})


def vector(v, size=3):
    """A vector or quaternion as get_member gives it ({x, y, z[, w]} or a list) as a list; None otherwise."""
    if isinstance(v, dict):
        return [v.get(k) for k in "xyzw"[:size]]
    return list(v) if isinstance(v, list) and len(v) == size else None


def rotate_back(q, v):
    """v turned by the inverse of the quaternion q ([x, y, z, w]): a world direction in the frame q turns into."""
    x, y, z, w = -q[0], -q[1], -q[2], q[3]
    tx, ty, tz = 2 * (y * v[2] - z * v[1]), 2 * (z * v[0] - x * v[2]), 2 * (x * v[1] - y * v[0])
    return (v[0] + w * tx + (y * tz - z * ty), v[1] + w * ty + (z * tx - x * tz), v[2] + w * tz + (x * ty - y * tx))


def read_shape(label, vessel):
    """Every part's position in the frame of the vessel's root part, read in the same frame, in millimetres:
    {persistent id: [x, y, z]} to the raw log."""
    count = value(ksptest.call("get_member", type="Vessel", match=match(vessel), member="parts.Count"))
    members = ["rootPart.transform.position", "rootPart.transform.rotation"]
    for i in range(count):
        members += ["parts.%d.persistentId" % i, "parts.%d.transform.position" % i]
    read = ksptest.call("get_member", type="Vessel", match=match(vessel), members=members)["values"]
    root, turn = vector(read["rootPart.transform.position"]), vector(read["rootPart.transform.rotation"], 4)
    parts = {}
    for i in range(count):
        p = vector(read["parts.%d.transform.position" % i])
        if p is None or root is None or turn is None:
            continue
        local = rotate_back(turn, [p[k] - root[k] for k in range(3)])
        parts[str(read["parts.%d.persistentId" % i])] = [round(c * 1000, 1) for c in local]
    ksptest.entry("shape", {"label": label, "vessel": vessel, "parts": parts})


def read_robotics(label, vessel):
    """Each robotic part's position (angle in degrees, extension in metres) and target, and whether it is locked."""
    found = []
    for part, module in ROBOTICS[vessel]:
        current, target = POSITION[module]
        read = ksptest.call("get_member", type=module, match="part.persistentId=%d" % part,
                            members=[current, target, "servoIsLocked", "part.partInfo.title"])["values"]
        found.append({"part": part, "module": module, "title": read.get("part.partInfo.title"),
                      "current": read.get(current), "target": read.get(target), "locked": read.get("servoIsLocked")})
    ksptest.entry("robotics", {"label": label, "vessel": vessel, "parts": found})


def read_place(label, vessel):
    """Where the vessel's root part stands on the Mun: its latitude, longitude and altitude (those of the vessel,
    which the game takes at its root part; not surfacePosition of list_vessels, at its centre of mass, which moves with
    the resources the base's drills and converters pump during time warp), the radius of the Mun, and whether it is
    landed."""
    read = ksptest.call("get_member", type="Vessel", match=match(vessel),
                        members=["latitude", "longitude", "altitude", "mainBody.Radius", "situation",
                                 "rootPart.persistentId"])["values"]
    ksptest.entry("place", dict(read, label=label, vessel=vessel))


def metres_apart(a, b):
    """The distance between two places read by read_place, in metres: north, east and up, on the sphere of the
    body's radius plus the altitude."""
    radius = a["mainBody.Radius"] + a["altitude"]
    north = math.radians(b["latitude"] - a["latitude"]) * radius
    east = math.radians(b["longitude"] - a["longitude"]) * radius * math.cos(math.radians(a["latitude"]))
    return math.sqrt(north ** 2 + east ** 2 + (b["altitude"] - a["altitude"]) ** 2)


def read_suspensions(label, vessel):
    """The Suspensions window as it shows the vessel, the active one, and the warning it holds."""
    pieces = ksptest.call("suspension_pieces_read")
    window = ksptest.call("get_member", type="SuspensionsUIFlight", members=WINDOW).get("values", {})
    ksptest.entry("suspensions", {"label": label, "vessel": vessel, "pieces": pieces.get("pieces", []),
                                  "window": window})


def read_all(ksp, stage, vessel):
    """One stage: the vessel as physics starts, sampled for SAMPLE_SECONDS, read again, then LATER_SECONDS later read
    once more with its robotic parts and suspensions."""
    ksptest.hide_diag_windows()
    read_shape("start", vessel)
    read_place("start", vessel)
    sample(ksp, stage, vessel, SAMPLE_SECONDS)
    read_shape("sampled", vessel)
    read_place("sampled", vessel)
    ksptest.wait(LATER_SECONDS)
    read_shape("later", vessel)
    read_robotics("later", vessel)
    read_place("later", vessel)
    read_suspensions("later", vessel)


def play(ksp, folder, save, vessel):
    """The save loaded, left to settle and saved with this mod, as a player plays it; that save loaded; warped an
    hour on rails; saved and loaded again."""
    ksptest.section(PREPARED)
    ksptest.read("load_save", folder=folder, save=save)
    ksptest.hide_diag_windows()
    ksptest.wait(PREPARE_SECONDS)
    ksptest.save_game(folder, save + WITH_THIS_MOD)
    ksptest.section(LOADED)
    ksptest.read("load_save", folder=folder, save=save + WITH_THIS_MOD)
    read_all(ksp, LOADED, vessel)
    ksptest.section(WARPED)
    ksptest.read("warp_to", seconds=WARP_SECONDS)
    read_all(ksp, WARPED, vessel)
    ksptest.section(RELOADED)
    ksptest.save_game(folder, save + AGAIN)
    ksptest.read("load_save", folder=folder, save=save + AGAIN)
    read_all(ksp, RELOADED, vessel)


def run_main(description, page):
    """The main of a page's run.py."""
    options = GROUP.run_arguments(description, page).parse_args()
    ksp = ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    for save in GROUP.saves[page][options.install]:
        play(ksp, folder, save, VESSEL[page])
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

def speed(v):
    """A speed in m/s, or in mm/s below 0.1 m/s."""
    if v is None:
        return "none"
    return "%.2f m/s" % v if abs(v) >= 0.1 else "%.1f mm/s" % (v * 1000)


def mm(v):
    return "none" if v is None else "%.1f mm" % v


def moves(a, b):
    """How far each part common to two shapes moved, in mm: sorted [(distance, id)]."""
    return sorted((math.dist(a[k], b[k]), k) for k in a if k in b)


def by(entries, source, **keys):
    """The data of the entries of source whose fields match keys."""
    return [e["data"] for e in entries if e["source"] == source
            and all(e["data"].get(k) == v for k, v in keys.items())]


def one(entries, source, **keys):
    found = by(entries, source, **keys)
    return found[0] if found else None


def save_parts(page):
    """The part tree of the page's vessel, as its save gives it: [(persistent id, index of its parent)]."""
    with zipfile.ZipFile(PROVIDED[GAME][PAGES.index(page)]) as z:
        text = z.read(START[page] + ".sfs").decode("utf-8").replace("\r", "")
    lines = text.split("\n")
    start = [i for i, line in enumerate(lines) if line == "\t\tVESSEL"
             and "\t\t\tname = " + VESSEL[page] in lines[i:i + 8]][0]
    parts, i = [], start
    while lines[i] != "\t\t}":
        if lines[i] == "\t\t\tPART":
            found, i = {}, i + 1
            while lines[i] != "\t\t\t}":
                m = re.match(r"^\t\t\t\t(persistentId|parent) = (\d+)$", lines[i])
                if m:
                    found[m.group(1)] = int(m.group(2))
                i += 1
            parts.append((str(found["persistentId"]), found["parent"]))
        i += 1
    return parts


def left_alone(page):
    """The persistent ids of the parts LEFT_ALONE names for the page: its part and every part below it."""
    parts = save_parts(page)
    below = {}
    for n, (_, parent) in enumerate(parts):
        if parent != n:
            below.setdefault(parent, []).append(n)
    top = [n for n, (pid, _) in enumerate(parts) if pid == str(LEFT_ALONE[page][0])][0]
    found, todo = set(), [top]
    while todo:
        n = todo.pop()
        found.add(parts[n][0])
        todo += below.get(n, [])
    return found


def exceptions(log):
    """The exceptions of a KSP.log (plain or .gz) before KSP was asked to quit, but the one KSP Community Fixes throws
    on purpose."""
    found = []
    for line in ksptest.log_lines(log, LOG[-1][1] + "|" + QUITTING):
        if re.search(QUITTING, line):
            break
        found.append(line)
    return found


def extract(raw, log, page):
    """The Markdown of a run: per stage, the vessel's parts and speed, its shape, its place, its robotic parts and its
    suspensions; then a section the page does not show."""
    vessel = VESSEL[page]
    alone = left_alone(page)
    sections = [(title, es) for title, es in ksptest.parse_log(raw) if title in STAGES]
    reference = {}
    rows = {name: [] for name in ("parts", "shape", "place", "robotics", "legs", "window")}
    for stage, entries in sections:
        data = one(entries, "samples")
        at = {name: n for n, name in enumerate(data["columns"])} if data else {}
        samples = data["rows"] if data else []
        t0 = samples[0][at["time"]] if samples else 0

        def col(name, after=0.0):
            return [r[at[name]] for r in samples if r[at["time"]] - t0 >= after and isinstance(r[at[name]], (int, float))]
        parts = col("parts")
        tops = [abs(v) for v in col("speed", SETTLE_S)]
        last = [abs(v) for v in col("speed", SAMPLE_SECONDS - 10)]
        vertical = [abs(v) for v in col("vertical", SETTLE_S)]
        rows["parts"].append([stage, "%d → %d" % (parts[0], parts[-1]) if parts else "none",
                              speed(max(tops) if tops else None), speed(max(last) if last else None),
                              speed(max(vertical) if vertical else None)])
        shapes = {e["label"]: e["parts"] for e in by(entries, "shape", vessel=vessel)}
        if stage == LOADED and "later" in shapes:
            reference["shape"] = shapes["later"]
        cells = [stage]
        for a, b in (("start", "sampled"), ("sampled", "later")):
            m = moves(shapes.get(a, {}), shapes.get(b, {}))
            cells += [mm(m[-1][0]) if m else "none", mm(statistics.median(d for d, _ in m)) if m else "none"]
        m = moves(reference.get("shape", {}), shapes.get("later", {}))
        cells += [mm(m[-1][0]) if m else "none", m[-1][1] if m else "none"]
        for a, b in (("sampled", "later"), ("reference", "later")):
            first_shape = reference.get("shape", {}) if a == "reference" else shapes.get(a, {})
            m = [x for x in moves(first_shape, shapes.get(b, {})) if x[1] not in alone]
            cells.append(mm(m[-1][0]) if m else "none")
        rows["shape"].append(cells)
        here = {e["label"]: e for e in by(entries, "place", vessel=vessel)}
        if stage == LOADED and here.get("start"):
            reference["place"] = here["start"]

        def apart(a, b):
            return mm(metres_apart(a, b) * 1000) if a and b else "none"
        rows["place"].append([stage, apart(here.get("start"), here.get("sampled")),
                              apart(here.get("sampled"), here.get("later")),
                              apart(reference.get("place"), here.get("later")),
                              (here.get("later") or {}).get("situation", "none")])
        robotics = one(entries, "robotics", vessel=vessel)
        for r in robotics["parts"] if robotics else []:
            unit = UNIT[r["module"]]
            if stage == LOADED:
                reference[r["part"]] = r["current"]
            drift = (r["current"] - reference[r["part"]]) if isinstance(r["current"], (int, float)) and \
                isinstance(reference.get(r["part"]), (int, float)) else None
            fmt = "%.3f m" if unit == "m" else "%.2f°"
            rows["robotics"].append([stage, str(r["part"]), r["title"] or "none",
                                     fmt % r["current"] if r["current"] is not None else "none",
                                     fmt % r["target"] if r["target"] is not None else "none",
                                     ("%+.3f m" if unit == "m" else "%+.2f°") % drift if drift is not None else "none",
                                     "yes" if r["locked"] else "no"])
        suspensions = one(entries, "suspensions", vessel=vessel)
        if suspensions:
            pieces = suspensions["pieces"]
            for p in pieces:
                for leg in p["suspensions"]:
                    rows["legs"].append([stage, p["name"], str(int(leg["partId"])), leg["part"],
                                         "%.1f kN/m" % leg["spring"], leg["tunedHow"] or "none", leg["bar"],
                                         "%.1f %%" % leg["barPct"], "yes" if leg["endStop"] else "no"])
            w = suspensions["window"]
            rows["window"].append([stage, len(pieces), sum(1 for p in pieces if p.get("shown")),
                                   sum(len(p["suspensions"]) for p in pieces), w.get("watch.Stiff"),
                                   w.get("watch.Soft"), "yes" if w.get("IconWarns") else "no",
                                   w.get("WarningsPosted")])
    tables = [
        ("The parts and the speed", ["stage", "parts", "top speed from %d s" % SETTLE_S, "top speed, last 10 s",
                                     "top vertical speed from %d s" % SETTLE_S], "parts"),
        ("The shape", ["stage", "first minute: farthest part", "first minute: median part",
                       "minute after: farthest part", "minute after: median part", "from the first load: farthest part",
                       "that part", "minute after: farthest part, but those left alone",
                       "from the first load: farthest part, but those left alone"], "shape"),
        ("The place on the Mun", ["stage", "first minute", "minute after", "since the first load", "situation"],
         "place"),
        ("The robotic parts", ["stage", "part", "title", "position", "target", "since the first load", "locked"],
         "robotics"),
        ("The Suspensions window", ["stage", "pieces", "listed", "suspensions", "too stiff", "too soft",
                                    "icon marked", "warnings on screen"], "window"),
        ("The legs and wheels", ["stage", "piece", "part", "title", "spring", "set", "bar", "compression",
                                 "end-stop"], "legs")]
    for title, headers, key in tables:
        print("## " + title)
        print()
        print(ksptest.table(headers, rows[key]))
        print()
    print("## Left alone")
    print()
    print(ksptest.table(["part", "what", "parts"], [[LEFT_ALONE[page][0], LEFT_ALONE[page][1], len(alone)]]))
    print()
    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    counts = [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in LOG[:-1]]
    print(ksptest.table(["line", "count"], counts + [[LOG[-1][0], len(exceptions(log))]]))


def extract_main(page):
    """The main of a page's extract.py: argv is <raw log> <KSP.log>."""
    extract(sys.argv[1], sys.argv[2], page)


# --- Validating --------------------------------------------------------------------------------------------------

def rows_of(tables, title):
    return tables.get(title, [[]])[0]


def millimetres(cell):
    """A length of a cell, in mm; None when it holds none."""
    return first(cell or "")


def over(number, limit):
    """Whether a number read from a cell is over limit: a cell that holds none is."""
    return number is None or abs(number) > limit


def per_second(cell):
    """A speed of a cell, in mm/s."""
    number = first(cell or "")
    return None if number is None else number if "mm/s" in cell else number * 1000


def check_page(checks, tables, page, limits):
    """The claims of a page, the same for every vessel, with its limits: top_speed (mm/s, from SETTLE_S on), shape
    (mm, the farthest part a minute on and since the first load), slide (mm, the root part since the first load),
    piston (m) and angle (°, each robotic part since the first load, but those of left_alone; swinging, {part: m},
    the pistons with a limit of their own), compression (%, the
    lowest and the highest), and pieces (the pieces of the Suspensions window and those it lists, or None)."""
    vessel = VESSEL[page]
    log = {r["line"]: r["count"] for r in rows_of(tables, "KSP.log")}
    checks.check("KSP.log: Fixed Tuning on once", log.get("Fixed Tuning on") == "1", detail=log.get("Fixed Tuning on"))
    checks.check("KSP.log: 3 flights started (the save, the save made with this mod, the save made again)",
                 log.get("initializing flight mode") == "3", detail=log.get("initializing flight mode"))
    checks.check("KSP.log: no part exploded", log.get("exploded") == "0", detail=log.get("exploded"))
    checks.check("KSP.log: no exception", log.get("exceptions") == "0", detail=log.get("exceptions"))

    parts = rows_of(tables, "The parts and the speed")
    wanted = "%d → %d" % (PARTS[vessel], PARTS[vessel])
    checks.check("all %d parts kept, at every stage" % PARTS[vessel],
                 len(parts) == len(STAGES) and all(r["parts"] == wanted for r in parts),
                 detail="; ".join("%s: %s" % (r["stage"], r["parts"]) for r in parts))
    top = "top speed from %d s" % SETTLE_S
    checks.check("below %d mm/s from %d s on" % (limits["top_speed"], SETTLE_S),
                 parts and not [r for r in parts if over(per_second(r[top]), limits["top_speed"])],
                 detail="; ".join("%s: %s" % (r["stage"], r[top]) for r in parts))

    shape = rows_of(tables, "The shape")
    far = "minute after: farthest part, but those left alone"
    since = "from the first load: farthest part, but those left alone"
    checks.check("shape kept: no part moves more than %d mm against the root, a minute on or since the first load "
                 "(but %s)" % (limits["shape"], LEFT_ALONE[page][1]), len(shape) == len(STAGES) and not [
                     r for r in shape if over(millimetres(r[far]), limits["shape"])
                     or over(millimetres(r[since]), limits["shape"])],
                 detail="; ".join("%s: %s, %s" % (r["stage"], r[far], r[since]) for r in shape))

    place = rows_of(tables, "The place on the Mun")
    checks.check("no slide: the root part within %d mm of where it stood at the first load, landed" % limits["slide"],
                 len(place) == len(STAGES) and not [
                     r for r in place if over(millimetres(r["since the first load"]), limits["slide"])
                     or r["situation"] != "LANDED"],
                 detail="; ".join("%s: %s, %s" % (r["stage"], r["since the first load"], r["situation"])
                                  for r in place))

    robotics = rows_of(tables, "The robotic parts")
    left = {str(p) for p in limits.get("left_alone", ())}
    swinging = {str(p): limit for p, limit in limits.get("swinging", {}).items()}
    moved = [(r["stage"], r["title"], r["since the first load"]) for r in robotics if r["part"] not in left
             and over(first(r["since the first load"]),
                      swinging.get(r["part"], limits["piston"]) if r["since the first load"].endswith(" m")
                      else limits["angle"])]
    checks.check("robotic parts where they were: within %.3f m and %.1f° of the first load%s%s"
                 % (limits["piston"], limits["angle"], " (but %d left alone)" % len(left) if left else "",
                    " (%d swinging: %.3f m)" % (len(swinging), max(swinging.values())) if swinging else ""),
                 len(robotics) == len(ROBOTICS[vessel]) * len(STAGES) and not moved,
                 detail=str(moved) if moved else "%d read" % len(robotics))

    legs = rows_of(tables, "The legs and wheels")
    low, high = limits["compression"]
    out = [(r["stage"], r["part"], r["compression"], r["end-stop"]) for r in legs if r["end-stop"] != "no"
           or first(r["compression"]) is None or not low <= first(r["compression"]) <= high]
    checks.check("every leg and wheel between %d and %d %%, none on its end-stops" % (low, high), legs and not out,
                 detail=str(out) if out else "%d read" % len(legs))

    window = rows_of(tables, "The Suspensions window")
    warned = [(r["stage"], r["too stiff"], r["too soft"]) for r in window
              if r["too stiff"] != "0" or r["too soft"] != "0" or r["icon marked"] != "no"]
    checks.check("no warning in the Suspensions window", len(window) == len(STAGES) and not warned, detail=str(warned))
    if limits.get("pieces"):
        pieces, listed = limits["pieces"]
        checks.check("the Suspensions window: %d pieces, %d listed (those with something to set)" % (pieces, listed),
                     window and all(r["pieces"] == str(pieces) and r["listed"] == str(listed) for r in window),
                     detail="; ".join("%s: %s, %s" % (r["stage"], r["pieces"], r["listed"]) for r in window))


def validate_main(description, page, limits):
    """The main of a page's validate.py: argv is <Markdown of extract.py> --install <install>."""
    import argparse
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(INSTALLS))
    options = parser.parse_args()
    tables = read_markdown(options.markdown)
    checks = ksptest.Checks()
    check_page(checks, tables, page, limits)
    checks.exit()
