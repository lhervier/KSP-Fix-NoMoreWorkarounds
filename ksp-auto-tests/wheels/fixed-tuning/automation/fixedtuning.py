"""What the scripts of the pages of Fixed Tuning share, on top of ksptest.py: the installs, the game, its craft and its
saves, the gestures of the pages, the vessel and its wheels sampled at every other physics step, the tables and the
claims.

Two installs, one game: stock (without this mod) and fix (with it, as installed). Both play the sandbox game
fixed-tuning. loaded-in-flight, whose plane an autopilot lands, has two of its own, the same with MechJeb: mechjeb-stock
and mechjeb-fix. This mod is checked whole: no install turns one of its fixes off; its settings are left as they are.

A craft and three saves, all made without this mod, their suspensions in automatic: with this mod, the fix sets them in
automatic at the first physics step that sees them, for the mean mass of their piece; without it, the game does.

    fixed-tuning-probe.craft        an OKTO2 probe core on three LT-05 micro landing struts, about 100 kg
    fixed-tuning-rover-eve          a rover of a quarter of a ton on four RoveMax S2 wheels at rest on Eve; made
                                    again with this mod by _setup/ (fixed-tuning-rover-eve-save-again), which both
                                    installs load
    fixed-tuning-tank-graze         an FL-T400 tank standing on the runway, docked by a pair of Clamp-O-Tron Jr. ports
                                    to a probe of about 400 kg with an F-12 rotation servo (Breaking Ground) and an LT-2
                                    landing leg on it; loaded as made: the game docks the two again as the save loads,
                                    and a save made again would hold one vessel where this one holds two
    fixed-tuning-loaded-in-flight   the Aeris 3A, a plane of the game of 5.5 t on three LY-10 landing gears, in the air
                                    13 km from the runway of the space centre; made with MechJeb, and loaded as made: a
                                    save made again would hold a plane further on

Four checked pages, played on stock and with this mod:

    probe           the probe launched onto the runway from the SPH, sampled for 20 s
    rover-eve       the rover loaded on Eve, sampled for 30 s
    tank-graze      the two vessels undocked, the probe switched to, its servo turned to 179 degrees: the leg swings
                    until its foot meets the side of the tank; sampled for 8 s, ten trials in a row, the save loaded
                    before each
    loaded-in-flight    the plane landed on the runway by MechJeb's autoland (autoland.py), sampled for 45 s from 100 m
                    of altitude down

Four Features pages, what this mod adds to the game, played with this mod only (stock has nothing of it), all on the
rover of rover-eve as saved again:

    level           its springs made too stiff, then Level on the ground in its Suspensions window
    warnings        too stiff, then too soft, then set for its mass: the warning on screen and on the toolbar icon
    ramp            its springs raised from 29 to 600 kN/m at once: the wheel's spring read at every physics step
    by-hand         one wheel's spring set in its part's window

What the scripts read: the active vessel at every other physics step (sample_members): its speed over the ground (the
navball's), its vertical speed, its parts, and of each leg or wheel whether it touches the ground and how deep its
suspension is; the plane and its landing gears at every physics step (autoland.py); KSP.log, for this mod and the
suspensions it sets, the parts that explode and each load of a save.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import fixedtuning
    from fixedtuning import ksptest
"""
import json
import math
import os
import statistics
import sys
import threading

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
import autoland  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "construction"))
import construction  # noqa: E402
from construction import read_markdown, first  # noqa: E402,F401
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "damper-bounce", "automation"))
import damperbounce  # noqa: E402

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
GROUP_FOLDER = os.path.dirname(AUTOMATION)
MECHJEB_STOCK, MECHJEB_FIX = "mechjeb-stock", "mechjeb-fix"
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt", MECHJEB_STOCK: "mods-mechjeb-stock.txt",
            MECHJEB_FIX: "mods-mechjeb-fix.txt"}
WITH_THIS_MOD = {"fix", MECHJEB_FIX}
GAME = "fixed-tuning"

