"""What the scripts of the pages of Wheel Clearance share, on top of ksptest.py: the installs, the game and its saves,
the vessel sampled at every other physics step, the tables and the claims.

Two installs, one game: restock-stock (ReStock, without this mod) and restock-fix (ReStock, with it, as installed).
Both play the sandbox game wheel-clearance. This mod is checked whole: no install turns one of its fixes off. The
setup of a page only sets logLevel = Debug in its WheelClearance node, for KSP.log to tell each wheel it measures.

The scene, on Minmus: the unfinished rover of a contract, 31 parts on two TR-2L and two RoveMax M1 wheels, as the
contract put it into the save, never loaded: KSP has yet to set it down on the ground. Three saves, loaded as made: a
save made again would hold a rover already set down.

    wheel-clearance-contract-rover      as the contract made it
    wheel-clearance-one-broken-wheel    the same, one of its TR-2L broken in the save
    wheel-clearance-four-broken-wheels  the same, its four wheels broken in the save

Two pages, played the same way, each save loaded TRIALS times in a row and the rover sampled for SECONDS:

    contract-rover      the first save (Checked)
    broken-wheels       the two others (a non-regression test)

What the scripts read: the rover at every other physics step (sample_members): its speed over the ground, the height
of its root part above the ground, how far it leans, its parts, which of its wheels touch the ground; and KSP.log: how
far the game says it moved the rover up to set it down, what this mod wrote, the parts that explode.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import wheelclearance
"""
import argparse
import json
import math
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "construction"))
import construction  # noqa: E402
from construction import read_markdown, first  # noqa: E402

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
GROUP_FOLDER = os.path.dirname(AUTOMATION)
STOCK, FIX = "restock-stock", "restock-fix"
INSTALLS = {STOCK: "mods-restock-stock.txt", FIX: "mods-restock-fix.txt"}
WITH_THIS_MOD = {FIX}
GAME = "wheel-clearance"
NODE = "WheelClearance"

ROVER, BROKEN = "contract-rover", "broken-wheels"
AS_MADE, ONE, FOUR = ("wheel-clearance-" + n for n in ("contract-rover", "one-broken-wheel", "four-broken-wheels"))
PAGE_SAVES = {ROVER: [AS_MADE], BROKEN: [ONE, FOUR]}
FOLDERS = {ROVER: os.path.join(GROUP_FOLDER, "checking", ROVER),
           BROKEN: os.path.join(GROUP_FOLDER, "non-regression", "restock", BROKEN)}
# No save is made again by _setup (see above).
START = {}
STEPS = []
PROVIDED = {GAME: [os.path.join(FOLDERS[page], save + ".sfs.zip") for page in (ROVER, BROKEN)
                   for save in PAGE_SAVES[page]]}
SAVES = {page: {install: saves for install in INSTALLS} for page, saves in PAGE_SAVES.items()}
GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME)

PARTS = 31
# The wheels, by persistent id: the two TR-2L, the first the one broken in ONE, then the two RoveMax M1.
WHEELS = [162334309, 2031254913, 2247391620, 1295216870]
BROKEN_WHEELS = {AS_MADE: 0, ONE: 1, FOUR: 4}

TRIALS = 3
# A rover thrown up on Minmus takes about ten seconds to come down; it can then be thrown again, higher.
SECONDS = 30
# One sample every other physics step: 25 a second.
INTERVAL = 2
SAMPLES_FILE = "wheel-clearance-samples.json"

SET_DOWN = r"ground contact! - error\. Moving Vessel\s+up ([\d.]+)m"
RAISED = r"\[NMW/WheelClearance\] .*: set down ([\d.]+) m higher than stock, on the tyre of (\S+)"
LEFT_OUT = r"\[NMW/WheelClearance\] .*retracted or broken, not measured"
FLIGHT = r"initializing flight mode"
LOG = [("Wheel Clearance on", r"\[NMW/WheelClearance\] Wheel clearance fix installed"),
       ("initializing flight mode", FLIGHT),
       ("exploded", r"Exploded!!")]


# --- Setting up --------------------------------------------------------------------------------------------------

def setup_page(description, page):
    """The setup of a page: GROUP.setup_page; then, on the install with this mod, logLevel = Debug in its
    WheelClearance node."""
    GROUP.setup_page(description, page)
    if "--list-installs" in sys.argv[1:]:
        return
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--install")
    if parser.parse_known_args()[0].install in WITH_THIS_MOD:
        construction.set_log_level(ksptest.ksp_folder(), NODE)


# --- Playing -----------------------------------------------------------------------------------------------------

VESSEL = [("speed", "srfSpeed"), ("height", "heightFromTerrain"), ("parts", "parts.Count"),
          ("top", "transform.up"), ("up", "upAxis")]


def sample(ksp, label):
    """Samples the rover for SECONDS; the table goes to the raw log under label."""
    reads = [dict(type="FlightGlobals", member="ActiveVessel." + member, label=name) for name, member in VESSEL]
    reads += [dict(type="ModuleWheelBase", member="isGrounded", match="part.persistentId=%d" % part,
                   label="wheel%d" % n) for n, part in enumerate(WHEELS)]
    path = os.path.join(ksp, SAMPLES_FILE)
    ksptest.call("sample_members", reads=reads, every="physics", interval=INTERVAL, seconds=SECONDS, frames=5000,
                 path=path)
    with open(path, encoding="utf-8") as f:
        table = json.load(f)
    os.remove(path)
    ksptest.entry("samples", {"label": label, "columns": table["columns"], "rows": table["rows"]})


