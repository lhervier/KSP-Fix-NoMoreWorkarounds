"""What the scripts of "Checking the scatter density" share, on top of ksptest.py: the installs, the game and its save,
the protocol played with KSP Diag - Scatter, and the tables of its page.

Two installs, one game: stock (without this mod) and fix (with it, as installed), both playing the sandbox game
scatter-density. This mod is checked whole: no install turns one of its fixes off.

KSP Diag - Scatter lists the ten objects of scatter nearest to the craft, the nearest first, each named after its quad,
its kind of scatter and its rank in its holder (the same object has the same name every time stock grows it), with its
distance to the craft and its root point, where the origin of its model is drawn: its distance to the centre of the body
(RootMm), that of the ground right under it (GroundMm), and the difference (AboveGroundMm). Everything read goes to the
raw log; KSP.log is only read for what this mod writes, and for the versions.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import scatterdensity
    from scatterdensity import ksptest
"""
import math
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
CHECKING = os.path.join(os.path.dirname(AUTOMATION), "checking")
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt"}
GAME = "scatter-density"

# The page "Back from a beach": its save, a copy of scatter-loading-kerbin of the scatter's checked pages, a Mk1
# command pod landed on Kerbin, about 8 km north-west of the KSC.
BEACH = "back-from-a-beach"
BEACH_SAVE = "scatter-density-" + BEACH

# Where the pod goes, latitude and longitude in degrees: the middle of the island of the Island Airfield, south-east of
# the KSC, about 30 km from home; small enough for its terrain to be beach on every side.
ISLAND = (-1.51, -72.02)

PROVIDED = {GAME: [os.path.join(CHECKING, BEACH, BEACH_SAVE + ".sfs.zip")]}
SAVES = {BEACH: {i: [BEACH_SAVE] for i in INSTALLS}}

GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME)

# --- Playing -----------------------------------------------------------------------------------------------------


def wait_for_list(least=8, most=90):
    """What the protocol asks a player: watch the list of the nearest objects until it names the same objects, at the
    same root points, three times in a row a second apart, and least seconds have passed. The scatter is built over
    several frames once the ground is. An empty list counts: there may be no scatter at all. Writes the list it
    settled on to the raw log; raises when it did not settle within most seconds."""
    seen, waited = [], 0
    while waited <= most:
        nearby = ksptest.call("scatter_list")["nearby"]
        seen.append([(n["Scatter"], n["RootMm"]) for n in nearby])
        if waited >= least and len(seen) >= 3 and seen[-1] == seen[-2] == seen[-3]:
            ksptest.entry("scatter_list", {"nearby": nearby, "waited": waited})
            return nearby
        ksptest.wait(1)
        waited += 1
    raise SystemExit("the list of the nearest objects of scatter did not settle within %d s" % most)


def stop(title, where):
    """One stop of a protocol: puts the pod down at where, (latitude, longitude), as Set Position of the Alt+F12 menu
    does, keeping its attitude, and reads the list of the nearest objects once it has settled. One section."""
    ksptest.section(title)
    ksptest.read("set_position", latitude=where[0], longitude=where[1], timeout=120)
    return wait_for_list()


def home_of(save_state):
    """Where the save lands the pod: (latitude, longitude)."""
    vessel = save_state["vessel"]
    return vessel["latitude"], vessel["longitude"]


def play_beach(options, save):
    """Plays the protocol of "Back from a beach": loads the save, puts the pod down where it stands ("home"), then on
    the island ("the island"), then home again ("home again"), reading the nearest objects at each stop. It never
    saves the game."""
    ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    ksptest.section("load")
    home = home_of(ksptest.read("load_save", folder=folder, save=save))
    ksptest.call("scatter_show_window", visible=False)
    stop("home", home)
    stop("the island", ISLAND)
    stop("home again", home)
    ksptest.finish(options)


# --- Reading the raw log -------------------------------------------------------------------------------------------