# The pages; rover-eve, tank-graze and loaded-in-flight load a save each, probe launches a craft.
PROBE, ROVER, TANK, PLANE = "probe", "rover-eve", "tank-graze", "loaded-in-flight"
PAGES = (PROBE, ROVER, TANK, PLANE)
# Each save made on stock (the starting point); the rover's is made again by _setup/setup.py with this mod, which both
# installs load. The tank's and the plane's are loaded as made (see above).
START = {ROVER: "fixed-tuning-" + ROVER, TANK: "fixed-tuning-" + TANK,
         PLANE: "fixed-tuning-" + PLANE}
SAVE_AGAIN = {ROVER: START[ROVER] + "-save-again"}
FOLDERS = {page: os.path.join(GROUP_FOLDER, "checking", page) for page in PAGES}
STEPS = [ROVER]
CRAFT_FILE = os.path.join(FOLDERS[PROBE], "fixed-tuning-probe.craft")

# The Features pages of automatic, which automatic.py plays: the save each loads, if any, two of them other groups', and
# the craft of one; the others launch craft of the game.
AUTOMATIC = {"editor": [], "reworked": [], "links": [START[TANK], "integration-mun-crane"], "modes": [SAVE_AGAIN[ROVER]],
             "eva-leg": ["damper-bounce-landing-leg-save-again"], "tall-lander": [],
             "broken-wheel": ["fixed-tuning-broken-wheel"], "off-ground": ["damper-bounce-landing-leg-save-again"]}
FEATURES_FOLDER = os.path.join(GROUP_FOLDER, "features")
TALL_CRAFT = os.path.join(FEATURES_FOLDER, "tall-lander", "fixed-tuning-tall-lander.craft")
TESTS = os.path.dirname(os.path.dirname(GROUP_FOLDER))
OTHERS_SAVES = [
    os.path.join(TESTS, "common", "integration", "mun-crane", "integration-mun-crane.sfs.zip"),
    os.path.join(TESTS, "wheels", "damper-bounce", "non-regression", "stock", "landing-leg",
                 "damper-bounce-landing-leg-save-again.sfs.zip")]

# The rover's save made again, one of its wheels then broken and the game saved: made once, with this mod.
BROKEN_SAVE = os.path.join(FEATURES_FOLDER, "broken-wheel", "fixed-tuning-broken-wheel.sfs.zip")

PROVIDED = {GAME: [os.path.join(FOLDERS[scene], START[scene] + ".sfs.zip") for scene in (ROVER, TANK, PLANE)]
            + OTHERS_SAVES + [BROKEN_SAVE]}
BOTH = ("stock", "fix")
LEVEL, WARNINGS, RAMP, BY_HAND = "level", "warnings", "ramp", "by-hand"
FEATURES = (LEVEL, WARNINGS, RAMP, BY_HAND)
SAVES = {PROBE: {i: [] for i in BOTH},
         ROVER: {i: [SAVE_AGAIN[ROVER]] for i in BOTH},
         TANK: {i: [START[TANK]] for i in BOTH},
         PLANE: {i: [START[PLANE]] for i in (MECHJEB_STOCK, MECHJEB_FIX)}}
for feature in FEATURES:
    SAVES[feature] = {"fix": [SAVE_AGAIN[ROVER]]}
for page, loaded in AUTOMATIC.items():
    SAVES[page] = {"fix": loaded}
SCENE_OF = {SAVE_AGAIN[ROVER]: ROVER, START[TANK]: TANK, START[PLANE]: PLANE}

GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME,
                      crafts={PROBE: [CRAFT_FILE], "tall-lander": [TALL_CRAFT]})

# The craft, as the game names them, and their parts. The rover's is the only one saved again.
PROBE_NAME, ROVER_NAME, TANK_NAME, TANK_PROBE = (
    "SuspensionBounce", "SuspensionBounce Light Rover", "SuspensionBounceCulprit3", "SuspensionBounceCulprit3 Probe")
LANDED = {ROVER: [(ROVER_NAME, "8")]}
PARTS = {PROBE: 7, ROVER: 8, TANK: 7}
# The legs and wheels, by persistent id: those of the craft, which a launch keeps, and of the saves.
WHEELS = {PROBE: [749513586, 1180879122, 4027944517],
          ROVER: [676211534, 1142815800, 2431374773, 2754713754],
          TANK: [743591245]}
