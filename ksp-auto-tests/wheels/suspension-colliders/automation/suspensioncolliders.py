"""What the scripts of the pages of Suspension Colliders share, on top of ksptest.py: the installs, the game and its
saves, the two wheels sampled together, the tables and the claims.

Two installs, one game: stock (without this mod) and fix (with it, as installed). Both play the sandbox game
suspension-colliders. This mod is checked whole: no install turns one of its fixes off. The setup of a page only sets
logLevel = Debug in its SuspensionColliders node, for KSP.log to tell the colliders it holds still on each wheel. The page on Kerbal Planetary Base Systems has its own two,
kpbs-stock and kpbs-fix, the same with that mod.

Two saves, made on stock, and made again with this mod by _setup/: parts lying alone on the runway of the space centre,
and others on the Mun. Two of them are TR-2L rover wheels, each a craft of its own, lying on its side. On the runway,
the first is on the springs the game gives it, the second on springs set by hand (Spring/Damper by hand, Spring Strength 2,
Damper Strength 0.35): the game does not offer them in the window of a wheel lying alone, which nothing commands, but in
the editor, or on the craft the wheel was taken off. This setting was written into the save. This mod hides those
sliders, and sets the springs of every wheel itself.

Three pages:

    lone-wheel          checked: the wheels on the runway
    lone-wheel-mun      non-regression: the wheels on the Mun
    landing-legs        non-regression, Kerbal Planetary Base Systems: a lander on each of its two landing legs, on the
                        runway then on a slope; it launches its crafts, and has its functions at the end of this file

What the scripts read (sample_members), for both wheels at once: the altitude and the vertical speed of the wheel, how
far it leans, whether its tyre touches the ground, how deep its suspension is, its spring and its damper; and KSP.log,
for this mod and the parts that explode.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import suspensioncolliders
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
KPBS_STOCK, KPBS_FIX = "kpbs-stock", "kpbs-fix"
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt", KPBS_STOCK: "mods-kpbs-stock.txt",
            KPBS_FIX: "mods-kpbs-fix.txt"}
WITH_THIS_MOD = {"fix", KPBS_FIX}
GAME = "suspension-colliders"
NODE = "SuspensionColliders"

# The pages, one save each: made on stock (the starting point), and made again from it with this mod by
# _setup/setup.py, which both installs load.
RUNWAY, MUN = "lone-wheel", "lone-wheel-mun"
STEPS = [RUNWAY, MUN]
START = {page: "suspension-colliders-" + page for page in STEPS}
SAVE_AGAIN = {page: START[page] + "-save-again" for page in STEPS}
FOLDERS = {RUNWAY: os.path.join(GROUP_FOLDER, "checking", RUNWAY),
           MUN: os.path.join(GROUP_FOLDER, "non-regression", "stock", MUN)}
LEGS = "landing-legs"
LEGS_FOLDER = os.path.join(GROUP_FOLDER, "non-regression", "kerbal-planetary-base-systems", LEGS)
LANDERS = {"Bigfoot": "suspension-colliders-bigfoot.craft", "Little Bigfoot": "suspension-colliders-little-bigfoot.craft"}
PROVIDED = {GAME: [os.path.join(FOLDERS[page], START[page] + ".sfs.zip") for page in STEPS]}
SAVES = {page: {install: [SAVE_AGAIN[page]] for install in ("stock", "fix")} for page in STEPS}
SAVES[LEGS] = {KPBS_STOCK: [], KPBS_FIX: []}
GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME,
                      crafts={LEGS: [os.path.join(LEGS_FOLDER, craft) for craft in LANDERS.values()]})

# The two wheels of each save, by the persistent id of their part (the same in the saves made again).
WHEELS = {RUNWAY: [1982871194, 947798516], MUN: [2133485409, 1113795404]}
WHEEL_PART = "wheelMed"

# The springs of each wheel in its save: left to the game, or set by hand. On the runway, Damper Strength 0.35, not 0.5:
# the game keeps the damper it had until the new one differs by more than 1.05, and one load out of three 0.5 was left
# at 4 instead of 3, enough to calm the wheel (2026-12-23).
GAMES, BY_HAND = "the game's", "set by hand"
SPRINGS = {RUNWAY: [GAMES, BY_HAND], MUN: [BY_HAND, BY_HAND]}

LOADS = 3
# How long the wheels are left before they are sampled, in seconds: on stock, one thrown at the load comes down on the
# runway within 10 s. On the Mun they are sampled from the load, and the row is read over the last seconds.
SETTLE_S = {RUNWAY: 30, MUN: 0}
SAMPLED_S = {RUNWAY: 20, MUN: 60}
LAST_S = {RUNWAY: None, MUN: 15}
# One sample every other physics step, 25 a second; on the Mun, every fifth, 10 a second.
INTERVAL = {RUNWAY: 2, MUN: 5}
SAMPLES_FILE = "suspension-colliders-samples.json"

LOG = [("Suspension Colliders on", r"\[NMW/SuspensionColliders\] SuspensionColliders installed"),
       ("bracket held still", r"\[NMW/SuspensionColliders\] .*wheelMed: obj_bracketCollider no longer moved by"),
       ("exploded", r"Exploded!!"),
       ("initializing flight mode", r"initializing flight mode")]


# --- Setting up --------------------------------------------------------------------------------------------------

def setup_page(description, page):
    """The setup of a page: GROUP.setup_page; then, on the install with this mod, logLevel = Debug in its node."""
    construction.setup_page(GROUP, description, page, NODE)
    if "--list-installs" not in sys.argv[1:] and KPBS_FIX in sys.argv[1:]:
        construction.set_log_level(ksptest.ksp_folder(), NODE)


# --- Playing -----------------------------------------------------------------------------------------------------

WHEEL = [("alt", "vessel.altitude"), ("vertical", "vessel.verticalSpeed"), ("top", "transform.up"),
         ("up", "vessel.upAxis"), ("grounded", "Wheel.currentState.grounded"),
         ("depth", "Wheel.currentState.contactDepth"), ("centre", "Wheel.wheelCollider.center.y"),
         ("travel", "Wheel.wheelCollider.lastRuntimeSuspensionTravel"),
         ("spring", "Wheel.wheelCollider.springRate"), ("damper", "Wheel.wheelCollider.damperRate"),
         ("parts", "vessel.parts.Count")]


def sample(ksp, page, load_number):
    """Samples both wheels; the table goes to the raw log."""
    reads = [dict(type="ModuleWheelBase", member=member, match="part.persistentId=%d" % part,
                  label="w%d_%s" % (n, name)) for n, part in enumerate(WHEELS[page]) for name, member in WHEEL]
    path = os.path.join(ksp, SAMPLES_FILE)
    ksptest.call("sample_members", reads=reads, every="physics", interval=INTERVAL[page], seconds=SAMPLED_S[page],
                 frames=5000, path=path)
    with open(path, encoding="utf-8") as f:
        table = json.load(f)
    os.remove(path)
    ksptest.entry("samples", {"load": load_number, "columns": table["columns"], "rows": table["rows"]})


def load(folder, save):
    """Loads save, the windows of the Diags hidden, and waits until every craft lies still (_setup)."""
    ksptest.read("load_save", folder=folder, save=save)
    ksptest.hide_diag_windows()
    ksptest.wait_for_rest(speed=0.02, least=15, most=120)


def run_main(description, page):
    """The main of a page's run.py: its save loaded LOADS times in a row, both wheels sampled each time."""
    options = GROUP.run_arguments(description, page).parse_args()
    ksp = ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    ksptest.section(page)
    for n in range(1, LOADS + 1):
        ksptest.read("load_save", folder=folder, save=GROUP.saves[page][options.install][0], brief=True)
        ksptest.wait(SETTLE_S[page])
        sample(ksp, page, n)
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