def run_main(description, page):
    """The main of a page's run.py: each of its saves loaded TRIALS times, the rover sampled each time from the moment
    physics runs."""
    options = GROUP.run_arguments(description, page).parse_args()
    ksp = ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    for save in GROUP.saves[page][options.install]:
        ksptest.section(save)
        for n in range(1, TRIALS + 1):
            ksptest.read("load_save", folder=folder, save=save, brief=True)
            sample(ksp, "trial %d" % n)
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

def lean(row):
    """How far the rover leans from the vertical, in degrees; None when not read."""
    top, up = row["top"], row["up"]
    if not isinstance(top, list) or not isinstance(up, list):
        return None
    return math.degrees(math.acos(max(-1, min(1, sum(a * b for a, b in zip(top, up))))))


def summary(data):
    """A trial: its samples, its seconds, the top speed, the highest the root part went above its lowest height so far,
    its height at the start and at the end, the most the rover leaned and how far it leans at the end, its wheels on
    the ground and its parts at the end."""
    rows = [dict(zip(data["columns"], r)) for r in data["rows"]]
    lowest, rise = math.inf, 0
    for r in rows:
        lowest = min(lowest, r["height"])
        rise = max(rise, r["height"] - lowest)
    leans = [a for a in map(lean, rows) if a is not None]
    last = rows[-1]
    return dict(samples=len(rows), seconds=last["time"] - rows[0]["time"], speed=max(r["speed"] for r in rows),
                rise=rise, start=rows[0]["height"], height=last["height"], lean=max(leans), end=leans[-1],
                parts=last["parts"],
                wheels=sum(1 for n in range(len(WHEELS)) if last["wheel%d" % n] is True))


def flights(log):
    """What KSP.log says of each load, in order: how far the game moved the rover up, what this mod wrote."""
    found = []
    for line in ksptest.log_lines(log, "|".join((FLIGHT, SET_DOWN, RAISED, LEFT_OUT))):
        if re.search(FLIGHT, line):
            found.append({"up": None, "raised": None, "left out": 0})
        elif found:
            moved, raised = re.search(SET_DOWN, line), re.search(RAISED, line)
            if moved:
                found[-1]["up"] = moved.group(1)
            elif raised:
                found[-1]["raised"] = raised.group(1)
            else:
                found[-1]["left out"] += 1
    return found


def extract_main(page):
    """The main of a page's extract.py: argv is <raw log> <KSP.log>. A table per save, which the page shows, then a
    section the page does not show, for the validation."""
    raw, log = sys.argv[1:3]
    loads = flights(log)
    trials = [(title, e["data"]) for title, es in ksptest.parse_log(raw) for e in es if e["source"] == "samples"]
    read = [(save, data["label"], summary(data), loads[n] if n < len(loads) else {})
            for n, (save, data) in enumerate(trials)]
    for save in PAGE_SAVES[page]:
        print("## %s\n" % save)
        print(ksptest.table(
            ["trial", "`KSP.log`: moved up", "raised by this mod", "wheels left out", "top speed", "rises by",
             "height at the start", "height at the end", "leans at most", "leans at the end",
             "wheels on the ground at the end", "parts"],
            [[label, "%s m" % f.get("up"), "%s m" % f["raised"] if f.get("raised") else "no", f.get("left out"),
              "%.2f m/s" % s["speed"], "%.2f m" % s["rise"], "%.3f m" % s["start"], "%.3f m" % s["height"],
              "%.1f°" % s["lean"], "%.1f°" % s["end"], "%d of %d" % (s["wheels"], len(WHEELS)),
              "%d of %d" % (s["parts"], PARTS)]
             for title, label, s, f in read if title == save]))
        print()
    print("## Validation only\n\n### KSP.log\n")
    print(ksptest.table(["line", "count"], [[n, len(ksptest.log_lines(log, p))] for n, p in LOG]))
    print("\n### Samples\n")
    print(ksptest.table(["save", "trial", "samples", "seconds"],
                        [[save, label, s["samples"], "%.1f" % s["seconds"]] for save, label, s, _ in read]))


# --- Validating --------------------------------------------------------------------------------------------------

def values(rows, column):
    """The numbers of a column, one per trial."""
    return [first(r[column]) for r in rows]


def every(checks, claim, rows, column, test, fix=False):
    """A claim on every trial of a save: test holds for the number of column; none holds when no trial was read."""
    found = values(rows, column)
    return checks.check(claim, bool(found) and all(v is not None and test(v) for v in found), fix=fix,
                        detail=", ".join(r[column] for r in rows) or "not read")


def check_common(checks, tables, page, fixed):
    """The claims of both pages: this mod on with it, off without it; every load played and sampled; nothing
    breaks off."""
    log = {r["line"]: r["count"] for r in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Wheel Clearance on %s time(s)" % wanted, log.get("Wheel Clearance on") == wanted, fix=fixed,
                 detail=log.get("Wheel Clearance on", "not read"))
    loads = TRIALS * len(PAGE_SAVES[page])
    checks.check("KSP.log: %d flights started" % loads, log.get("initializing flight mode") == str(loads),
                 detail=log.get("initializing flight mode", "not read"))
    sampled = tables.get("Samples", [[]])[0]
    checks.check("%d loads sampled for %d s" % (loads, SECONDS), len(sampled) == loads and
                 all((ksptest.number(r["seconds"]) or 0) >= SECONDS * 0.8 for r in sampled),
                 detail=", ".join(r["seconds"] for r in sampled))


def validate_main(description, page, validate):
    """The main of a page's validate.py: argv is <Markdown of extract.py> --install <install>."""
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(INSTALLS))
    options = parser.parse_args()
    tables = read_markdown(options.markdown)
    checks = ksptest.Checks()
    fixed = options.install in WITH_THIS_MOD
    check_common(checks, tables, page, fixed)
    validate(checks, {save: tables.get(save, [[]])[0] for save in PAGE_SAVES[page]}, fixed)
    checks.exit()