# The plane: its landing gears by persistent id, the speeds the autoland is set to (m/s), no brake at the touch.
AERIS = autoland.Plane("Aeris 3A", START[PLANE], 18, (87080048, 1823017644, 563231461), 80, 60, False)
# The F-12 servo of the tank's probe, and the angle given to it: the slider counts its steps of 1 from -179.99, so
# 179 gives 179.01, where 180 would give 180.01, taken for -179.99, and the servo would turn the other way.
SERVO = 3831043543
SERVO_ANGLE = 179

# The Features pages: the rover's piece (the persistent id of its first part, its probe core), its wheels in their
# symmetry pairs, and the springs set, in kN/m (it holds 29.5 as saved: 33 % of its travel on Eve).
ROVER_PIECE = 980819581
PAIRS = [(676211534, 1142815800), (2431374773, 2754713754)]
STIFF, SOFT, RAMP_TO, BY_HAND_SPRING = 180, 5, 600, 40
# How long the ramp is sampled, from half a second before the spring is set.
RAMP_SECONDS = 4

# How long each scene is sampled; the tank's trials.
SECONDS = {PROBE: 20, ROVER: 30, TANK: 8, PLANE: 45}
TRIALS = 10
# The end of a run over which the vessel's speed is read: the last seconds sampled.
LAST_SECONDS = 10
# The top speed of a vessel set down is also read from this many seconds on: with this mod, the probe sinks onto its
# legs within the first half second, at up to 0.56 m/s straight down, its three legs on the ground (2026-12-20).
SETTLE_S = 1
# One sample every other physics step: 25 a second.
INTERVAL = 2

SAMPLES_FILE = "fixed-tuning-samples.json"

# What KSP.log says: this mod once at startup, the suspensions it sets in automatic; the game, each part that
# explodes, and each load of a save or launch.
LOG = [("Fixed Tuning on", r"\[NMW/FixedTuning\] enabled True"),
       ("suspensions set in automatic", r"\[NMW/FixedTuning\] .*suspensions automatic for"),
       ("exploded", r"Exploded!!"),
       ("initializing flight mode", r"initializing flight mode")]


# --- Setting up --------------------------------------------------------------------------------------------------

def setup_page(description, page):
    """The setup of a page: GROUP.setup_page."""
    GROUP.setup_page(description, page)


# --- Playing -----------------------------------------------------------------------------------------------------

VESSEL = [("speed", "srfSpeed"), ("vertical", "verticalSpeed"), ("parts", "parts.Count"), ("landed", "Landed")]
WHEEL = [("grounded", "Wheel.currentState.grounded"), ("depth", "Wheel.currentState.contactDepth")]


def reads(scene):
    """The members sample_members reads: the active vessel's, then each wheel's (w0_grounded...)."""
    found = [dict(type="FlightGlobals", member="ActiveVessel." + member, label=name) for name, member in VESSEL]
    for n, part in enumerate(WHEELS[scene]):
        found += [dict(type="ModuleWheelBase", member=member, match="part.persistentId=%d" % part,
                       label="w%d_%s" % (n, name)) for name, member in WHEEL]
    return found


def sample(ksp, label, scene, seconds):
    """Samples the active vessel and its wheels every other physics step for seconds; the table goes to the raw log
    under label."""
    path = os.path.join(ksp, SAMPLES_FILE)
    ksptest.call("sample_members", reads=reads(scene), every="physics", interval=INTERVAL, seconds=seconds,
                 frames=5000, path=path)
    with open(path, encoding="utf-8") as f:
        table = json.load(f)
    os.remove(path)
    ksptest.entry("samples", {"label": label, "columns": table["columns"], "rows": table["rows"]})
    return table


def load(folder, save, rest=True):
    """Loads save, the windows of the Diags hidden; with rest, waits until every craft lies still."""
    ksptest.read("load_save", folder=folder, save=save)
    ksptest.hide_diag_windows()
    if rest:
        ksptest.wait_for_rest(speed=0.005, least=10, most=120)


def retried(tool, tries=20, **args):
    """Calls a tool until the game takes it, half a second apart: a port offers Undock once the docking is over, and
    the game refuses to switch to a vessel while the one it leaves still moves."""
    for attempt in range(tries):
        try:
            return ksptest.read(tool, **args)
        except RuntimeError:
            if attempt == tries - 1:
                raise
            ksptest.wait(0.5)