def rows_of(data, wheel):
    """The samples of a wheel, as dicts: time, what WHEEL reads, its lean in degrees, and its compression while its tyre
    touches the ground (contact depth less the collider's centre, over the travel: 1 on its end-stop), else None."""
    at = {name: n for n, name in enumerate(data["columns"])}
    found = []
    for raw in data["rows"]:
        r = {name: raw[at["w%d_%s" % (wheel, name)]] for name, _ in WHEEL}
        r["time"] = raw[at["time"]]
        if not isinstance(r["alt"], (int, float)):
            continue
        dot = sum(a * b for a, b in zip(r["top"], r["up"]))
        r["lean"] = math.degrees(math.acos(max(-1.0, min(1.0, dot))))
        r["compression"] = ((r["depth"] - (r["centre"] or 0)) / r["travel"]
                            if r["grounded"] is True and r["travel"] else None)
        found.append(r)
    return found


def summary(rows, last=None):
    """A wheel over its samples, or the last seconds of them: its spring and damper, its top vertical speed, how far it
    goes up and down, how many times a second it goes up again, the share of the steps its tyre touches the ground, the
    range of its compression, its lean at the end. Over all of them: the highest it went above its first sample, and
    where it ends from there."""
    kept = [r for r in rows if last is None or r["time"] >= rows[-1]["time"] - last]
    seconds = kept[-1]["time"] - kept[0]["time"]
    speeds = [r["vertical"] for r in kept]
    heights = [r["alt"] for r in kept]
    compressions = [r["compression"] for r in kept if r["compression"] is not None]
    return dict(spring=kept[-1]["spring"], damper=kept[-1]["damper"], speed=max(abs(v) for v in speeds) * 1000,
                hop=(max(heights) - min(heights)) * 1000,
                hops=sum(1 for a, b in zip(speeds, speeds[1:]) if a < 0 <= b) / seconds,
                tyre=sum(1 for r in kept if r["grounded"] is True) / len(kept),
                compression=(min(compressions), max(compressions)) if compressions else None,
                lean=kept[-1]["lean"], highest=(max(r["alt"] for r in rows) - rows[0]["alt"]) * 1000,
                moved=(rows[-1]["alt"] - rows[0]["alt"]) * 1000, parts=rows[-1]["parts"])