def stops(raw):
    """The stops of a raw log, in order: [(title, pod position {latitude, longitude} or None, list or None)]."""
    found = []
    for title, entries in ksptest.parse_log(raw):
        if title in (None, "load", "end"):
            continue
        placed = [e["data"] for e in entries if e["source"] == "set_position" and isinstance(e.get("data"), dict)]
        lists = [e["data"]["nearby"] for e in entries if e["source"] == "scatter_list"]
        vessel = placed[-1].get("vessel") if placed else None
        found.append((title, vessel, lists[-1] if lists else None))
    return found


def metres_between(a, b, radius=600000.0):
    """How far apart two positions of Kerbin are, in metres, on the ground."""
    north = math.radians(b["latitude"] - a["latitude"]) * radius
    east = math.radians(b["longitude"] - a["longitude"]) * radius * math.cos(math.radians(a["latitude"]))
    return math.hypot(north, east)


# --- Writing the tables --------------------------------------------------------------------------------------------

def kinds(nearby):
    """The kinds of scatter of a list, counted: 9 `Grass00`, 1 `Tree00`."""
    counts = {}
    for n in nearby:
        counts[n["Kind"]] = counts.get(n["Kind"], 0) + 1
    return ", ".join("%d `%s`" % (c, k) for k, c in sorted(counts.items(), key=lambda kc: (-kc[1], kc[0]))) or "none"


def metres(v):
    return "none" if v is None else format(v, ",.1f")


def mm(v, decimals=3):
    return "none" if v is None else format(v, ",.%df" % decimals)


def stops_table(found):
    """The table of the stops: where the pod stood, how many objects the list gave, the nearest, their kinds."""
    rows = []
    for n, (title, vessel, nearby) in enumerate(found, 1):
        nearby = nearby or []
        rows.append([n, title,
                     "none" if not vessel else "%.5f, %.5f" % (vessel["latitude"], vessel["longitude"]),
                     len(nearby), metres(nearby[0]["DistanceM"]) if nearby else "none", kinds(nearby)])
    return ksptest.table(["stop", "where", "pod at (latitude, longitude)", "objects listed",
                          "the nearest, from the pod (m)", "kinds"], rows)


def again_table(first, again):
    """The objects of a first visit, found again or not at the second: by name, the order of the first."""
    by_name = {n["Scatter"]: n for n in again or []}
    rows = []
    for n in first or []:
        other = by_name.get(n["Scatter"])
        change = None if other is None else other["AboveGroundMm"] - n["AboveGroundMm"]
        rows.append(["`%s`" % n["Scatter"], metres(n["DistanceM"]),
                     "found, %s m" % metres(other["DistanceM"]) if other else "gone",
                     "none" if change is None else mm(abs(change))])
    return ksptest.table(["object", "first visit, from the pod (m)", "second visit",
                          "above the ground, change (mm)"], rows)


def versions_table(log):
    names = ["KSPFixNoMoreWorkarounds", "KSPDiagScatter", "KSPUtilMCPServer"]
    found = ksptest.log_versions(log, names)
    return ksptest.table(["assembly", "version"], [[n, v or "none"] for n, v in found.items()])


# What this mod writes in KSP.log for the scatter density: once when installed, and once per body where it drops a
# negative density.
DENSITY_INSTALLED = r"\[NMW/ScatterDensity\] Scatter density fix installed"
DENSITY_DROPPED = r"\[NMW/ScatterDensity\] .*: a negative scatter density is no longer carried"
DENSITY_WARNING = r"^\[(WRN|ERR|EXC) [^\]]*\] \[NMW/ScatterDensity\]"