def undock():
    """Undocks the two vessels with the Undock button of the port that offers it, as a player does in its window."""
    for attempt in range(20):
        ports = [p for p in ksptest.call("list_docking_ports") if p.get("offersUndock")]
        if ports:
            part = ports[0]["id"]
            ksptest.call("part_menu", action="open", part=part)
            try:
                ksptest.read("press_part_button", part=part, button="Undock")
                ksptest.call("part_menu", action="close")
                return
            except RuntimeError:
                pass
        ksptest.wait(0.5)
    raise SystemExit("no docking port offers to undock")


def play_probe(ksp, folder, install):
    """The probe launched onto the runway, as the launch dialog of the space centre does (the question this mod asks
    at a launch from the editor does not come up: launched as they are, its suspensions are set at the first physics
    step); sampled from the moment physics runs."""
    ksptest.read("launch_vessel", craft="VAB/" + os.path.basename(CRAFT_FILE), site="Runway")
    ksptest.hide_diag_windows()
    sample(ksp, PROBE, PROBE, SECONDS[PROBE])
    ksptest.read("list_vessels", loaded=True)


def play_rover(ksp, folder, save, install):
    """The rover loaded on Eve, sampled from the moment physics runs."""
    load(folder, save, rest=False)
    sample(ksp, ROVER, ROVER, SECONDS[ROVER])
    ksptest.read("list_vessels", loaded=True)


def play_tank(ksp, folder, save, install):
    """TRIALS trials, the save loaded before each: undock, switch to the probe, turn its servo to SERVO_ANGLE in its
    window; sampled from the servo set."""
    for n in range(1, TRIALS + 1):
        ksptest.note("trial %d" % n)
        load(folder, save, rest=False)
        ksptest.wait(2)
        undock()
        retried("switch_vessel", vessel=TANK_PROBE)
        ksptest.call("set_camera", distance=8, heading=0, pitch=35)
        ksptest.wait(1)
        ksptest.call("part_menu", action="open", part=SERVO)
        ksptest.read("set_part_menu_value", part=SERVO, field="targetAngle", value=SERVO_ANGLE)
        ksptest.call("part_menu", action="close")
        sample(ksp, "trial %d" % n, TANK, SECONDS[TANK])
        ksptest.read("list_vessels", loaded=True)


def play_plane(ksp, folder, save, install):
    """The plane loaded in the air, landed by the autoland, sampled from 100 m of altitude down."""
    autoland.land(ksp, folder, AERIS, SECONDS[PLANE])


# --- Playing the Features pages ----------------------------------------------------------------------------------

WINDOW = ["watch.Stiff", "watch.Soft", "IconWarns", "WarningsPosted", "LastWarning"]


def read_window(label):
    """The warning as the flight's Suspensions window holds it: legs judged too stiff and too soft, the toolbar icon
    marked, the warnings put on screen and the last one's text."""
    answer = ksptest.call("get_member", type="SuspensionsUIFlight", members=WINDOW)
    ksptest.entry("window", {"label": label, "values": answer.get("values", {})})


def read_piece(label):
    """The rover's piece as the Suspensions window shows it (suspension_pieces_read)."""
    answer = ksptest.call("suspension_pieces_read")
    pieces = [p for p in answer.get("pieces", []) if p.get("id") == ROVER_PIECE]
    ksptest.entry("piece", {"label": label, "piece": pieces[0] if pieces else None})


def set_piece(action, value=0):
    """A click in the window, on the rover's piece (suspension_piece_set)."""
    answer = ksptest.call("suspension_piece_set", pieceId=ROVER_PIECE, action=action, value=value)
    ksptest.entry("set", {"action": action, "value": value, "result": answer.get("result")})


def wait_level(most=120):
    """Waits until the levelling is over; its status and report to the raw log."""
    status, report = "", []
    for _ in range(int(most / 2)):
        read = ksptest.call("suspension_tuning_read")
        status, report = read.get("levelling", ""), read.get("levellingReport", [])
        if not status.startswith("running"):
            break
        ksptest.wait(2)
    ksptest.entry("levelling", {"status": status, "report": report})