def extract_main(page):
    """The main of a page's extract.py: argv is <raw log> <KSP.log>. The table of the wheels, which the page shows, then
    a section the page does not show, for the validation."""
    raw, log = sys.argv[1:3]
    sampled = [e["data"] for _, es in ksptest.parse_log(raw) for e in es if e["source"] == "samples"]
    rows = []
    for data in sampled:
        for wheel in range(len(WHEELS[page])):
            s = summary(rows_of(data, wheel), LAST_S[page])
            rows.append([data["load"], wheel + 1, SPRINGS[page][wheel], "%.0f kN/m" % s["spring"], "%.1f" % s["damper"],
                         "%.1f mm/s" % s["speed"], "%.1f mm" % s["hop"], "%.1f" % s["hops"],
                         "%.0f %%" % (s["tyre"] * 100),
                         "none" if s["compression"] is None else "%.2f to %.2f" % s["compression"],
                         "%.0f°" % s["lean"], "%.1f mm" % s["highest"], "%+.1f mm" % s["moved"]])
    print("## The wheels\n")
    print(ksptest.table(["load", "wheel", "springs in the save", "spring", "damper", "top vertical speed",
                         "goes up and down by", "times a second", "tyre on the ground", "compression", "leans", "highest", "moved"], rows))
    print("\n## Validation only\n\n### KSP.log\n")
    print(ksptest.table(["line", "count"], [[n, len(ksptest.log_lines(log, p))] for n, p in LOG]))
    print("\n### Samples\n")
    print(ksptest.table(["load", "samples", "seconds"], [
        [d["load"], len(d["rows"]),
         "%.1f" % (d["rows"][-1][d["columns"].index("time")] - d["rows"][0][d["columns"].index("time")])]
        for d in sampled]))


# --- Validating --------------------------------------------------------------------------------------------------

def every(checks, claim, rows, column, test, fix=False):
    """A claim on every row: test holds for the number of column; none holds when no row was read."""
    found = [first(r[column]) for r in rows]
    return checks.check(claim, bool(found) and all(v is not None and test(v) for v in found), fix=fix,
                        detail=", ".join(r[column] for r in rows) or "not read")


