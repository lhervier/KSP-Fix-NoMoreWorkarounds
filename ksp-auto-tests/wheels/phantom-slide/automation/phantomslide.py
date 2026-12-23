"""What the scripts of the pages of Phantom Slide share, on top of ksptest.py: the installs, the game and its save, the
crane sampled, the tables and the claims.

Two installs, one game: stock (without this mod) and fix (with it, as installed). The setup of a page sets
logLevel = Debug in the PhantomSlide node.

One save, made on stock, and made again with this mod by _setup/: SuspensionBounce Crane, a crane of 33 t and 112 parts
on six TR-2L wheels, a tanker hanging from it, parked on the Mun, brakes on. Before saving, _setup/ sets its suspensions
as a player does in the Suspensions window: for the mass they carry now (Current). The save keeps that setting, a module
of its own (ModuleSuspensionTuning) that the game leaves alone without this mod.

One page:

    parked-crane        checked: the crane, brakes on, left alone for six minutes

What the scripts read, every second or so (sample_members): the position of the six wheels against the centre of the
Mun, whether their tyre touches the ground and the load on it, the parts of the crane, its mass and its gravity; and
KSP.log, for this fix and the flights started. Then, for ten seconds, at every physics step, the velocity the physics
gives for the body of each wheel and where that body is; and once, the load and the force of each tyre
(suspension_read of KSP Diag - Suspension). Where the crane stands is the middle of its six wheels: its centre of
mass, and its root part, swing with the tanker.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import phantomslide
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
from construction import read_markdown  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "damper-bounce", "automation"))
import damperbounce  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "wheel-creep", "automation"))
from wheelcreep import cell, cross, dot, median, sub, turned  # noqa: E402

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
GROUP_FOLDER = os.path.dirname(AUTOMATION)
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt"}
WITH_THIS_MOD = {"fix"}
GAME = "phantom-slide"
NODE = "PhantomSlide"

CRANE = "parked-crane"
STEPS = [CRANE]
START = {page: "phantom-slide-" + page for page in STEPS}
SAVE_AGAIN = {page: START[page] + "-save-again" for page in STEPS}
FOLDERS = {CRANE: os.path.join(GROUP_FOLDER, "checking", CRANE)}
PROVIDED = {GAME: [os.path.join(FOLDERS[page], START[page] + ".sfs.zip") for page in STEPS]}
SAVES = {page: {install: [SAVE_AGAIN[page]] for install in INSTALLS} for page in STEPS}
GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME)

# The crane of the save: its name, its part count, its six wheels (persistent ids).
VESSEL_NAME = "SuspensionBounce Crane"
PARTS = 112
LANDED = {CRANE: [(VESSEL_NAME, str(PARTS))]}
WHEELS = {CRANE: [1569946399, 546730375, 4013681479, 4065356956, 1467760724, 865044078]}

# Its suspensions: the six wheels, and the four folded legs of the tanker.
SUSPENSIONS = 10
# The two pieces of the vessel in the Suspensions window (the persistent id of their first part), and the clicks that
# set them for the mass they carry now: the crane carries the tanker, which the window counts apart until told so.
TANKER_PIECE = 1539495266
CRANE_PIECE = 3930366204
CLICKS = [(CRANE_PIECE, "carriesParent"), (CRANE_PIECE, "current"), (TANKER_PIECE, "current")]

# How long _setup/ waits for the tanker to stop swinging: 210 s below 0.5 mm/s (2026-12-23).
REST_MAX_S = 300

# The stages of a run: (label, seconds sampled). The tanker swings under the crane during the first.
LOADED = "first 2 minutes"
FIRST = "the next 2 minutes"
SECOND = "the 2 minutes after"
STAGES = [(LOADED, 120), (FIRST, 120), (SECOND, 120)]
# Physics steps between two samples.
INTERVAL = 50
# How long the velocities of the wheels are read, at every physics step, after the last stage.
VELOCITY_SECONDS = 10
# The stretches it is cut into, to tell a velocity that is always off from one that shakes.
WINDOWS = 5
SAMPLES_FILE = "phantom-slide-samples.json"

LOG = [("Phantom Slide on", r"\[NMW/PhantomSlide\] PhantomSlide installed"),
       ("initializing flight mode", r"initializing flight mode")]


def setup_page(description, page):
    """The setup of a page: GROUP.setup_page, then logLevel = Debug in the node of this fix."""
    construction.setup_page(GROUP, description, page, NODE)


# --- Playing -----------------------------------------------------------------------------------------------------

VESSEL = [("body", "mainBody.position"), ("up", "upAxis"), ("north", "north"), ("parts", "parts.Count"),
          ("mass", "totalMass"), ("g", "graviticAcceleration.magnitude")]
WHEEL = [("position", "transform.position"), ("grounded", "Wheel.currentState.grounded"),
         ("load", "Wheel.currentState.hit.force")]


def reads(page):
    """The members sample_members reads: the crane's, then each wheel's (w0_load...)."""
    found = [dict(type="FlightGlobals", member="ActiveVessel." + member, label=name) for name, member in VESSEL]
    for n, part in enumerate(WHEELS[page]):
        found += [dict(type="ModuleWheelBase", member=member, match="part.persistentId=%d" % part,
                       label="w%d_%s" % (n, name)) for name, member in WHEEL]
    return found


def sample(ksp, page, stage, seconds):
    """Samples the crane for seconds; the table goes to the raw log under stage."""
    path = os.path.join(ksp, SAMPLES_FILE)
    ksptest.call("sample_members", reads=reads(page), every="physics", interval=INTERVAL, seconds=seconds,
                 frames=5000, path=path)
    with open(path, encoding="utf-8") as f:
        table = json.load(f)
    os.remove(path)
    ksptest.entry("samples", {"stage": stage, "columns": table["columns"], "rows": table["rows"]})


def read_tyres(ksp, page):
    """Once the crane is as still as it gets: for VELOCITY_SECONDS, at every physics step, the velocity the
    physics gives for the body of each wheel and where its centre of mass is; then the forces of the tyres, as
    KSP Diag - Suspension shows them (suspension_read), and which of its wheels is which."""
    path = os.path.join(ksp, SAMPLES_FILE)
    members = [dict(type="FlightGlobals", member="ActiveVessel." + m, label=m) for m in ("upAxis", "north")]
    for n, part in enumerate(WHEELS[page]):
        members += [dict(type="ModuleWheelBase", member="part.rb." + m, match="part.persistentId=%d" % part,
                         label="w%d_%s" % (n, label))
                    for label, m in (("says", "velocity"), ("place", "worldCenterOfMass"))]
    ksptest.call("sample_members", reads=members, every="physics", interval=1, seconds=VELOCITY_SECONDS, frames=5000,
                 path=path)
    with open(path, encoding="utf-8") as f:
        table = json.load(f)
    os.remove(path)
    ksptest.entry("velocities", {"columns": table["columns"], "rows": table["rows"]})
    ksptest.entry("flight ids", [ksptest.call("get_member", type="ModuleWheelBase", member="part.flightID",
                                              match="part.persistentId=%d" % part) for part in WHEELS[page]])
    ksptest.read("suspension_read")


def load(folder, save):
    """Loads save, the windows of the Diags hidden, sets its suspensions for the mass they carry now, and waits until
    the crane lies still, its tanker too (_setup)."""
    ksptest.read("load_save", folder=folder, save=save)
    ksptest.hide_diag_windows()
    for piece, action in CLICKS:
        answer = ksptest.call("suspension_piece_set", pieceId=piece, action=action)
        ksptest.entry("set", {"piece": piece, "action": action, "result": answer.get("result")})
    ksptest.wait_for_rest(speed=0.0005, hold=10, least=60, most=REST_MAX_S)


def run_main(description, page):
    """The main of a page's run.py: the save loaded, nothing touched; the crane sampled stage after stage."""
    options = GROUP.run_arguments(description, page).parse_args()
    ksp = ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    ksptest.section(page)
    ksptest.read("load_save", folder=folder, save=GROUP.saves[page][options.install][0], brief=True)
    for stage, seconds in STAGES:
        sample(ksp, page, stage, seconds)
    read_tyres(ksp, page)
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