def play_level(ksp, folder, save, install):
    """The rover, its springs made too stiff in the window, then levelled on the ground."""
    load(folder, save)
    read_piece("loaded")
    set_piece("spring", STIFF)
    ksptest.wait(8)
    read_window("too stiff")
    read_piece("too stiff")
    set_piece("level")
    wait_level()
    ksptest.wait(6)
    read_piece("levelled")
    read_window("levelled")


def play_warnings(ksp, folder, save, install):
    """The rover as saved, too stiff, a while later, too soft, then set for its mass again (Full)."""
    load(folder, save)
    ksptest.wait(5)
    read_window("as saved")
    set_piece("spring", STIFF)
    ksptest.wait(8)
    read_window("too stiff")
    ksptest.wait(8)
    read_window("too stiff, 8 s later")
    set_piece("spring", SOFT)
    ksptest.wait(10)
    read_window("too soft")
    read_piece("too soft")
    set_piece("full")
    ksptest.wait(10)
    read_window("set for its mass")


def play_ramp(ksp, folder, save, install):
    """The rover, its springs raised to RAMP_TO at once in the window; each wheel's spring, whether it is broken, and
    the rover's speed read at every physics step from half a second before."""
    load(folder, save)
    read_piece("loaded")
    reads = [dict(type="FlightGlobals", member="ActiveVessel.srfSpeed", label="speed"),
             dict(type="FlightGlobals", member="ActiveVessel.parts.Count", label="parts")]
    for n, part in enumerate(p for pair in PAIRS for p in pair):
        reads += [dict(type="ModuleWheelBase", member="Wheel.wheelCollider.springRate",
                       match="part.persistentId=%d" % part, label="k%d" % n),
                  dict(type="ModuleWheels.ModuleWheelDamage", member="isDamaged",
                       match="part.persistentId=%d" % part, label="broken%d" % n)]
    path = os.path.join(ksp, SAMPLES_FILE)
    done = {}

    def work():
        try:
            ksptest.call("sample_members", reads=reads, every="physics", interval=1, seconds=RAMP_SECONDS,
                         frames=5000, path=path)
        except Exception as e:  # noqa: BLE001 -- raised again in the main thread
            done["error"] = e
    thread = threading.Thread(target=work)
    thread.start()
    ksptest.wait(0.5)
    set_piece("spring", RAMP_TO)
    thread.join()
    if "error" in done:
        raise done["error"]
    with open(path, encoding="utf-8") as f:
        table = json.load(f)
    os.remove(path)
    ksptest.entry("samples", {"label": RAMP, "columns": table["columns"], "rows": table["rows"]})
    read_piece("after")


def play_by_hand(ksp, folder, save, install):
    """The rover, one wheel's spring set in its part's window, as a player types it."""
    load(folder, save)
    read_piece("loaded")
    wheel = PAIRS[0][0]
    ksptest.call("part_menu", action="open", part=wheel)
    # In automatic, the part's window does not show the spring: its line first puts the wheel in manual.
    ksptest.read("press_part_button", part=wheel, button="ToggleAuto")
    ksptest.wait(0.5)
    ksptest.read("set_part_menu_value", part=wheel, field="springRate", value=BY_HAND_SPRING)
    ksptest.call("part_menu", action="close")
    ksptest.wait(3)
    read_piece("set by hand")


PLAY = {ROVER: play_rover, TANK: play_tank, PLANE: play_plane, LEVEL: play_level, WARNINGS: play_warnings,
        RAMP: play_ramp, BY_HAND: play_by_hand}


def run_main(description, page):
    """The main of a page's run.py: the page's craft or each of its saves for the install, in turn."""
    options = GROUP.run_arguments(description, page).parse_args()
    ksp = ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    if page == PROBE:
        ksptest.section(PROBE)
        play_probe(ksp, folder, options.install)
    for save in GROUP.saves[page][options.install]:
        ksptest.section(page if page in FEATURES else SCENE_OF[save])
        PLAY[page](ksp, folder, save, options.install)
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

def speed(value):
    """A speed in m/s, or in mm/s below 0.1 m/s."""
    if value is None:
        return "none"
    return "%.2f m/s" % value if abs(value) >= 0.1 else "%.2f mm/s" % (value * 1000)


def percent(value):
    return "none" if value is None else "%.1f %%" % (value * 100)


