"""What the scripts of the pages of Terrain Grip share, on top of ksptest.py: the installs, the game and its saves, the
vessel sampled, the tables and the claims.

Two installs, one game: stock (without this mod) and fix (with it, as installed). The setup of a page sets
logLevel = Debug in the TerrainGrip node.

Four saves, made on stock, and made again with this mod by _setup/: a vessel, brakes on, left alone on a slope, and
Valentina on EVA nearby, the active vessel, who must not move:

    TerrainGrip Rocket  6.5 t and 41 parts on four LT-2 landing legs, SAS on, no engine under it, so that only its legs
                        can touch the ground
    TerrainGrip Rover   14 t and 26 parts on six TR-2L wheels, friction left to the game (auto), springs set by hand
                        (3), so that on stock none is on its end-stop: a tyre there does not read its whole load
                        (End-Stop Slide)

Before saving, _setup/ sets the suspensions of the vessel as a player does in the Suspensions window: for the mass they
carry now (Current). The save keeps that setting, a module of its own (ModuleSuspensionTuning) that the game leaves
alone without this mod.

Four pages, all checked:

    legs-on-grass       the rocket on a grassy slope of Kerbin
    legs-on-ice         the rocket on a slope of Vall, which is ice, as steep
    rover-on-the-mun    the rover on a slope of the Mun, regolith
    rover-on-ice        the rover on the slope of Vall where the rocket stands

What the scripts read, ten times a second (sample_members): the position of the legs or wheels and of Valentina against
the centre of the body, whether each touches the ground and the load on it, the parts of the vessel, its mass and its
gravity; once per load, the slope of the ground under it (get_terrain); and KSP.log, for this fix, what it says each leg
or wheel stands on, and the flights started. Where the vessel stands is the middle of its legs or wheels.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import terraingrip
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
import wheelcreep  # noqa: E402
from wheelcreep import median, sub  # noqa: E402

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
GROUP_FOLDER = os.path.dirname(AUTOMATION)
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt"}
WITH_THIS_MOD = {"fix"}
GAME = "terrain-grip"
NODE = "TerrainGrip"

GRASS, ICE, MUN, ROVER_ICE = "legs-on-grass", "legs-on-ice", "rover-on-the-mun", "rover-on-ice"
STEPS = [GRASS, ICE, MUN, ROVER_ICE]
# The pages where the vessel does not stop with this mod: ice.
ON_ICE = {ICE, ROVER_ICE}
START = {page: "terrain-grip-" + page for page in STEPS}
SAVE_AGAIN = {page: START[page] + "-save-again" for page in STEPS}
FOLDERS = {page: os.path.join(GROUP_FOLDER, "checking", page) for page in STEPS}
PROVIDED = {GAME: [os.path.join(FOLDERS[page], START[page] + ".sfs.zip") for page in STEPS]}
SAVES = {page: {install: [SAVE_AGAIN[page]] for install in INSTALLS} for page in STEPS}
GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME)

# The vessels of the saves: their names, their part counts, and the persistent ids of the parts the scripts read (core:
# one part, to read the vessel through; feet: the legs or the wheels).
ROCKET = dict(name="TerrainGrip Rocket", parts=41, core=2093774059,
              feet=[3375954687, 4197407650, 983806474, 3315302192])
ROVER = dict(name="TerrainGrip Rover", parts=26, core=1373349996,
             feet=[2354308804, 4203441213, 2708989852, 2257907680, 333027746, 4146954288])
VESSELS = {GRASS: ROCKET, ICE: ROCKET, MUN: ROVER, ROVER_ICE: ROVER}
KERBAL, KERBAL_PART = "Valentina Kerman", 3392094210
LANDED = {page: [(v["name"], str(v["parts"])), (KERBAL, "1")] for page, v in VESSELS.items()}

# A run: the save loaded LOADS times, the vessel followed for SECONDS each time, one physics step out of INTERVAL.
LOADS = 2
SECONDS = 60
INTERVAL = 5
# The table of a load, step by step, has a row every EVERY_S seconds.
EVERY_S = 10
SAMPLES_FILE = "terrain-grip-samples.json"

# What this fix writes when a leg or a wheel finds what it stands on (logLevel = Debug), by page.
STANDS_ON = {
    GRASS: ("a leg stands on soil of Kerbin", r"a metal, on the terrain of Kerbin, biome [^:]+: soil: grip"),
    ICE: ("a leg stands on ice of Vall", r"a metal, on the terrain of Vall, biome [^:]+: ice: grip"),
    MUN: ("a tyre stands on regolith of the Mun", r"a tyre, on the terrain of Mun, biome [^:]+: regolith: grip"),
    ROVER_ICE: ("a tyre stands on ice of Vall", r"a tyre, on the terrain of Vall, biome [^:]+: ice: grip")}
LOG = [("Terrain Grip on", r"\[NMW/TerrainGrip\] Terrain grip installed"),
       ("initializing flight mode", r"initializing flight mode")]


def setup_page(description, page):
    """The setup of a page: GROUP.setup_page, then logLevel = Debug in the node of this fix."""
    construction.setup_page(GROUP, description, page, NODE)


# --- Playing -----------------------------------------------------------------------------------------------------

VESSEL = [("body", "vessel.mainBody.position"), ("parts", "vessel.parts.Count"), ("mass", "vessel.totalMass"),
          ("g", "vessel.graviticAcceleration.magnitude")]
FOOT = [("position", "transform.position"), ("grounded", "Wheel.currentState.grounded"),
        ("load", "Wheel.currentState.hit.force")]


def reads(page):
    """The members sample_members reads: the vessel's, Valentina's position, then each leg's or wheel's (l0_load...)."""
    core = "persistentId=%d" % VESSELS[page]["core"]
    found = [dict(type="Part", member=member, match=core, label=name) for name, member in VESSEL]
    found.append(dict(type="Part", member="transform.position", match="persistentId=%d" % KERBAL_PART, label="kerbal"))
    for n, part in enumerate(VESSELS[page]["feet"]):
        found += [dict(type="ModuleWheelBase", member=member, match="part.persistentId=%d" % part,
                       label="l%d_%s" % (n, name)) for name, member in FOOT]
    return found


def sample(ksp, page, load_number):
    """Samples the vessel for SECONDS; the table goes to the raw log under the number of the load."""
    path = os.path.join(ksp, SAMPLES_FILE)
    ksptest.call("sample_members", reads=reads(page), every="physics", interval=INTERVAL, seconds=SECONDS, frames=5000,
                 path=path)
    with open(path, encoding="utf-8") as f:
        table = json.load(f)
    os.remove(path)
    ksptest.entry("samples", {"load": load_number, "columns": table["columns"], "rows": table["rows"]})


def read_slope(page, load_number):
    """The slope of the ground under the vessel, to the raw log."""
    core = "persistentId=%d" % VESSELS[page]["core"]
    where = {name: ksptest.call("get_member", type="Part", member="vessel." + name, match=core)
             for name in ("latitude", "longitude")}
    where = {name: v["value"] if isinstance(v, dict) else v for name, v in where.items()}
    ksptest.entry("terrain", dict(ksptest.call("get_terrain", **where), load=load_number))


def load(folder, save):
    """Loads save, makes the rocket or the rover the active vessel, sets its suspensions for the mass they carry now,
    gives Valentina the focus back, and waits until both lie still; on the ice, where the vessel slides on with this
    mod, until Valentina does (_setup)."""
    page = next(p for p in STEPS if START[p] == save)
    ksptest.read("load_save", folder=folder, save=save)
    ksptest.hide_diag_windows()
    ksptest.call("switch_vessel", vessel=VESSELS[page]["name"])
    for piece in ksptest.call("suspension_pieces_read")["pieces"]:
        answer = ksptest.call("suspension_piece_set", pieceId=piece["id"], action="current")
        ksptest.entry("set", {"piece": piece["id"], "action": "current", "result": answer.get("result")})
    ksptest.call("switch_vessel", vessel=KERBAL)
    ids = None
    if page in ON_ICE:
        ids = [v["id"] for v in ksptest.call("list_vessels", loaded=True) if v["name"] == KERBAL]
    ksptest.wait_for_rest(speed=0.005, least=10, most=120, ids=ids)


def run_main(description, page):
    """The main of a page's run.py: the save loaded, nothing touched, the vessel sampled; LOADS times."""
    options = GROUP.run_arguments(description, page).parse_args()
    ksp = ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    ksptest.section(page)
    for n in range(1, LOADS + 1):
        ksptest.read("load_save", folder=folder, save=GROUP.saves[page][options.install][0], brief=True)
        read_slope(page, n)
        sample(ksp, page, n)
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