def check_common(checks, tables, page, fixed):
    """The claims of both pages: this mod on with it, off without it, the bracket of the wheels held still; every load
    played and sampled; nothing explodes."""
    log = {r["line"]: ksptest.number(r["count"]) for r in tables.get("KSP.log", [[]])[0]}
    checks.check("KSP.log: Suspension Colliders on %d time(s)" % fixed, log.get("Suspension Colliders on") == fixed,
                 fix=fixed, detail="%s" % log.get("Suspension Colliders on"))
    if fixed:
        checks.check("KSP.log: the bracket of both wheels held still at every load",
                     (log.get("bracket held still") or 0) >= LOADS * 2, fix=True,
                     detail="%s" % log.get("bracket held still"))
    checks.check("KSP.log: %d flights started at least" % LOADS, (log.get("initializing flight mode") or 0) >= LOADS,
                 detail="%s" % log.get("initializing flight mode"))
    checks.check("KSP.log: nothing exploded", log.get("exploded") == 0, detail="%s" % log.get("exploded"))
    sampled = tables.get("Samples", [[]])[0]
    checks.check("%d loads sampled for %d s" % (LOADS, SAMPLED_S[page]), len(sampled) == LOADS and
                 all((ksptest.number(r["seconds"]) or 0) >= SAMPLED_S[page] * 0.8 for r in sampled),
                 detail=", ".join("%s s" % r["seconds"] for r in sampled))


def validate_main(description, page, validate):
    """The main of a page's validate.py: argv is <Markdown of extract.py> --install <install>. validate checks
    the rows of the table."""
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(INSTALLS))
    options = parser.parse_args()
    tables = read_markdown(options.markdown)
    checks = ksptest.Checks()
    fixed = options.install in WITH_THIS_MOD
    check_common(checks, tables, page, fixed)
    validate(checks, tables.get("The wheels", [[]])[0], fixed)
    checks.exit()


# --- The save made again with this mod (_setup/, construction.py) -------------------------------------------------

SAVED_COLUMNS = ("situation", "parts")
SAVED_CLAIM = "the save holds the two wheels, each a craft alone, landed, as the save it started from"
terrain_module = damperbounce.terrain_module
read_scene = damperbounce.read_scene
extract_scene = damperbounce.extract_scene
read_files = damperbounce.read_files
extract_files = damperbounce.extract_files
check_files = damperbounce.check_files


def in_save(vessel, page):
    """The wheels lying alone."""
    return vessel["parts"] == [WHEEL_PART]


def check_scene(checks, tables, page):
    """Both wheels loaded."""
    loaded = [r for r in tables.get("Saved again with this mod", [[]])[0] if "TR-2L" in r["vessel"]]
    checks.check("both wheels loaded, landed", [r["situation"] for r in loaded] == ["LANDED"] * 2,
                 detail=", ".join("%s %s" % (r["vessel"], r["situation"]) for r in loaded))


def saved_wanted(page):
    """The two wheels."""
    return [("LANDED", "1")] * 2


# --- The landing legs of Kerbal Planetary Base Systems -----------------------------------------------------------

LAUNCHES = 2
RUNWAY_PLACE, SLOPE = "runway", "slope"
# A slope in the mountains west of the space centre: the lander leans 10 to 12 degrees on it.
SLOPE_AT = dict(latitude=1.0, longitude=-78.0)
LANDER_SETTLE_S, LANDER_SAMPLED_S = 5, 20
LEGS_EACH, LANDER_PARTS = 4, 6
KERBIN_RADIUS = 600000

LANDER = [("alt", "altitude"), ("lat", "latitude"), ("lon", "longitude"), ("speed", "srf_velocity.magnitude"),
          ("top", "transform.up"), ("up", "upAxis"), ("parts", "parts.Count")]
# The collider of the foot hangs under the suspension's transform on stock; this mod moves it up to that transform's
# parent: looked for from there, it is found on both.
PAD = "suspensionTransform.parent.[UnityEngine.BoxCollider].0."
HOLDER = PAD + "transform.parent.name"
LEG = [PAD + m for m in ("name", "center", "size", "transform.position", "transform.right", "transform.up",
                         "transform.forward", "transform.lossyScale")] + [
    HOLDER, "wheel.currentState.grounded", "wheel.currentState.suspensionCompression",
    "wheel.wheelCollider.springRate", "wheel.wheelCollider.visualHit.point"]

LEGS_LOG = [("Suspension Colliders on", LOG[0][1]),
            ("foot of the Bigfoot held still", r"\[NMW/SuspensionColliders\] .*Landing\.Leg\.g: PneumaCollider no longer moved"),
            ("foot of the Little Bigfoot held still",
             r"\[NMW/SuspensionColliders\] .*Landing\.Leg2\.g: footCollider no longer moved"),
            ("exploded", r"Exploded!!")]