def rows_of(data, scene):
    """The samples of a table as dicts: time, the vessel's numbers, and how many of its wheels touch the ground."""
    columns, found = data["columns"], []
    at = {name: n for n, name in enumerate(columns)}
    for raw in data["rows"]:
        def v(name):
            value = raw[at[name]] if name in at else None
            return value if isinstance(value, (int, float, bool)) else None
        r = {"time": v("time")}
        if r["time"] is None:
            continue
        for name, _ in VESSEL:
            r[name] = v(name)
        r["grounded"] = sum(1 for n in range(len(WHEELS[scene])) if v("w%d_grounded" % n))
        found.append(r)
    return found


def tail(rows, seconds):
    """The rows of the last seconds."""
    if not rows:
        return []
    end = rows[-1]["time"] - seconds
    return [r for r in rows if r["time"] >= end]


def top(rows, key):
    values = [abs(r[key]) for r in rows if r.get(key) is not None]
    return max(values) if values else None


def summary(rows):
    """A vessel left to itself: the share of the samples with no wheel on the ground, its top speed, from SETTLE_S
    seconds on, and over the last seconds, whether a wheel ever touched, and its parts at the start and the end."""
    parts = [r["parts"] for r in rows if r.get("parts") is not None]
    settled = [r for r in rows if r["time"] - rows[0]["time"] >= SETTLE_S] if rows else []
    return dict(off=(sum(1 for r in rows if r["grounded"] == 0) / len(rows)) if rows else None,
                top=top(rows, "speed"), settled=top(settled, "speed"), tail=top(tail(rows, LAST_SECONDS), "speed"),
                touched=any(r["grounded"] > 0 for r in rows),
                parts=(parts[0], parts[-1]) if parts else None)


def parts_text(parts):
    return "none" if parts is None else "%d of %d" % (parts[1], parts[0])


def samples(sections):
    """The tables of samples of a run, in order: [(scene, label, data)]."""
    return [(title, e["data"]["label"], e["data"]) for title, es in sections for e in es if e["source"] == "samples"]


def extract(raw, log, page):
    """The Markdown of a run of page: the tables the page shows, then a section the page does not show, for the
    validation (validate.py reads every table)."""
    sections = ksptest.parse_log(raw)
    found = samples(sections)
    if page == PROBE:
        for scene, label, data in found:
            s = summary(rows_of(data, scene))
            print("## Launched onto the runway")
            print()
            print(ksptest.table(["no leg on the ground", "top speed", "top speed from %d s" % SETTLE_S, "parts"],
                                [[percent(s["off"]), speed(s["top"]), speed(s["settled"]), parts_text(s["parts"])]]))
            print()
    elif page == ROVER:
        for scene, label, data in found:
            s = summary(rows_of(data, scene))
            print("## Loaded on Eve")
            print()
            print(ksptest.table(["no wheel on the ground", "top speed", "top speed, last %d s" % LAST_SECONDS,
                                 "parts"],
                                [[percent(s["off"]), speed(s["top"]), speed(s["tail"]), parts_text(s["parts"])]]))
            print()
    elif page == TANK:
        trials = [(label, summary(rows_of(data, scene))) for scene, label, data in found]
        print("## The leg swung against the tank")
        print()
        print(ksptest.table(["trial", "top speed", "the foot touched", "parts"],
                            [[label, speed(s["top"]), "yes" if s["touched"] else "no", parts_text(s["parts"])]
                             for label, s in trials]))
        print()
        tops = [s["top"] for _, s in trials if s["top"] is not None]
        broke = sum(1 for _, s in trials if s["parts"] and s["parts"][1] < s["parts"][0])
        print("## Over the trials")
        print()
        print(ksptest.table(["trials", "broke apart", "top speed: median", "top speed: lowest", "top speed: highest"],
                            [[len(trials), "%d of %d" % (broke, len(trials)),
                              speed(statistics.median(tops) if tops else None), speed(min(tops) if tops else None),
                              speed(max(tops) if tops else None)]]))
        print()
    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in LOG]))
    print()
    print("### Samples")
    print()
    print(ksptest.table(["scene", "label", "samples", "seconds"], [
        [scene, label, len(data["rows"]), "%.1f" % (rows[-1]["time"] - rows[0]["time"] if rows else 0)]
        for scene, label, data, rows in ((s, lb, d, rows_of(d, s)) for s, lb, d in found)]))


