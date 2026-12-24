"""What the scripts of the pages of Tyre Lag share, on top of ksptest.py: the installs, the game and its save, the
piston, the probe sampled, the tables and the claims.

Two installs, one game: stock (without this mod) and fix (with it, as installed). The setup of a page sets
logLevel = Debug in the TyreLag node.

One save, made on stock, and made again with this mod by _setup/: TyreLag Probe, a probe of 0.54 t on three LT-05
legs, and next to it TyreLag Pusher, a full tank lying on the grass near the KSC, which carries a piston pointed at the
probe. Before saving, _setup/ sets the suspensions of the probe as a player does in the Suspensions window: for the mass
they carry now (Current). The save keeps that setting, a module of its own (ModuleSuspensionTuning) that the game leaves
alone without this mod.

One page:

    struck-probe        checked: the piston sent out, the probe struck from the side

What the scripts read, at every physics step (sample_members): where the probe is, how fast it moves and how far it
leans; for each leg, whether its tyre touches the ground, where, and the force of its tyre; and KSP.log, for this fix
and the flights started.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import tyrelag
"""
import argparse
import json
import math
import os
import sys
import threading

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "construction"))
import construction  # noqa: E402
from construction import read_markdown  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "damper-bounce", "automation"))
import damperbounce  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "wheel-creep", "automation"))
import wheelcreep  # noqa: E402
from wheelcreep import dot, sub  # noqa: E402

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
GROUP_FOLDER = os.path.dirname(AUTOMATION)
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt"}
WITH_THIS_MOD = {"fix"}
GAME = "tyre-lag"
NODE = "TyreLag"

PROBE = "struck-probe"
STEPS = [PROBE]
START = {page: "tyre-lag-" + page for page in STEPS}
SAVE_AGAIN = {page: START[page] + "-save-again" for page in STEPS}
FOLDERS = {PROBE: os.path.join(GROUP_FOLDER, "checking", PROBE)}
PROVIDED = {GAME: [os.path.join(FOLDERS[page], START[page] + ".sfs.zip") for page in STEPS]}
SAVES = {page: {install: [SAVE_AGAIN[page]] for install in INSTALLS} for page in STEPS}
GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME)

# The craft of the save: their names, their part counts, and the persistent ids of the parts the scripts work or read.
PROBE_NAME, PUSHER_NAME = "TyreLag Probe", "TyreLag Pusher"
PARTS = 6
LANDED = {PROBE: [(PROBE_NAME, str(PARTS)), (PUSHER_NAME, "5")]}
CORE = 929008244
LEGS = [749513586, 1180879122, 4027944517]
TANK, PISTON, PLATE = 391100001, 391100003, 391100004

# The blows, each on the save just loaded: (label, the speed set in the piston's window, m/s; None: the save's, 4).
BLOWS = [("4 m/s, first", None), ("4 m/s, second", None), ("4 m/s, third", None), ("10 m/s", 10)]
# The travel of the piston the save allows: the probe is struck 40 cm before its end.
EXTENSION = 2.6
# Before the blow, the probe left alone; then how long it is sampled, the piston sent out after WARNING seconds.
SETTLE_S = 6
# On stock, the probe springs up as the save loads, and falls over in 4 loads out of 10 (2026-12-23): the save is
# loaded again until the probe stands, leaning by less than STANDS degrees, LOADS_MAX times at most.
STANDS = 10
LOADS_MAX = 12
SECONDS = 8
WARNING_S = 0.5
SAMPLES_FILE = "tyre-lag-samples.json"

# Read from the samples: the blow, when the probe moves faster than STRUCK (m/s); the peak of the tyre force, sought in
# the PEAK_S that follow; the probe at rest, once it never moves faster than STILL (m/s) again.
STRUCK = 0.3
PEAK_S = 1.0
STILL = 0.05

LOG = [("Tyre Lag on", r"\[NMW/TyreLag\] TyreLag installed"),
       ("initializing flight mode", r"initializing flight mode")]