def rows_of(data):
    """The samples of a load, as dicts: what reads() reads; slid, how far the middle of the legs or wheels is from where
    it was at the first sample, against the centre of the body, and walked, the same for Valentina (m); on ground, how
    many legs or wheels touch the ground; carried, the share of the vessel's weight they carry."""
    found = []
    feet = range(sum(1 for column in data["columns"] if column.endswith("_load")))
    for raw in data["rows"]:
        r = dict(zip(data["columns"], raw))
        middle = [sum(r["l%d_position" % n][k] for n in feet) / len(feet) for k in range(3)]
        r["place"], r["kerbal place"] = sub(middle, r["body"]), sub(r["kerbal"], r["body"])
        first = found[0] if found else r
        r["slid"] = math.dist(r["place"], first["place"])
        r["walked"] = math.dist(r["kerbal place"], first["kerbal place"])
        r["on ground"] = sum(1 for n in feet if r["l%d_grounded" % n] is True)
        r["carried"] = sum(r["l%d_load" % n] or 0 for n in feet) / (r["mass"] * r["g"])
        found.append(r)
    return found


def speed_at_end(rows, seconds=5):
    """How fast the vessel moves over the last seconds, from where it was and where it is (m/s)."""
    before = next(r for r in rows if r["time"] >= rows[-1]["time"] - seconds)
    return math.dist(rows[-1]["place"], before["place"]) / (rows[-1]["time"] - before["time"])


