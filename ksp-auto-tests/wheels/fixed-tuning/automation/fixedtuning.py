"""What the scripts of the pages of Fixed Tuning share, on top of ksptest.py and ../../common/wheels.py (imported as
shared): the installs, the game, its craft and its saves, the gestures of the pages, the tables and the claims.

Two installs, one game: stock (without this mod) and fix (with it, as installed). Both play the sandbox game
fixed-tuning. loaded-in-flight, whose plane an autopilot lands, has two of its own, the same with MechJeb: mechjeb-stock
and mechjeb-fix. This mod is checked whole: no install turns one of its fixes off; its settings are left as they are.

The saves and the craft the pages load or launch, their suspensions in automatic unless the page says otherwise:

    fixed-tuning-loaded-in-flight   the Aeris 3A, a plane of the game of 5.5 t on three LY-10 landing gears, in the air
                                    13 km from the runway of the space centre; made with MechJeb, without this mod,
                                    and loaded as made: a save made again would hold a plane further on
    fixed-tuning-broken-wheel       the light rover saved again, one of its wheels then broken: made once, with this mod
    fixed-tuning-tall-lander.craft  a tall lander, launched by its page
    wheels-light-rover-eve, wheels-landing-leg, wheels-tank-graze
                                    made without this mod, shared with Damper Bounce, in ../../common/ (wheels.py): a
                                    rover of a quarter of a ton at rest on Eve, a lander by Bill Kerman, a probe
                                    docked to a tank on the runway; the last loaded as made
    fixed-tuning-light-rover-eve-save-again, fixed-tuning-landing-leg-save-again
                                    the first two made again with this mod by _setup (steps 2 and 3)
    integration-mun-crane           of the group common/integration: a crane on six wheels on the Mun

One checked page, played on stock and with this mod, with MechJeb:

    loaded-in-flight    the plane landed on the runway by MechJeb's autoland (autoland.py), sampled for 45 s from 100 m
                    of altitude down

Four Features pages, what this mod adds to the game, played with this mod only (stock has nothing of it), all on the
light rover of fixed-tuning-light-rover-eve-save-again:

    level           its springs made too stiff, then Level on the ground in its Suspensions window
    warnings        too stiff, then too soft, then set for its mass: the warning on screen and on the toolbar icon
    ramp            its springs raised from 29 to 600 kN/m at once: the wheel's spring read at every physics step
    by-hand         one wheel's spring set in its part's window

Eight more, those of automatic, are played by automatic.py.

What the scripts read: the plane and its landing gears at every physics step (autoland.py); the Suspensions window
and the rover's wheels (the Features pages); KSP.log, for this mod and the suspensions it sets, the parts that explode
and each load of a save.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import fixedtuning
    from fixedtuning import ksptest
"""
import json
import os
import sys
import threading

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
import autoland  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "construction"))
import construction  # noqa: E402
from construction import read_markdown, first  # noqa: E402,F401
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
import wheels as shared  # noqa: E402
from wheels import speed, percent, metres  # noqa: E402,F401

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
GROUP_FOLDER = os.path.dirname(AUTOMATION)
MECHJEB_STOCK, MECHJEB_FIX = "mechjeb-stock", "mechjeb-fix"
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt", MECHJEB_STOCK: "mods-mechjeb-stock.txt",
            MECHJEB_FIX: "mods-mechjeb-fix.txt"}
WITH_THIS_MOD = {"fix", MECHJEB_FIX}
GAME = "fixed-tuning"

# The checked page, which loads its save as made.
PLANE = "loaded-in-flight"
PAGES = (PLANE,)
FOLDERS = {page: os.path.join(GROUP_FOLDER, "checking", page) for page in PAGES}
# The scenes whose save step 2, 3 of _setup/setup.py make again with this mod, from the saves shared with Damper
# Bounce (wheels.py); the saves made again of the published runs, and the runs that made them, lie in saved-again/.
ROVER, LEG = "light-rover-eve", "landing-leg"
START = {PLANE: "fixed-tuning-" + PLANE, ROVER: shared.ROVER_START, LEG: shared.LEG_START}
SAVE_AGAIN = {ROVER: "fixed-tuning-light-rover-eve-save-again", LEG: "fixed-tuning-landing-leg-save-again"}
STEPS = [ROVER, LEG]
SAVED_AGAIN_FOLDER = os.path.join(GROUP_FOLDER, "saved-again")
ROVER_SAVE, TANK_SAVE, LEG_SAVE = SAVE_AGAIN[ROVER], shared.TANK_START, SAVE_AGAIN[LEG]

# The Features pages of automatic, which automatic.py plays: the save each loads, if any, and the craft of one; the
# others launch craft of the game.
AUTOMATIC = {"editor": [], "reworked": [], "links": [TANK_SAVE, "integration-mun-crane"], "modes": [ROVER_SAVE],
             "eva-leg": [LEG_SAVE], "tall-lander": [],
             "broken-wheel": ["fixed-tuning-broken-wheel"], "off-ground": [LEG_SAVE]}