def read_lander(ksp, craft, launch, place):
    """Samples the lander on its legs, then reads each leg once; both go to the raw log."""
    ksptest.wait(LANDER_SETTLE_S)
    path = os.path.join(ksp, SAMPLES_FILE)
    reads = [dict(type="FlightGlobals", member="ActiveVessel." + member, label=name) for name, member in LANDER]
    ksptest.call("sample_members", reads=reads, every="physics", interval=5, seconds=LANDER_SAMPLED_S, frames=5000,
                 path=path)
    with open(path, encoding="utf-8") as f:
        table = json.load(f)
    os.remove(path)
    of = {"craft": craft, "launch": launch, "place": place}
    ksptest.entry("samples", dict(of, columns=table["columns"], rows=table["rows"]))
    up = ksptest.call("get_member", type="FlightGlobals", member="upAxis")["value"]
    parts = ksptest.call("list_parts", brief=True)
    parts = parts["parts"] if isinstance(parts, dict) else parts
    legs = [ksptest.call("get_member", type="ModuleWheelSuspension", match="part.persistentId=%s" % p["id"],
                         members=LEG)["values"] for p in parts if "Landing" in p["name"]]
    ksptest.entry("legs", dict(of, up=up, legs=legs))


def run_legs_main(description):
    """The main of run.py of landing-legs: each lander launched on the runway LAUNCHES times, read there, then set down
    on the slope and read again."""
    options = GROUP.run_arguments(description, LEGS).parse_args()
    ksp = ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.section(LEGS)
    for craft, path in LANDERS.items():
        for launch in range(1, LAUNCHES + 1):
            ksptest.call("open_game", folder=folder)
            ksptest.read("launch_vessel", craft="VAB/" + path, site="Runway")
            ksptest.hide_diag_windows()
            ksptest.read("list_vessels", loaded=True)
            read_lander(ksp, craft, launch, RUNWAY_PLACE)
            ksptest.read("set_position", **SLOPE_AT)
            read_lander(ksp, craft, launch, SLOPE)
    ksptest.finish(options)


def dot(a, b):
    return sum(p * q for p, q in zip(a, b))


def vector(v):
    return [v["x"], v["y"], v["z"]] if isinstance(v, dict) else list(v)


def pad_height(leg, up):
    """The lowest corner of the box of a foot above the ground its wheel touches, in mm: its size and centre are in the
    scale of its model."""
    axes = [vector(leg[PAD + "transform." + k]) for k in ("right", "up", "forward")]
    scale, centre, size = (vector(leg[PAD + k]) for k in ("transform.lossyScale", "center", "size"))
    position = vector(leg[PAD + "transform.position"])
    ground = vector(leg["wheel.wheelCollider.visualHit.point"])
    height = dot([p - q for p, q in zip(position, ground)], up)
    for axis, s, c, z in zip(axes, scale, centre, size):
        height += s * c * dot(axis, up) - abs(s * z * dot(axis, up)) / 2
    return height * 1000