SLID = "slid in %d s" % SECONDS
COLUMNS = ["load", "slope", SLID, "speed at the end", "weight carried", "on the ground at the end", "Valentina moved",
           "parts"]


def extract_main(page):
    """The main of a page's extract.py: argv is <raw log> <KSP.log>. The table of the loads and the slide step by step,
    which the page shows, then a section the page does not show, for the validation."""
    raw, log = sys.argv[1:3]
    entries = [e for _, es in ksptest.parse_log(raw) for e in es]
    slopes = {e["data"]["load"]: e["data"]["slope"] for e in entries if e["source"] == "terrain"}
    loads = [(e["data"]["load"], rows_of(e["data"])) for e in entries if e["source"] == "samples"]
    print("## The vessel\n")
    print(ksptest.table(COLUMNS, [
        [n, "%.1f°" % slopes[n], "%.3f m" % rows[-1]["slid"], "%.4f m/s" % speed_at_end(rows),
         "%.0f %%" % (100 * median([r["carried"] for r in rows])), rows[-1]["on ground"],
         "%.3f m" % max(r["walked"] for r in rows), min(r["parts"] for r in rows)] for n, rows in loads]))
    print("\n## Step by step\n")
    steps = []
    for after in range(EVERY_S, SECONDS + 1, EVERY_S):
        at = [next((r for r in rows if r["time"] - rows[0]["time"] >= after - 0.2), None) for _, rows in loads]
        steps.append(["%d s" % after] + ["not read" if r is None else "%.3f m" % r["slid"] for r in at])
    print(ksptest.table(["after"] + ["load %d: slid by" % n for n, _ in loads], steps))
    print("\n## Validation only\n\n### KSP.log\n")
    print(ksptest.table(["line", "count"],
                        [[n, len(ksptest.log_lines(log, p))] for n, p in LOG + [STANDS_ON[page]]]))
    print("\n### Samples\n")
    print(ksptest.table(["load", "samples", "seconds"],
                        [[n, len(rows), "%.1f" % (rows[-1]["time"] - rows[0]["time"])] for n, rows in loads]))


# --- Validating --------------------------------------------------------------------------------------------------