def extract_plane(raw, log):
    """The Markdown of a run of loaded-in-flight: the landing, the springs just before the touch, the first steps."""
    sections = ksptest.parse_log(raw)
    found = [(label, data, autoland.summary(AERIS, data)) for scene, label, data in samples(sections)]
    landed = [(AERIS, s) for _, _, s in found if s]
    print("## The landing")
    print()
    print(ksptest.table(["speed at the touch", "sinking at", "back in the air", "main gears pushed in, at most",
                         "nose gear pushed in, at most", "parts"],
                        [["%.1f m/s" % s["speed"], "%.2f m/s" % s["sink"], "%.2f s" % s["air"],
                          "%.0f %%" % max(s["most"][:2]), "%.0f %%" % s["most"][2], s["parts"]] for _, s in landed]))
    print()
    print("## The springs, one step before the touch")
    print()
    print(autoland.springs_table(landed))
    print()
    print("## Sinking, m/s, at the first steps")
    print()
    print(autoland.sinking_table(landed))
    print()
    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in LOG]))
    print()
    print("### Samples")
    print()
    print(ksptest.table(["scene", "label", "samples", "seconds"], [
        [PLANE, label, len(data["rows"]), "%.1f" % autoland.seconds(data)] for label, data, _ in found]))


def extract_feature(raw, log, page):
    """The Markdown of a run of a Features page: the warning at each step, the rover's piece and its wheels at each
    step, the levelling, and for ramp the springs read at every physics step."""
    sections = ksptest.parse_log(raw)
    entries = [e for _, es in sections for e in es]
    windows = [e["data"] for e in entries if e["source"] == "window"]
    if windows:
        print("## The warning")
        print()
        print(ksptest.table(["step", "too stiff", "too soft", "icon marked", "warnings on screen", "last warning"],
                            [[w["label"], w["values"].get("watch.Stiff"), w["values"].get("watch.Soft"),
                              "yes" if w["values"].get("IconWarns") else "no", w["values"].get("WarningsPosted"),
                              w["values"].get("LastWarning") or "none"] for w in windows]))
        print()
    pieces = [e["data"] for e in entries if e["source"] == "piece" and e["data"].get("piece")]
    if pieces:
        print("## The piece")
        print()
        print(ksptest.table(["step", "Full lit", "Dry lit", "Level lit", "by hand", "springs"],
                            [[p["label"]] + ["yes" if p["piece"].get(k) else "no"
                                             for k in ("fullLit", "dryLit", "levelLit", "byHand")]
                             + [p["piece"].get("springs")] for p in pieces]))
        print()
        print("## The wheels")
        print()
        print(ksptest.table(["step", "wheel", "spring", "set", "bar", "compression"],
                            [[p["label"], str(int(w["partId"])), "%.1f kN/m" % w["spring"], w["tunedHow"] or "none",
                              w["bar"], "%.1f %%" % w["barPct"]]
                             for p in pieces for w in p["piece"]["suspensions"]]))
        print()
    levelling = [e["data"] for e in entries if e["source"] == "levelling"]
    if levelling:
        print("## The levelling")
        print()
        print(ksptest.table(["status"], [[levelling[-1]["status"]]]))
        print()
    if page == RAMP:
        for scene, label, data in samples(sections):
            at = {name: n for n, name in enumerate(data["columns"])}
            rows = data["rows"]
            print("## The springs, step by step")
            print()
            found = []
            for n in range(4):
                ks = [r[at["k%d" % n]] for r in rows if isinstance(r[at["k%d" % n]], (int, float))]
                times = [r[at["time"]] for r in rows if isinstance(r[at["k%d" % n]], (int, float))]
                first, last = (ks[0], ks[-1]) if ks else (None, None)
                between = [(t, k) for t, k in zip(times, ks) if first and last and
                           min(first, last) * 1.01 < k < max(first, last) * 0.99]
                ramp = (between[-1][0] - between[0][0]) if len(between) > 1 else 0
                jumps = [b / a for a, b in zip(ks, ks[1:]) if a > 0]
                broken = any(r[at["broken%d" % n]] is True for r in rows)
                found.append(["k%d" % n, "%.1f kN/m" % first if first else "none",
                              "%.1f kN/m" % last if last else "none", len(between), "%.2f s" % ramp,
                              "%.3f" % max(jumps) if jumps else "none", "yes" if broken else "no"])
            print(ksptest.table(["wheel", "spring at the start", "spring at the end", "steps in between",
                                 "ramp", "largest step", "broken"], found))
            print()
            speeds = [r[at["speed"]] for r in rows if isinstance(r[at["speed"]], (int, float))]
            parts = [r[at["parts"]] for r in rows if isinstance(r[at["parts"]], (int, float))]
            print("## The rover")
            print()
            print(ksptest.table(["top speed", "parts"], [[speed(max(speeds) if speeds else None),
                                                         parts_text((parts[0], parts[-1]) if parts else None)]]))
            print()
    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in LOG]))