def extract_legs_main():
    """The main of extract.py of landing-legs: argv is <raw log> <KSP.log>. The table the page shows, then a section it
    does not show."""
    raw, log = sys.argv[1:3]
    entries = [e for _, es in ksptest.parse_log(raw) for e in es]
    legs = {(d["craft"], d["launch"], d["place"]): d for d in (e["data"] for e in entries if e["source"] == "legs")}
    rows, counts = [], []
    for data in (e["data"] for e in entries if e["source"] == "samples"):
        key = (data["craft"], data["launch"], data["place"])
        r = [dict(zip(data["columns"], row)) for row in data["rows"]]
        a, b = r[0], r[-1]
        north = math.radians(b["lat"] - a["lat"]) * KERBIN_RADIUS
        east = math.radians(b["lon"] - a["lon"]) * KERBIN_RADIUS * math.cos(math.radians(a["lat"]))
        heights = [x["alt"] for x in r]
        read, up = legs[key]["legs"], vector(legs[key]["up"])
        pads = [pad_height(leg, up) for leg in read]
        springs = [leg["wheel.wheelCollider.springRate"] for leg in read]
        depth = [leg["wheel.currentState.suspensionCompression"] for leg in read]
        lean = math.degrees(math.acos(max(-1.0, min(1.0, dot(vector(b["top"]), vector(b["up"]))))))
        rows.append([key[0], key[1], key[2], "%.3f m" % b["alt"], "%.1f mm" % (math.hypot(north, east) * 1000),
                     "%.1f mm" % ((max(heights) - min(heights)) * 1000), "%.1f°" % lean,
                     sum(1 for leg in read if leg["wheel.currentState.grounded"] is True),
                     "%.1f to %.1f kN/m" % (min(springs), max(springs)), "%.2f to %.2f" % (min(depth), max(depth)),
                     "%.0f to %.0f mm" % (min(pads), max(pads)), ", ".join(sorted({leg[HOLDER] for leg in read}))])
        counts.append([key[0], key[1], key[2], "%.1f" % (b["time"] - a["time"]), b["parts"], len(read)])
    print("## The landers\n")
    print(ksptest.table(["lander", "launch", "place", "altitude", "drifts by", "goes up and down by", "leans",
                         "legs on the ground", "springs", "compression", "foot collider above the ground",
                         "foot collider under"], rows))
    print("\n## Validation only\n\n### KSP.log\n")
    print(ksptest.table(["line", "count"], [[n, len(ksptest.log_lines(log, p))] for n, p in LEGS_LOG]))
    print("\n### Samples\n")
    print(ksptest.table(["lander", "launch", "place", "seconds", "parts", "legs"], counts))


# On stock a lander creeps, by 1 to 3 mm/s: another fault (Wheel Creep). It stands all the same.
STANDS_DRIFT_MM, STILL_DRIFT_MM, STILL_HOP_MM = 200, 2, 1


def validate_legs_main(description):
    """The main of validate.py of landing-legs: argv is <Markdown of extract.py> --install <install>."""
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=[KPBS_STOCK, KPBS_FIX])
    options = parser.parse_args()
    tables = read_markdown(options.markdown)
    checks, fixed = ksptest.Checks(), options.install in WITH_THIS_MOD
    log = {r["line"]: ksptest.number(r["count"]) for r in tables.get("KSP.log", [[]])[0]}
    checks.check("KSP.log: Suspension Colliders on %d time(s)" % fixed, log.get("Suspension Colliders on") == fixed,
                 fix=fixed, detail="%s" % log.get("Suspension Colliders on"))
    checks.check("KSP.log: nothing exploded", log.get("exploded") == 0, detail="%s" % log.get("exploded"))
    rows, sampled = tables.get("The landers", [[]])[0], tables.get("Samples", [[]])[0]
    wanted = len(LANDERS) * LAUNCHES * 2
    checks.check("%d readings of %d s, every part there" % (wanted, LANDER_SAMPLED_S), len(sampled) == wanted and all(
        (ksptest.number(r["seconds"]) or 0) >= LANDER_SAMPLED_S * 0.8 and r["parts"] == str(LANDER_PARTS)
        and r["legs"] == str(LEGS_EACH) for r in sampled), detail=", ".join("%s s" % r["seconds"] for r in sampled))
    every(checks, "all four legs on the ground", rows, "legs on the ground", lambda v: v == LEGS_EACH)
    every(checks, "the lander stands where it was set down: it drifts by less than %d mm" % STANDS_DRIFT_MM, rows,
          "drifts by", lambda v: v < STANDS_DRIFT_MM)
    every(checks, "it stands up: it leans less than 20°", rows, "leans", lambda v: v < 20)
    every(checks, "the collider of no foot touches the ground", rows, "foot collider above the ground", lambda v: v > 0)
    if fixed:
        for leg in LANDERS:
            count = log.get("foot of the %s held still" % leg) or 0
            checks.check("KSP.log: the foot of the %s held still on every leg" % leg, count >= LEGS_EACH * LAUNCHES,
                         fix=True, detail="%d" % count)
        every(checks, "the lander lies still: it drifts by less than %g mm" % STILL_DRIFT_MM, rows, "drifts by",
              lambda v: v < STILL_DRIFT_MM, fix=True)
        every(checks, "it goes up and down by less than %g mm" % STILL_HOP_MM, rows, "goes up and down by",
              lambda v: v < STILL_HOP_MM, fix=True)
    checks.exit()