def check_common(checks, tables, page, install):
    """The claims of every install: this fix on with this mod, which tells what the legs or wheels stand on, absent
    without it; a flight started per load; every load sampled for its time; the vessel whole, on all its legs or
    wheels, which carry all its weight; Valentina where she was."""
    vessel = VESSELS[page]
    feet = len(vessel["feet"])
    log = {r["line"]: ksptest.number(r["count"]) for r in tables.get("KSP.log", [[]])[0]}
    on = 1 if install in WITH_THIS_MOD else 0
    checks.check("KSP.log: Terrain Grip on %d time(s)" % on, log.get("Terrain Grip on") == on, fix=bool(on),
                 detail="%s" % log.get("Terrain Grip on"))
    if on:
        line = STANDS_ON[page][0]
        checks.check("KSP.log: %s, for each" % line, (log.get(line) or 0) >= feet, fix=True,
                     detail="%s" % log.get(line))
    checks.check("KSP.log: %d flights started at least" % LOADS, (log.get("initializing flight mode") or 0) >= LOADS,
                 detail="%s" % log.get("initializing flight mode"))
    sampled = tables.get("Samples", [[]])[0]
    checks.check("%d loads sampled for their time" % LOADS, len(sampled) == LOADS and
                 all((ksptest.number(r["seconds"]) or 0) >= SECONDS * 0.95 for r in sampled),
                 detail=", ".join("%s: %s s" % (r["load"], r["seconds"]) for r in sampled))
    rows = tables.get("The vessel", [[]])[0]
    every(checks, rows, "it keeps its %d parts" % vessel["parts"], "parts", lambda v: v == vessel["parts"])
    every(checks, rows, "its %d legs or wheels are on the ground at the end" % feet, "on the ground at the end",
          lambda v: v == feet)
    every(checks, rows, "they carry all its weight, the slope aside", "weight carried", lambda v: 95 <= v <= 101)
    every(checks, rows, "Valentina does not move by more than 5 cm", "Valentina moved", lambda v: v <= 0.05)


def every(checks, rows, claim, column, holds, fix=False):
    """A claim on a column of the table of the vessel, that every load must hold."""
    values = [construction.first(r.get(column)) for r in rows]
    checks.check(claim, len(values) == LOADS and all(v is not None and holds(v) for v in values), fix=fix,
                 detail=", ".join("%s: %s" % (r.get("load"), r.get(column)) for r in rows))


def check_slides(checks, rows, fix=False):
    """The vessel slides by more than 5 m in a minute, and still slides at the end."""
    every(checks, rows, "it slides by more than 5 m", SLID, lambda v: v > 5, fix)
    every(checks, rows, "it still slides at the end", "speed at the end", lambda v: v > 0.05, fix)


def check_holds(checks, rows, most, fix=False):
    """The vessel moves by less than most (m) in a minute, and lies still at the end."""
    every(checks, rows, "it moves by less than %g m" % most, SLID, lambda v: v < most, fix)
    every(checks, rows, "it lies still at the end", "speed at the end", lambda v: v < 0.002, fix)


def validate_main(description, page, validate):
    """The main of a page's validate.py: argv is <Markdown of extract.py> --install <install>. validate checks the rows
    of the table of the vessel."""
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(INSTALLS))
    options = parser.parse_args()
    tables = read_markdown(options.markdown)
    checks = ksptest.Checks()
    check_common(checks, tables, page, options.install)
    validate(checks, tables.get("The vessel", [[]])[0], options.install)
    checks.exit()


# --- The saves made again with this mod (_setup/, construction.py) ------------------------------------------------

# What is taken out of the save: what terrain.py takes out. The setting of the suspensions stays.
terrain_module = construction.terrain_module
read_scene = damperbounce.read_scene
extract_scene = damperbounce.extract_scene
in_save = damperbounce.in_save
SAVED_CLAIM = "the save holds the vessel and Valentina, landed, as the save it started from"


def check_scene(checks, tables, page):
    """The vessel and Valentina loaded."""
    loaded = sorted(r["vessel"] for r in tables.get("Saved again with this mod", [[]])[0])
    checks.check("the vessel and Valentina loaded", loaded == sorted(name for name, _ in LANDED[page]),
                 detail=", ".join(loaded))


def saved_wanted(page):
    """The vessel and Valentina."""
    return LANDED[page]


read_files = wheelcreep.read_files
extract_files = wheelcreep.extract_files


def check_files(checks, tables, page):
    """The game's own setting of every leg or wheel unchanged; this mod's, set for the current mass, on each."""
    wheelcreep.check_tuned(checks, tables, page, len(VESSELS[page]["feet"]))