def rows_of(data, wheels):
    """The samples of a stage, as dicts: time, what VESSEL and WHEEL read, the middle of the wheels against the centre
    of the body, how many tyres touch the ground, and the share of the crane's weight its tyres carry."""
    found = []
    for raw in data["rows"]:
        r = dict(zip(data["columns"], raw))
        places = [r.get("w%d_position" % n) for n in range(wheels)]
        if not all(isinstance(p, list) for p in places):
            continue
        r["place"] = sub([sum(p[k] for p in places) / wheels for k in range(3)], r["body"])
        r["on ground"] = sum(1 for n in range(wheels) if r["w%d_grounded" % n] is True)
        weight = (r["mass"] or 0) * (r["g"] or 0)
        r["carried"] = (sum(r["w%d_load" % n] or 0 for n in range(wheels)) / weight) if weight else None
        found.append(r)
    return found


def bearing(vector, up, north):
    """The compass bearing of a vector, in degrees from 0 to 360."""
    return math.degrees(math.atan2(dot(vector, cross(up, north)), dot(vector, north))) % 360


def heading(row):
    """The bearing of one side of the crane, from its first wheel to its third."""
    return bearing(sub(row["w2_position"], row["w0_position"]), row["up"], row["north"])


def flat(vector, up):
    """The part of a vector along the ground."""
    return sub(vector, [dot(vector, up) * x for x in up])