FEATURES_FOLDER = os.path.join(GROUP_FOLDER, "features")
TALL_CRAFT = os.path.join(FEATURES_FOLDER, "tall-lander", "fixed-tuning-tall-lander.craft")
TESTS = os.path.dirname(os.path.dirname(GROUP_FOLDER))
SHARED_SAVES = [shared.save_zip(shared.ROVER_FOLDER, shared.ROVER_START),
                shared.save_zip(shared.LEG_FOLDER, shared.LEG_START), shared.save_zip(shared.TANK_FOLDER, TANK_SAVE),
                os.path.join(TESTS, "common", "integration", "mun-crane", "integration-mun-crane.sfs.zip")]

# The rover's save made again, one of its wheels then broken and the game saved: made once, with this mod.
BROKEN_SAVE = os.path.join(FEATURES_FOLDER, "broken-wheel", "fixed-tuning-broken-wheel.sfs.zip")

# The first is a sandbox save: the persistent.sfs of the game is made from it.
PROVIDED = {GAME: SHARED_SAVES[:1] + [os.path.join(FOLDERS[PLANE], START[PLANE] + ".sfs.zip")] + SHARED_SAVES[1:]
            + [BROKEN_SAVE]}
LEVEL, WARNINGS, RAMP, BY_HAND = "level", "warnings", "ramp", "by-hand"
FEATURES = (LEVEL, WARNINGS, RAMP, BY_HAND)
SAVES = {PLANE: {i: [START[PLANE]] for i in (MECHJEB_STOCK, MECHJEB_FIX)}}
for feature in FEATURES:
    SAVES[feature] = {"fix": [ROVER_SAVE]}
for page, loaded in AUTOMATIC.items():
    SAVES[page] = {"fix": loaded}
SCENE_OF = {START[PLANE]: PLANE}

# The pages that launch craft: their setup writes the persistent.sfs of the game anew, for the craft to take its crew
# from a roster no earlier page has left missing; editor and reworked launch craft of the game itself.
GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME,
                      crafts={"tall-lander": [TALL_CRAFT], "editor": [], "reworked": []})

# The craft of the saves made again, landed.
LANDED = {ROVER: shared.ROVER_LANDED, LEG: shared.LEG_LANDED}

# The light rover's parts (wheels.py).
ROVER_PARTS = shared.ROVER_PARTS
# The plane: its landing gears by persistent id, the speeds the autoland is set to (m/s), no brake at the touch.
AERIS = autoland.Plane("Aeris 3A", START[PLANE], 18, (87080048, 1823017644, 563231461), 80, 60, False)

# The Features pages: the rover's piece (the persistent id of its first part, its probe core), its wheels in their
# symmetry pairs, and the springs set, in kN/m (it holds 29.5 as saved: 33 % of its travel on Eve).
ROVER_PIECE = 980819581
PAIRS = [(676211534, 1142815800), (2431374773, 2754713754)]
STIFF, SOFT, RAMP_TO, BY_HAND_SPRING = 180, 5, 600, 40
# How long the ramp is sampled, from half a second before the spring is set.
RAMP_SECONDS = 4

# How long the plane is sampled.
SECONDS = {PLANE: 45}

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

def load(folder, save, rest=True):
    """Loads save, the windows of the Diags hidden; with rest, waits until every craft lies still."""
    ksptest.read("load_save", folder=folder, save=save)
    ksptest.hide_diag_windows()
    if rest:
        ksptest.wait_for_rest(speed=0.005, least=10, most=120)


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


PLAY = {PLANE: play_plane, LEVEL: play_level, WARNINGS: play_warnings, RAMP: play_ramp, BY_HAND: play_by_hand}


def run_main(description, page):
    """The main of a page's run.py: each of its saves for the install, in turn."""
    options = GROUP.run_arguments(description, page).parse_args()
    ksp = ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    for save in GROUP.saves[page][options.install]:
        ksptest.section(page if page in FEATURES else SCENE_OF[save])
        PLAY[page](ksp, folder, save, options.install)
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

def parts_text(parts):
    return "none" if parts is None else "%d of %d" % (parts[1], parts[0])


def samples(sections):
    """The tables of samples of a run, in order: [(scene, label, data)]."""
    return [(title, e["data"]["label"], e["data"]) for title, es in sections for e in es if e["source"] == "samples"]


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
        extract_feature(sys.argv[1], sys.argv[2], page)


# --- Validating --------------------------------------------------------------------------------------------------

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
TUNING = shared.TUNING
strip_tuning = shared.strip_tuning
terrain_module = shared.terrain_module
read_scene = shared.read_scene
extract_scene = shared.extract_scene
in_save = shared.in_save
read_files = shared.read_files
extract_files = shared.extract_files
check_files = shared.check_files


def check_scene(checks, tables, page):
    """Every craft of the save loaded."""
    loaded = sorted(r["vessel"] for r in tables.get("Saved again with this mod", [[]])[0])
    checks.check("every craft of the save loaded", loaded == sorted(name for name, _ in LANDED[page]),
                 detail=", ".join(loaded))


def saved_wanted(page):
    """The landed craft of the save."""
    return LANDED[page]
