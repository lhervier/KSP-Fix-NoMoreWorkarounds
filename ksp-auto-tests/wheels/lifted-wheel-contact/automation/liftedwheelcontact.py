"""What the scripts of the page of Lifted Wheel Contact share, on top of ksptest.py: the installs, the game and its save,
the two wheels sampled together, the save the tracking station lists, the tables and the claims.

Two installs, one game: stock (without this mod) and fix (with it, as installed). Both play the sandbox game
lifted-wheel-contact. This mod is checked whole: no install turns one of its fixes off. The setup of the page only sets
logLevel = Debug in its LiftedWheelContact node.

One save, lifted-wheel-contact-lone-wheel, made without this mod and loaded as it is by both installs: a kerbal on the
Mun, a crane and a truck, and six parts lying alone, each a craft of its own, two of them TR-2L rover wheels. The bracket
of a wheel saved without this mod holds it a little too high: with this mod, it comes down as the save loads, its tyre
touches the ground, then leaves it. Saved again with this mod, it would lie on its bracket from the start, its tyre would
never touch the ground, and the page would check nothing.

One page, lone-wheel (checked).

What the scripts read: both wheels at every physics step (sample_members): the situation of the vessel, whether the game
holds it landed, whether the tyre touches the ground; persistent.sfs, as the tracking station saves it: the situation
and the landed flag of the six parts; and KSP.log, for this mod and the parts that explode.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import liftedwheelcontact
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "construction"))
import construction  # noqa: E402
from construction import read_markdown, first  # noqa: E402

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
GROUP_FOLDER = os.path.dirname(AUTOMATION)
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt"}
WITH_THIS_MOD = {"fix"}
GAME = "lifted-wheel-contact"
NODE = "LiftedWheelContact"

LONE = "lone-wheel"
SAVE = "lifted-wheel-contact-" + LONE
# No save is made again by _setup (see above).
START = {}
STEPS = []
PROVIDED = {GAME: [os.path.join(GROUP_FOLDER, "checking", LONE, SAVE + ".sfs.zip")]}
SAVES = {LONE: {install: [SAVE] for install in INSTALLS}}
GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME)

# The parts lying alone, by the persistent id of their part: the two wheels, then the others.
WHEELS = [2133485409, 1113795404]
WHEEL_PART = "wheelMed"
OTHER_PARTS = ["ksp.r.largeBatteryPack", "ksp.r.largeBatteryPack", "solarPanels1", "strutCube"]

# On stock, what the save says of a wheel depends on where its bounces left it: five loads, ten wheels.
LOADS = 5
SECONDS = 30
SAMPLES_FILE = "lifted-wheel-contact-samples.json"

LOG = [("Lifted Wheel Contact on", r"\[NMW/LiftedWheelContact\] LiftedWheelContact installed"),
       ("exploded", r"Exploded!!")]


# --- Setting up --------------------------------------------------------------------------------------------------

def setup_page(description, page):
    """The setup of a page: GROUP.setup_page; then, on the install with this mod, logLevel = Debug in its node."""
    construction.setup_page(GROUP, description, page, NODE)


# --- Playing -----------------------------------------------------------------------------------------------------

WHEEL = [("situation", "vessel.situation"), ("landed", "vessel.Landed"), ("tyre", "Wheel.currentState.grounded"),
         ("altitude", "vessel.altitude")]


def sample(ksp, load):
    """Samples both wheels at every physics step for SECONDS; the table goes to the raw log."""
    reads = [dict(type="ModuleWheelBase", member=member, match="part.persistentId=%d" % part,
                  label="w%d_%s" % (n, name)) for n, part in enumerate(WHEELS) for name, member in WHEEL]
    path = os.path.join(ksp, SAMPLES_FILE)
    ksptest.call("sample_members", reads=reads, every="physics", seconds=SECONDS, frames=5000, path=path)
    with open(path, encoding="utf-8") as f:
        table = json.load(f)
    os.remove(path)
    ksptest.entry("samples", {"load": load, "columns": table["columns"], "rows": table["rows"]})


def lone_parts(path):
    """The vessels of a single part of a save on the disk, those lying alone here: the name and the persistent id of
    the part, and what the save says of the vessel, sit and landed."""
    found, vessel, depth, label, node = [], None, 0, None, None
    with open(path, encoding="utf-8") as f:
        for line in f:
            text = line.strip()
            if text == "{":
                depth += 1
                if depth == 4:
                    node = label
                    if vessel is not None and node == "PART":
                        vessel["parts"].append({})
            elif text == "}":
                depth -= 1
                if vessel is not None and depth == 2:
                    if len(vessel["parts"]) == 1:
                        part = vessel["parts"][0]
                        if part.get("name") in [WHEEL_PART] + OTHER_PARTS:
                            found.append(dict(part=part["name"], id=int(part["persistentId"]), sit=vessel.get("sit"),
                                              landed=vessel.get("landed")))
                    vessel = None
            elif " = " not in text:
                label = text
                if text == "VESSEL" and depth == 2:
                    vessel = {"parts": []}
            elif vessel is not None:
                key, value = text.split(" = ", 1)
                if depth == 3 and key in ("sit", "landed"):
                    vessel[key] = value
                elif depth == 4 and node == "PART" and key in ("name", "persistentId"):
                    vessel["parts"][-1].setdefault(key, value)
    return found


def run_main(description, page):
    """The main of a page's run.py: LOADS times in a row, the save loaded, both wheels sampled from the moment physics
    runs, then the tracking station, which saves the game, and that save read from the disk."""
    options = GROUP.run_arguments(description, page).parse_args()
    ksp = ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    ksptest.section(page)
    for n in range(1, LOADS + 1):
        ksptest.read("load_save", folder=folder, save=GROUP.saves[page][options.install][0], brief=True)
        sample(ksp, n)
        ksptest.read("go_to_scene", scene="TRACKSTATION")
        ksptest.entry("saved", {"load": n, "parts": lone_parts(os.path.join(ksp, "saves", folder, "persistent.sfs"))})
        # A save loads from the space centre or in flight only.
        ksptest.read("go_to_scene", scene="SPACECENTER")
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

def summary(data, wheel):
    """A wheel over a load: how many times its tyre left the ground; the steps it lay on its bracket alone (the game
    holds it landed, its tyre off the ground), and how many of them read SUB_ORBITAL; the highest it went above where
    it was loaded."""
    at = {name: n for n, name in enumerate(data["columns"])}
    rows = [{name: raw[at["w%d_%s" % (wheel, name)]] for name, _ in WHEEL} for raw in data["rows"]]
    rows = [r for r in rows if isinstance(r["landed"], bool) and isinstance(r["tyre"], bool)]
    alone = [r for r in rows if r["landed"] and not r["tyre"]]
    return dict(lifts=sum(1 for a, b in zip(rows, rows[1:]) if a["tyre"] and not b["tyre"]), alone=len(alone),
                wrong=sum(1 for r in alone if r["situation"] == "SUB_ORBITAL"),
                highest=max(r["altitude"] for r in rows) - rows[0]["altitude"])


def extract_main(page):
    """The main of a page's extract.py: argv is <raw log> <KSP.log>. The tables the page shows, then a section it does
    not show, for the validation."""
    raw, log = sys.argv[1:3]
    entries = [e for _, es in ksptest.parse_log(raw) for e in es]
    samples = [e["data"] for e in entries if e["source"] == "samples"]
    saved = {e["data"]["load"]: e["data"]["parts"] for e in entries if e["source"] == "saved"}
    rows = []
    for data in samples:
        for n, part in enumerate(WHEELS):
            s = summary(data, n)
            kept = next((p for p in saved.get(data["load"], []) if p["id"] == part), {})
            rows.append([data["load"], n + 1, "%.2f m" % s["highest"], s["lifts"], s["alone"], s["wrong"],
                         "%.1f %%" % (100.0 * s["wrong"] / s["alone"]) if s["alone"] else "none",
                         kept.get("sit", "gone"), kept.get("landed", "gone")])
    print("## The wheels\n")
    print(ksptest.table(["load", "wheel", "highest", "tyre left the ground", "steps on its bracket alone",
                         "read SUB_ORBITAL", "share", "sit in the save", "landed in the save"], rows))
    print("\n## The other parts\n")
    print(ksptest.table(["load", "part", "sit in the save", "landed in the save"],
                        [[load, p["part"], p["sit"], p["landed"]] for load, parts in sorted(saved.items())
                         for p in parts if p["part"] != WHEEL_PART]))
    print("\n## Validation only\n\n### KSP.log\n")
    print(ksptest.table(["line", "count"], [[n, len(ksptest.log_lines(log, p))] for n, p in LOG]))
    print("\n### Samples\n")
    print(ksptest.table(["load", "samples", "seconds"], [
        [d["load"], len(d["rows"]),
         "%.1f" % (d["rows"][-1][d["columns"].index("time")] - d["rows"][0][d["columns"].index("time")])]
        for d in samples]))


# --- Validating --------------------------------------------------------------------------------------------------

def every(checks, claim, rows, column, test, fix=False):
    """A claim on every row: test holds for the number of column; none holds when no row was read."""
    found = [first(r[column]) for r in rows]
    return checks.check(claim, bool(found) and all(v is not None and test(v) for v in found), fix=fix,
                        detail=", ".join(r[column] for r in rows) or "not read")


def saved_as(row):
    """What the save says of a part: "SUB_ORBITAL, landed True"."""
    return "%s, landed %s" % (row["sit in the save"], row["landed in the save"])


def check_common(checks, tables, fixed):
    """The claims of both installs: this mod on with it, off without it; every load played and sampled; the parts that
    are not wheels saved landed."""
    log = {r["line"]: ksptest.number(r["count"]) for r in tables.get("KSP.log", [[]])[0]}
    checks.check("KSP.log: Lifted Wheel Contact on %d time(s)" % fixed, log.get("Lifted Wheel Contact on") == fixed,
                 fix=fixed, detail="%s" % log.get("Lifted Wheel Contact on"))
    sampled = tables.get("Samples", [[]])[0]
    checks.check("%d loads sampled for %d s" % (LOADS, SECONDS), len(sampled) == LOADS and
                 all((ksptest.number(r["seconds"]) or 0) >= SECONDS * 0.8 for r in sampled),
                 detail=", ".join("%s s" % r["seconds"] for r in sampled))
    others = tables.get("The other parts", [[]])[0]
    checks.check("the batteries, the solar panels and the strut saved landed at every load",
                 sorted(r["part"] for r in others) == sorted(OTHER_PARTS * LOADS)
                 and all(saved_as(r) == "LANDED, landed True" for r in others),
                 detail=", ".join(sorted({saved_as(r) for r in others})) or "not read")


def validate_main(description, page, validate):
    """The main of a page's validate.py: argv is <Markdown of extract.py> --install <install>. validate checks the rows
    of the wheels."""
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(INSTALLS))
    options = parser.parse_args()
    tables = read_markdown(options.markdown)
    checks, fixed = ksptest.Checks(), options.install in WITH_THIS_MOD
    check_common(checks, tables, fixed)
    validate(checks, tables.get("The wheels", [[]])[0], fixed)
    checks.exit()