def velocity_rows(data, wheels):
    """A row per wheel, over VELOCITY_SECONDS, sideways (mm/s, towards the middle of the crane when positive): how fast
    the wheel really moves, from where its centre of mass is at the first and the last step; how fast the velocity the
    physics gives for it says it moves, on average; then how far the second is off the first, least and most, averaged
    over each of WINDOWS stretches of time: a wheel that shakes changes its velocity at every step, not that average."""
    steps = [dict(zip(data["columns"], raw)) for raw in data["rows"]]
    a, up = steps[0], steps[0]["upAxis"]
    side = cross(up, flat(sub(a["w%d_place" % (wheels // 2 - 1)], a["w0_place"]), up))
    side = [x / math.sqrt(dot(side, side)) for x in side]
    middle = [sum(a["w%d_place" % n][k] for n in range(wheels)) / wheels for k in range(3)]
    stretches = [steps[k * len(steps) // WINDOWS:(k + 1) * len(steps) // WINDOWS] for k in range(WINDOWS)]
    rows = []
    for n in range(wheels):
        inward = 1000 if dot(sub(middle, a["w%d_place" % n]), side) > 0 else -1000

        def real(some):
            moved = sub(some[-1]["w%d_place" % n], some[0]["w%d_place" % n])
            return inward * dot(moved, side) / (some[-1]["time"] - some[0]["time"])

        def says(some):
            return inward * sum(dot(s["w%d_says" % n], side) for s in some) / len(some)

        off = sorted(says(some) - real(some) for some in stretches)
        rows.append([wheel_name(n, wheels), signed(real(steps)), signed(says(steps)),
                     "%+.2f to %+.2f mm/s" % (off[0], off[-1])])
    return rows


def signed(speed):
    """A speed with its sign, none for one that rounds to zero."""
    return "%+.3f mm/s" % speed if abs(speed) >= 0.0005 else "0.000 mm/s"


def wheel_name(n, wheels):
    """The wheels of one side, then those of the other, each from the same end of the crane."""
    return "%s side, %d" % ("one" if n < wheels // 2 else "other", n % (wheels // 2) + 1)


def tyre_rows(read, ids, wheels):
    """A row per wheel of the crane, from suspension_read: its load, whether its suspension is on its end-stop, the
    force of its tyre and the share of its grip it uses."""
    by = {int(w["partId"]): w for w in read.get("wheels", [])}
    rows = []
    for n in range(wheels):
        w = by.get(int(ids[n]["value"]) if isinstance(ids[n], dict) else int(ids[n]), {})
        force = None if w.get("tireSideKn") is None else math.hypot(w["tireSideKn"], w["tireFwdKn"])
        compression = w.get("compression")
        rows.append([wheel_name(n, wheels), cell(w.get("loadKn"), "%.2f kN"),
                     cell(None if compression is None else compression * 100, "%.0f %%"),
                     {True: "yes", False: "no"}.get(w.get("bottomed"), "not read"), cell(force, "%.2f kN"),
                     cell(w.get("usedPct"), "%.1f %%")])
    return rows


def extract_main(page):
    """The main of a page's extract.py: argv is <raw log> <KSP.log>. The table of the crane, a row per stage, and
    the two of its wheels, which the page shows, then a section the page does not show, for the validation."""
    raw, log = sys.argv[1:3]
    entries = [e for _, es in ksptest.parse_log(raw) for e in es]
    sampled = [e["data"] for e in entries if e["source"] == "samples"]
    last = {e["source"]: e["data"] for e in entries}
    wheels = len(WHEELS[page])
    rows, times = [], []
    for data in sampled:
        found = rows_of(data, wheels)
        if len(found) < 2:
            rows.append([data["stage"]] + ["not read"] * 7)
            times.append([data["stage"], len(found), "0"])
            continue
        a, b = found[0], found[-1]
        seconds = b["time"] - a["time"]
        move = sub(b["place"], a["place"])
        east, north = dot(move, cross(a["up"], a["north"])), dot(move, a["north"])
        moved = 1000 * math.hypot(east, north)
        carried = median([r["carried"] for r in found])
        rows.append([data["stage"], "%.2f mm" % moved, "%.4f mm/s" % (moved / seconds),
                     "%.0f°" % bearing(move, a["up"], a["north"]), cell(turned(heading(a), heading(b)), "%+.4f°"),
                     "%.0f %%" % (100.0 * sum(1 for r in found if r["on ground"] == wheels) / len(found)),
                     cell(None if carried is None else carried * 100, "%.0f %%"), min(r["parts"] for r in found)])
        times.append([data["stage"], len(found), "%.1f" % seconds])
    print("## The crane\n")
    print(ksptest.table(["stage", "moved", "speed", "towards", "turned", "all six tyres on the ground",
                         "weight carried by the tyres", "parts"], rows))
    print("\n## The velocities of the wheels\n")
    print(ksptest.table(["wheel", "really moves sideways", "its velocity says", "off by"],
                        velocity_rows(last["velocities"], wheels) if "velocities" in last else []))
    print("\n## The tyres\n")
    print(ksptest.table(["wheel", "load", "compression", "on its end-stop", "force of the tyre", "grip used"],
                        tyre_rows(last["suspension_read"], last["flight ids"], wheels)
                        if "suspension_read" in last else []))
    print("\n## Validation only\n\n### KSP.log\n")
    print(ksptest.table(["line", "count"], [[n, len(ksptest.log_lines(log, p))] for n, p in LOG]))
    print("\n### Samples\n")
    print(ksptest.table(["stage", "samples", "seconds"], times))


# --- Validating --------------------------------------------------------------------------------------------------

def check_common(checks, tables, install):
    """The claims of every install: this fix on with this mod, absent without it; one flight started at least; every
    stage sampled for the time it lasts."""
    log = {r["line"]: ksptest.number(r["count"]) for r in tables.get("KSP.log", [[]])[0]}
    on = 1 if install in WITH_THIS_MOD else 0
    checks.check("KSP.log: Phantom Slide on %d time(s)" % on, log.get("Phantom Slide on") == on, fix=bool(on),
                 detail="%s" % log.get("Phantom Slide on"))
    checks.check("KSP.log: a flight started", (log.get("initializing flight mode") or 0) >= 1,
                 detail="%s" % log.get("initializing flight mode"))
    sampled = tables.get("Samples", [[]])[0]
    checks.check("%d stages sampled for their time" % len(STAGES), len(sampled) == len(STAGES) and
                 all((ksptest.number(r["seconds"]) or 0) >= s * 0.8 for r, (_, s) in zip(sampled, STAGES)),
                 detail=", ".join("%s: %s s" % (r["stage"], r["seconds"]) for r in sampled))


def validate_main(description, page, validate):
    """The main of a page's validate.py: argv is <Markdown of extract.py> --install <install>. validate checks
    the rows of the table of the crane, by stage, and those of the two tables of its wheels."""
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(INSTALLS))
    options = parser.parse_args()
    tables = read_markdown(options.markdown)
    checks = ksptest.Checks()
    check_common(checks, tables, options.install)
    validate(checks, {r["stage"]: r for r in tables.get("The crane", [[]])[0]},
             tables.get("The velocities of the wheels", [[]])[0], tables.get("The tyres", [[]])[0], options.install)
    checks.exit()


# --- The save made again with this mod (_setup/, construction.py) -------------------------------------------------

# What is taken out of the save: what terrain.py takes out. The setting of the suspensions stays.
terrain_module = construction.terrain_module
read_scene = damperbounce.read_scene
extract_scene = damperbounce.extract_scene
in_save = damperbounce.in_save
SAVED_CLAIM = "the save holds the crane, landed, as the save it started from"


def check_scene(checks, tables, page):
    """The crane loaded."""
    loaded = sorted(r["vessel"] for r in tables.get("Saved again with this mod", [[]])[0])
    checks.check("the crane loaded", loaded == [name for name, _ in LANDED[page]], detail=", ".join(loaded))


def saved_wanted(page):
    """The crane."""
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


def check_files(checks, tables, page):
    """The game's own setting of every suspension unchanged; this mod's, set for the current mass, on each."""
    damperbounce.check_files(checks, tables, page)
    rows = tables.get("Set for the mass they carry", [[]])[0]
    checks.check("the %d suspensions set for the mass they carry now" % SUSPENSIONS,
                 len(rows) == SUSPENSIONS and all(r["set for"] == "current" for r in rows),
                 detail=", ".join("%s: %s t" % (r["set for"], r["mass"]) for r in rows) or "none")