def setup_page(description, page):
    """The setup of a page: GROUP.setup_page, then logLevel = Debug in the node of this fix."""
    construction.setup_page(GROUP, description, page, NODE)


# --- Playing -----------------------------------------------------------------------------------------------------

def reads():
    """The members sample_members reads: the probe's, the pusher's, then each leg's (l0_force...)."""
    found = [dict(type="Part", member=member, match="persistentId=%d" % part, label=label) for label, part, member in (
        ("place", CORE, "transform.position"), ("top", CORE, "transform.up"), ("velocity", CORE, "rb.velocity"),
        ("parts", CORE, "vessel.parts.Count"), ("tank", TANK, "transform.position"),
        ("plate", PLATE, "transform.position"))]
    found.append(dict(type="FlightGlobals", member="ActiveVessel.upAxis", label="up"))
    for n, part in enumerate(LEGS):
        found += [dict(type="ModuleWheelBase", member="Wheel.currentState." + member,
                       match="part.persistentId=%d" % part, label="l%d_%s" % (n, label))
                  for label, member in (("grounded", "grounded"), ("contact", "hit.point"), ("force", "tireForce"))]
    return found


def leaning():
    """The angle of the probe with the vertical, in degrees."""
    top = ksptest.call("get_member", type="Part", member="transform.up", match="persistentId=%d" % CORE)
    up = ksptest.call("get_member", type="FlightGlobals", member="ActiveVessel.upAxis")
    top, up = ([v.get("value", v)[k] for k in "xyz"] for v in (top, up))
    return math.degrees(math.acos(max(-1, min(1, dot(top, up)))))


def load_standing(folder, save, label):
    """Loads save and leaves the probe alone for SETTLE_S, again until it stands. Each load goes to the raw log, with
    the lean of the probe."""
    for _ in range(LOADS_MAX):
        ksptest.read("load_save", folder=folder, save=save, brief=True)
        ksptest.wait(SETTLE_S)
        leans = leaning()
        ksptest.entry("loaded", {"blow": label, "leans": leans})
        if leans < STANDS:
            return
    raise RuntimeError("the probe fell over in each of %d loads" % LOADS_MAX)


def strike(ksp, label, speed):
    """Opens the piston's window, sets its speed when given one, and sends it out; the probe is sampled at every
    physics step from just before. The table goes to the raw log under label."""
    ksptest.call("part_menu", action="open", part=PISTON)
    if speed is not None:
        ksptest.call("set_part_menu_value", part=PISTON, field="traverseVelocity", value=speed)
    path = os.path.join(ksp, SAMPLES_FILE)
    failed = []

    def sample():
        try:
            ksptest.call("sample_members", reads=reads(), every="physics", seconds=SECONDS, frames=5000, path=path)
        except Exception as e:  # noqa: BLE001 - raised again below, in the main thread
            failed.append(e)

    sampling = threading.Thread(target=sample)
    sampling.start()
    ksptest.wait(WARNING_S)
    ksptest.call("set_part_menu_value", part=PISTON, field="targetExtension", value=EXTENSION)
    sampling.join()
    if failed:
        raise failed[0]
    with open(path, encoding="utf-8") as f:
        table = json.load(f)
    os.remove(path)
    ksptest.entry("samples", {"blow": label, "columns": table["columns"], "rows": table["rows"]})


def load(folder, save):
    """Loads save, makes the probe the active vessel, sets its suspensions for the mass they carry now, gives the pusher
    the focus back, and waits until both lie still (_setup)."""
    ksptest.read("load_save", folder=folder, save=save)
    ksptest.hide_diag_windows()
    ksptest.wait_for_rest(speed=0.005, least=10, most=120)  # the game refuses to leave a vessel that moves
    ksptest.call("switch_vessel", vessel=PROBE_NAME)
    for piece in ksptest.call("suspension_pieces_read")["pieces"]:
        answer = ksptest.call("suspension_piece_set", pieceId=piece["id"], action="current")
        ksptest.entry("set", {"piece": piece["id"], "action": "current", "result": answer.get("result")})
    ksptest.wait_for_rest(speed=0.005, least=10, most=120)
    ksptest.call("switch_vessel", vessel=PUSHER_NAME)
    ksptest.wait_for_rest(speed=0.005, least=10, most=120)


