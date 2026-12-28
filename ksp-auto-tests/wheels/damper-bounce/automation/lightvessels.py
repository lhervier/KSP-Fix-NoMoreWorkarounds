"""What the three pages of light vessels of Damper Bounce share, on top of damperbounce.py (their installs, their game
and their saves): the gestures, the vessel and its legs or wheels sampled at every other physics step, the tables and
the claims.

    light-probe     the probe launched onto the runway from the SPH, sampled for 20 s
    light-rover     the rover loaded on Eve, sampled for 30 s
    tank-graze      the two vessels undocked, the probe switched to, its servo turned to 179 degrees: the leg swings
                    until its foot meets the side of the tank; sampled for 8 s, ten trials in a row, the save loaded
                    before each

Each is played on stock and with this mod (fix). The suspensions of the craft and of the saves are left as they come:
with this mod, it sets them in automatic at the first physics step that sees them; on stock, the game does.

What the scripts read: the active vessel at every other physics step (sample_members): its speed over the ground (the
navball's), its vertical speed, its parts, and of each leg or wheel whether it touches the ground and how deep its
suspension is; KSP.log, for this mod's fixes on, the parts that explode and each load of a save.

A script of one of these pages, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import lightvessels
"""
import argparse
import json
import os
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import damperbounce as db  # noqa: E402
from damperbounce import ksptest, wheels, read_markdown  # noqa: E402,F401
from wheels import speed, percent, metres, first  # noqa: E402,F401

PROBE, ROVER, TANK = db.LIGHT_PROBE, db.LIGHT_ROVER, db.TANK
GROUP = db.GROUP
WITH_THIS_MOD = {"fix"}

# The craft, as the game names them, and their parts. The legs and wheels, by persistent id: those of the craft, which
# a launch keeps, and of the saves.
PROBE_NAME = "SuspensionBounce"
PARTS = {PROBE: 7, ROVER: wheels.ROVER_PARTS, TANK: wheels.TANK_PARTS}
WHEELS = {PROBE: [749513586, 1180879122, 4027944517], ROVER: wheels.ROVER_WHEELS, TANK: wheels.TANK_WHEELS}
# The angle given to the F-12 servo of the tank's probe: the slider counts its steps of 1 from -179.99, so 179 gives
# 179.01, where 180 would give 180.01, taken for -179.99, and the servo would turn the other way.
SERVO_ANGLE = 179

# How long each scene is sampled; the tank's trials.
SECONDS = {PROBE: 20, ROVER: 30, TANK: 8}
TRIALS = 10
# The end of a run over which the vessel's speed is read: the last seconds sampled.
LAST_SECONDS = 10
# The top speed of a vessel set down is also read from this many seconds on: with this mod, the probe sinks onto its
# legs within the first half second, at up to 0.56 m/s straight down, its three legs on the ground (2026-12-20).
SETTLE_S = 1
# One sample every other physics step: 25 a second.
INTERVAL = 2

SAMPLES_FILE = "damper-bounce-light-samples.json"

# What KSP.log says: this mod once at startup; the game, each part that explodes, and each load of a save or launch.
LOG = [("Damper Bounce on", r"\[NMW/DamperBounce\] enabled True"),
       ("exploded", r"Exploded!!"),
       ("initializing flight mode", r"initializing flight mode")]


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


def play_probe(ksp, folder, install):
    """The probe launched onto the runway, as the launch dialog of the space centre does; sampled from the moment
    physics runs."""
    ksptest.read("launch_vessel", craft="VAB/" + os.path.basename(db.PROBE_CRAFT), site="Runway")
    ksptest.hide_diag_windows()
    sample(ksp, PROBE, PROBE, SECONDS[PROBE])
    ksptest.read("list_vessels", loaded=True)


def play_rover(ksp, folder, save, install):
    """The rover loaded on Eve, sampled from the moment physics runs."""
    db.load(folder, save, rest=False)
    sample(ksp, ROVER, ROVER, SECONDS[ROVER])
    ksptest.read("list_vessels", loaded=True)


def play_tank(ksp, folder, save, install):
    """TRIALS trials, the save loaded before each: undock, switch to the probe, turn its servo to SERVO_ANGLE in its
    window; sampled from the servo set."""
    for n in range(1, TRIALS + 1):
        ksptest.note("trial %d" % n)
        db.load(folder, save, rest=False)
        ksptest.wait(2)
        wheels.undock()
        wheels.retried("switch_vessel", vessel=wheels.TANK_PROBE)
        ksptest.call("set_camera", distance=8, heading=0, pitch=35)
        ksptest.wait(1)
        ksptest.call("part_menu", action="open", part=wheels.SERVO)
        ksptest.read("set_part_menu_value", part=wheels.SERVO, field="targetAngle", value=SERVO_ANGLE)
        ksptest.call("part_menu", action="close")
        sample(ksp, "trial %d" % n, TANK, SECONDS[TANK])
        ksptest.read("list_vessels", loaded=True)


PLAY = {ROVER: play_rover, TANK: play_tank}


def run_main(description, page):
    """The main of a page's run.py: the page's craft or its save for the install."""
    options = GROUP.run_arguments(description, page).parse_args()
    ksp = ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    if page == PROBE:
        ksptest.section(PROBE)
        play_probe(ksp, folder, options.install)
    for save in GROUP.saves[page][options.install]:
        ksptest.section(page)
        PLAY[page](ksp, folder, save, options.install)
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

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
    # The scene is the page's: the runs played as pages of Fixed Tuning name their sections otherwise.
    found = [(page, label, data) for _, label, data in samples(sections)]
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


def extract_main(page):
    """The main of a page's extract.py: argv is <raw log> <KSP.log>."""
    extract(sys.argv[1], sys.argv[2], page)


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
    checks.check("KSP.log: Damper Bounce on %s time(s)" % wanted, log.get("Damper Bounce on") == wanted,
                 fix=fixed, detail=log.get("Damper Bounce on", "not read"))
    checks.check("KSP.log: %d flight(s) started" % loads, log.get("initializing flight mode") == str(loads),
                 detail=log.get("initializing flight mode", "not read"))
    sampled = tables.get("Samples", [[]])[0]
    short = [r["label"] for r, seconds in zip(sampled, samples_wanted)
             if (ksptest.number(r["seconds"]) or 0) < seconds * 0.8]
    checks.check("%d table(s) sampled for as long as asked" % len(samples_wanted),
                 len(sampled) == len(samples_wanted) and not short,
                 detail="; ".join("%s: %s samples over %s s" % (r["label"], r["samples"], r["seconds"])
                                  for r in sampled))
    return log


def row(tables, title):
    """The first row of a table, or None."""
    rows = tables.get(title, [[]])[0]
    return rows[0] if rows else None


def validate_main(description, validate):
    """The main of a page's validate.py: argv is <Markdown of extract.py> --install <install>."""
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(db.LIGHT))
    options = parser.parse_args()
    tables = read_markdown(options.markdown)
    checks = ksptest.Checks()
    validate(checks, tables, options.install in WITH_THIS_MOD, options.install)
    checks.exit()