def non_regression_tail(log, found):
    """The section for the non-regression tests only: how far home again is from home, KSP.log and the versions."""
    print("## Non-regression only")
    print()
    print("### Stops")
    print()
    rows = []
    for title, vessel, nearby in found:
        rows.append([title, "yes" if vessel else "no", "yes" if nearby is not None else "no"])
    print(ksptest.table(["stop", "pod put down", "list read"], rows))
    print()
    homes = [v for t, v, _ in found if t in ("home", "home again") and v]
    print("### Home")
    print()
    print(ksptest.table(["between the two visits (m)"],
                        [[format(metres_between(homes[0], homes[1]), ".3f") if len(homes) == 2 else "none"]]))
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [
        ["Scatter density installed", len(ksptest.log_lines(log, DENSITY_INSTALLED))],
        ["negative density dropped", len(ksptest.log_lines(log, DENSITY_DROPPED))],
        ["Scatter density warnings and errors", len(ksptest.log_lines(log, DENSITY_WARNING))]]))
    print()
    print("### Versions")
    print()
    print(versions_table(log))


# --- The page ------------------------------------------------------------------------------------------------------

def extract_beach(raw, log):
    """The page "Back from a beach": the stops, then the objects of home, found again or not home again."""
    found = stops(raw)
    by_title = {t: nearby for t, _, nearby in found}
    print("## The stops")
    print()
    print(stops_table(found))
    print()
    print("## Home again: the objects of the first visit")
    print()
    print(again_table(by_title.get("home"), by_title.get("home again")))
    print()
    non_regression_tail(log, found)


def validate_beach(tables, install, checks):
    """The claims of "Back from a beach", from the Markdown of its extraction."""
    fixed = install == "fix"
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Scatter density fix installed %s time(s)" % wanted,
                 log.get("Scatter density installed") == wanted, fix=fixed,
                 detail=log.get("Scatter density installed", "not read"))
    checks.check("KSP.log: no warning or error of the scatter density fix",
                 log.get("Scatter density warnings and errors") == "0",
                 detail=log.get("Scatter density warnings and errors", "not read"))
    stops_rows = tables.get("The stops", [[]])[0]
    titles = [r["where"] for r in stops_rows]
    checks.check("three stops: home, the island, home again", titles == ["home", "the island", "home again"],
                 detail=", ".join(titles) or "none")
    put = tables.get("Stops", [[]])[0]
    checks.check("the pod put down and the list read at every stop",
                 bool(put) and all(r["pod put down"] == "yes" and r["list read"] == "yes" for r in put),
                 detail="; ".join("%s: %s, %s" % (r["stop"], r["pod put down"], r["list read"]) for r in put) or "none")
    home = tables.get("Home", [[]])[0]
    apart = ksptest.number(home[0]["between the two visits (m)"]) if home else None
    checks.check("home again within 5 m of home", apart is not None and apart <= 5.0,
                 detail="%s m" % (home[0]["between the two visits (m)"] if home else "none"))
    first = stops_rows[0] if stops_rows else {}
    checks.check("home: ten objects listed", first.get("objects listed") == "10",
                 detail=first.get("objects listed", "none"))
    again = tables.get("Home again: the objects of the first visit", [[]])[0]
    lost = [r["object"] for r in again if r["second visit"] == "gone"]
    if not fixed:
        checks.check("home again: at least half of the objects of home gone",
                     bool(again) and 2 * len(lost) >= len(again), "%d of %d gone" % (len(lost), len(again)))
    else:
        checks.check("home again: every object of home found again", bool(again) and not lost, fix=True,
                     detail="%d of %d found again%s" % (len(again) - len(lost), len(again),
                                                        "; gone: " + ", ".join(lost) if lost else ""))
    changes = [ksptest.number(r["above the ground, change (mm)"]) for r in again if r["second visit"] != "gone"]
    checks.check("home again: every object found again stands as high against the ground, within 1 mm",
                 all(c is not None and c <= 1.0 for c in changes),
                 detail="%d found again, largest change %s mm" % (len(changes),
                                                                 mm(max(changes)) if changes else "none"))
    return stops_rows