def run_main(description, page):
    """The main of a page's run.py: for each blow, the save loaded until the probe stands, the piston sent out."""
    options = GROUP.run_arguments(description, page).parse_args()
    ksp = ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    ksptest.section(page)
    for label, speed in BLOWS:
        load_standing(folder, GROUP.saves[page][options.install][0], label)
        strike(ksp, label, speed)
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

def rows_of(data):
    """The samples of a blow, as dicts: what reads() reads; away, how far the feet slid along the blow, the mean over
    the legs on the ground (None when none is); force, the sum of the forces of the tyres on the ground (kN); leans, the
    angle of the probe with the vertical; along, the speed of its core along the blow. The blow goes from the tank to
    its plate, along the ground."""
    rows = [dict(zip(data["columns"], raw)) for raw in data["rows"]]
    first = rows[0]
    axis = sub(first["plate"], first["tank"])
    axis = sub(axis, [dot(axis, first["up"]) * x for x in first["up"]])
    axis = [x / math.sqrt(dot(axis, axis)) for x in axis]
    for r in rows:
        on = [n for n in range(len(LEGS)) if r["l%d_grounded" % n] is True]
        origin = sub(r["tank"], first["tank"])  # the origin of the scene may shift; the tank does not move
        slid = [dot(sub(sub(r["l%d_contact" % n], first["l%d_contact" % n]), origin), axis) for n in on]
        r["away"] = sum(slid) / len(slid) if slid else None
        r["force"] = sum(math.hypot(*r["l%d_force" % n][:2]) for n in on)
        r["leans"] = math.degrees(math.acos(max(-1, min(1, dot(r["top"], r["up"])))))
        r["along"] = dot(r["velocity"], axis)
    return rows


def blow_row(data):
    """The row of a blow in the table of the page."""
    rows = rows_of(data)
    hit = next((i for i, r in enumerate(rows) if r["along"] > STRUCK), None)
    if hit is None:
        return [data["blow"], "%.1f°" % rows[0]["leans"]] + ["not struck"] * 9
    start, after = rows[hit]["time"], rows[hit:]
    peak = max((r for r in after if r["time"] - start <= PEAK_S), key=lambda r: r["force"])
    feet = [r for r in after if r["away"] is not None]
    farthest = max(feet, key=lambda r: r["away"])
    back = min(r["away"] for r in feet if r["time"] >= farthest["time"])
    moving = [r["time"] for r in after if math.sqrt(dot(r["velocity"], r["velocity"])) > STILL]
    last = rows[-1]
    return [data["blow"], "%.1f°" % rows[0]["leans"], "%.1f m/s" % max(r["along"] for r in after),
            "%.1f kN" % peak["force"], "%.2f s" % (peak["time"] - start), "%.2f m" % farthest["away"],
            "%.2f m" % (farthest["away"] - back), "%.1f s" % (moving[-1] - start),
            "%.0f°" % max(r["leans"] for r in after), "%.0f°" % last["leans"], last["parts"]]


COLUMNS = ["blow", "leans before", "speed it takes", "tyre force at most", "reached after", "feet slide by",
           "then come back by", "moves for", "leans by at most", "leans at the end", "parts"]