def extract_main(page):
    """The main of a page's extract.py: argv is <raw log> <KSP.log>."""
    if page == PLANE:
        extract_plane(sys.argv[1], sys.argv[2])
    else:
        (extract_feature if page in FEATURES else extract)(sys.argv[1], sys.argv[2], page)


# --- Validating --------------------------------------------------------------------------------------------------

def metres(cell):
    """A speed of a cell, in m/s."""
    number = first(cell or "")
    return None if number is None else number / 1000 if "mm/s" in cell else number


def share(cell):
    """A share of a cell, from 0 to 1."""
    number = first(cell or "")
    return None if number is None else number / 100


def check_common(checks, tables, install, loads, samples_wanted):
    """The claims of every page that do not depend on what this mod promises: this mod on with it, off without it;
    every save loaded or craft launched; each table sampled for as long as asked (samples_wanted: [seconds])."""
    fixed = install in WITH_THIS_MOD
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Fixed Tuning on %s time(s)" % wanted, log.get("Fixed Tuning on") == wanted,
                 fix=fixed, detail=log.get("Fixed Tuning on", "not read"))
    checks.check("KSP.log: %d flight(s) started" % loads, log.get("initializing flight mode") == str(loads),
                 detail=log.get("initializing flight mode", "not read"))
    sampled = tables.get("Samples", [[]])[0]
    short = [r["label"] for r, seconds in zip(sampled, samples_wanted)
             if (ksptest.number(r["seconds"]) or 0) < seconds * 0.8]
    checks.check("%d table(s) sampled for as long as asked" % len(samples_wanted),
                 len(sampled) == len(samples_wanted) and not short,
                 detail="; ".join("%s: %s samples over %s s" % (r["label"], r["samples"], r["seconds"])
                                  for r in sampled))
    if fixed:
        checks.check("KSP.log: this mod set the suspensions in automatic", log.get("suspensions set in automatic")
                     not in (None, "0"), fix=True, detail=log.get("suspensions set in automatic", "not read"))
    return log


def row(tables, title):
    """The first row of a table, or None."""
    rows = tables.get(title, [[]])[0]
    return rows[0] if rows else None


def step(tables, title, label):
    """The row of a Features table for one step, or None."""
    for r in tables.get(title, [[]])[0]:
        if r.get("step") == label:
            return r
    return None


def wheels(tables, label):
    """The rows of the wheels table for one step, by wheel id."""
    return {r["wheel"]: r for r in tables.get("The wheels", [[]])[0] if r.get("step") == label}


def check_on(checks, tables):
    """Every Features page: this mod running."""
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    checks.check("KSP.log: Fixed Tuning on once", log.get("Fixed Tuning on") == "1",
                 detail=log.get("Fixed Tuning on", "not read"))


def validate_main(description, validate):
    """The main of a page's validate.py: argv is <Markdown of extract.py> --install <install>."""
    import argparse
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(INSTALLS))
    options = parser.parse_args()
    tables = read_markdown(options.markdown)
    checks = ksptest.Checks()
    validate(checks, tables, options.install in WITH_THIS_MOD, options.install)
    checks.exit()


# --- The save made again with this mod (_setup/, construction.py) -------------------------------------------------

SAVED_CLAIM = "the save holds the craft of the save it started from"
TUNING = damperbounce.TUNING
strip_tuning = damperbounce.strip_tuning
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