def extract_main(page):
    """The main of a page's extract.py: argv is <raw log> <KSP.log>. The table of the blows, which the page shows, how
    the first one goes, then a section the page does not show, for the validation."""
    raw, log = sys.argv[1:3]
    entries = [e for _, es in ksptest.parse_log(raw) for e in es]
    sampled = [e["data"] for e in entries if e["source"] == "samples"]
    loaded = [e["data"] for e in entries if e["source"] == "loaded"]
    print("## The blows\n")
    print(ksptest.table(COLUMNS, [blow_row(data) for data in sampled]))
    print("\n## The first blow, step by step\n")
    steps = []
    if sampled:
        rows = rows_of(sampled[0])
        hit = next((i for i, r in enumerate(rows) if r["along"] > STRUCK), 0)
        for tenth in range(0, 21):
            r = next((r for r in rows[hit:] if r["time"] - rows[hit]["time"] >= tenth / 10 - 0.005), None)
            if r:
                steps.append(["%.1f s" % (tenth / 10), "%.1f kN" % r["force"],
                              "in the air" if r["away"] is None else "%.2f m" % r["away"],
                              "%+.2f m/s" % r["along"], "%.0f°" % r["leans"]])
    print(ksptest.table(["after the blow", "tyre force", "feet slid by", "speed of the probe", "leans"], steps))
    print("\n## Validation only\n\n### KSP.log\n")
    print(ksptest.table(["line", "count"], [[n, len(ksptest.log_lines(log, p))] for n, p in LOG]))
    print("\n### The loads\n")
    print(ksptest.table(["loads", "the probe fell over"], [[len(loaded), sum(l["leans"] >= STANDS for l in loaded)]]))
    print("\n### Samples\n")
    print(ksptest.table(["blow", "samples", "seconds"],
                        [[d["blow"], len(d["rows"]), "%.1f" % (rows_of(d)[-1]["time"] - rows_of(d)[0]["time"])]
                         for d in sampled]))


# --- Validating --------------------------------------------------------------------------------------------------

def check_common(checks, tables, install):
    """The claims of every install: this fix on with this mod, absent without it; a flight started per blow; every blow
    sampled for the time it lasts."""
    log = {r["line"]: ksptest.number(r["count"]) for r in tables.get("KSP.log", [[]])[0]}
    on = 1 if install in WITH_THIS_MOD else 0
    checks.check("KSP.log: Tyre Lag on %d time(s)" % on, log.get("Tyre Lag on") == on, fix=bool(on),
                 detail="%s" % log.get("Tyre Lag on"))
    checks.check("KSP.log: %d flights started at least" % len(BLOWS),
                 (log.get("initializing flight mode") or 0) >= len(BLOWS),
                 detail="%s" % log.get("initializing flight mode"))
    sampled = tables.get("Samples", [[]])[0]
    checks.check("%d blows sampled for their time" % len(BLOWS), len(sampled) == len(BLOWS) and
                 all((ksptest.number(r["seconds"]) or 0) >= SECONDS * 0.8 for r in sampled),
                 detail=", ".join("%s: %s s" % (r["blow"], r["seconds"]) for r in sampled))


def validate_main(description, page, validate):
    """The main of a page's validate.py: argv is <Markdown of extract.py> --install <install>. validate checks
    the rows of the table of the blows, by blow."""
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(INSTALLS))
    options = parser.parse_args()
    tables = read_markdown(options.markdown)
    checks = ksptest.Checks()
    check_common(checks, tables, options.install)
    validate(checks, {r["blow"]: r for r in tables.get("The blows", [[]])[0]}, options.install)
    checks.exit()


# --- The save made again with this mod (_setup/, construction.py) -------------------------------------------------

# What is taken out of the save: what terrain.py takes out. The setting of the suspensions stays.
terrain_module = construction.terrain_module
read_scene = damperbounce.read_scene
extract_scene = damperbounce.extract_scene
in_save = damperbounce.in_save
SAVED_CLAIM = "the save holds the probe and the pusher, landed, as the save it started from"


def check_scene(checks, tables, page):
    """The probe and the pusher loaded."""
    loaded = sorted(r["vessel"] for r in tables.get("Saved again with this mod", [[]])[0])
    checks.check("the probe and the pusher loaded", loaded == sorted(name for name, _ in LANDED[page]),
                 detail=", ".join(loaded))


def saved_wanted(page):
    """The probe and the pusher."""
    return LANDED[page]


read_files = wheelcreep.read_files
extract_files = wheelcreep.extract_files


def check_files(checks, tables, page):
    """The game's own setting of every suspension unchanged; this mod's, set for the current mass, on each leg."""
    wheelcreep.check_tuned(checks, tables, page, len(LEGS))
