"""What the scripts of "Checking the scatter" share, on top of ksptest.py: the installs, the game and its saves, the
protocols played with KSP Diag - Scatter, and the tables of the three checked pages and of the non-regression test on
stock, "The scatter holders".

Two installs, one game: stock (without this mod) and fix (with it, as installed), both playing the sandbox game
scatter. This mod is checked whole: no install turns its scatter fix off.

KSP Diag - Scatter lists the objects of scatter nearest to the craft, each read at its root point, where the origin of
its model is drawn: its distance to the centre of the body (RootMm), that of the ground right under it (GroundMm), and
the difference (AboveGroundMm). A checked page pins the nearest object, the first of the list, and records its line:
the same save gives the same nearest object at every load. The holders page reads the whole list, the ten nearest.
Everything read goes to the raw log; KSP.log is only read for what this mod writes, and for the versions.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import scatter
    from scatter import ksptest
"""
import math
import os
import re
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
CHECKING = os.path.join(os.path.dirname(AUTOMATION), "checking")
NON_REGRESSION = os.path.join(os.path.dirname(AUTOMATION), "non-regression")
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt"}
GAME = "scatter"


def checking(page, save):
    return os.path.join(CHECKING, page, save + ".sfs.zip")


# The series of the loading page: the save of each, and the body as the page names it.
LOADING = {"kerbin": "Kerbin", "mun": "the Mun"}
LOADING_SAVES = ["scatter-loading-" + s for s in LOADING]
DRIVING_SAVE = "scatter-driving-kerbin"
FLIGHT_SAVE = "scatter-flight"

# The non-regression test on stock "The scatter holders": its save, a copy of scatter-loading-kerbin, and the point the
# pod is put down at between two visits of home, latitude and longitude in degrees: a grassy plateau in the mountains,
# about 40 km west, flat enough for the pod to stay where it is put down.
HOLDERS = "the-scatter-holders"
HOLDERS_SAVE = "scatter-" + HOLDERS
PLATEAU = (0.86, -78.84)


def non_regression(mod, page, save):
    return os.path.join(NON_REGRESSION, mod, page, save + ".sfs.zip")


# The saves no script makes; the first is a sandbox save, the persistent.sfs of the game is made from it.
PROVIDED = {GAME: [checking("loading", s) for s in LOADING_SAVES] +
                  [checking("driving", DRIVING_SAVE), checking("flight", FLIGHT_SAVE)] +
                  [non_regression("stock", HOLDERS, HOLDERS_SAVE)]}
# The saves each page loads, by install.
SAVES = {"loading": {i: list(LOADING_SAVES) for i in INSTALLS},
         "driving": {i: [DRIVING_SAVE] for i in INSTALLS},
         "flight": {i: [FLIGHT_SAVE] for i in INSTALLS},
         HOLDERS: {i: [HOLDERS_SAVE] for i in INSTALLS}}

GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME)

# --- Playing -----------------------------------------------------------------------------------------------------


def wait_for_scatter(least=3, most=60):
    """What the protocol asks a player: watch the list of the nearest objects until its first line names the same
    object, at the same root point, twice in a row a second apart, and least seconds have passed. The scatter is
    built over several frames after a load. Writes the list it settled on to the raw log; raises when it did not
    settle within most seconds."""
    last, waited = None, 0
    while waited <= most:
        nearby = ksptest.call("scatter_list")["nearby"]
        first = (nearby[0]["Scatter"], nearby[0]["RootMm"]) if nearby else None
        if first is not None and first[1] is not None and first == last and waited >= least:
            ksptest.entry("scatter_list", {"nearby": nearby, "waited": waited})
            return
        last = first
        ksptest.wait(1)
        waited += 1
    raise SystemExit("the list of the nearest objects of scatter did not settle within %d s" % most)


def pin_and_record():
    """Pins the nearest object of scatter, the first of the list, and records its line."""
    ksptest.read("scatter_pin", rank=1)
    return ksptest.read("scatter_record")


def series_of(save):
    """The series a save plays: scatter-loading-kerbin → kerbin."""
    return save.rsplit("-", 1)[1]


def play_loads(options, saves):
    """Plays the loading protocol: loads each save again and again (--loads), in the order given; after each load,
    waits for the list of the nearest objects to settle, pins the first and records its line. One section per load,
    "<series> load <n>". It never saves the game."""
    ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    for save in saves:
        for load in range(1, options.loads + 1):
            ksptest.section("%s load %d" % (series_of(save), load))
            ksptest.read("load_save", folder=folder, save=save)
            ksptest.call("scatter_show_window", visible=False)
            wait_for_scatter()
            pin_and_record()
    ksptest.finish(options)


def wait_for_origin(most=60):
    """The game moves the origin of the world onto the craft as the scene opens: waits until it is there."""
    waited = 0
    while ksptest.call("get_floating_origin")["distance"] > 100 and waited < most:
        ksptest.wait(1)
        waited += 1


def play_moves(options, save):
    """Plays the driving protocol: for each load of the save (--loads), the rover drives due south until it is
    --before metres from the origin of the world, the last 20 m at a walking pace; there, the nearest object of
    scatter is pinned and recorded ("load <n> before"); the rover creeps on until the origin moves, and the same
    object is recorded again ("load <n> after"); it drives on as far again, with no move, and records it a third time
    ("load <n> again"). Each section holds the distance to the origin and the position of the rover. It never saves
    the game."""

    def stop(load, tag):
        ksptest.section("load %d %s" % (load, tag))
        ksptest.read("get_floating_origin")
        vessel = ksptest.call("get_state")["vessel"]
        position = {"latitude": vessel["latitude"], "longitude": vessel["longitude"]}
        ksptest.entry("position", position)
        return position

    ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    for load in range(1, options.loads + 1):
        ksptest.section("load %d" % load)
        ksptest.read("load_save", folder=folder, save=save)
        ksptest.read("set_cheats", infinite_electricity=True)
        ksptest.call("scatter_show_window", visible=False)
        wait_for_origin()
        ksptest.read("get_floating_origin")

        # Before: due south until the origin, behind the rover, is --before metres away. The last 20 m at a walking
        # pace, for the stop to fall short of the move.
        distance = ksptest.call("get_floating_origin")["distance"]
        if distance < options.before - 20:
            ksptest.call("drive", heading=180, speed=15, distance=options.before - 20 - distance)
        distance = ksptest.call("get_floating_origin")["distance"]
        if distance < options.before:
            ksptest.call("drive", heading=180, speed=1, distance=options.before - distance)
        before = stop(load, "before")
        wait_for_scatter()
        pin_and_record()

        # After: on until the origin moves; the same object, still pinned.
        ksptest.section("load %d drive" % load)
        moved = ksptest.read("drive", heading=180, speed=1, distance=50, until_shift=True)
        if moved.get("stoppedBecause") != "shift":
            raise SystemExit("the origin of the world did not move")
        after = stop(load, "after")
        ksptest.read("scatter_record")

        # Again: as far on again, with no move.
        ksptest.section("load %d drive again" % load)
        ksptest.read("drive", heading=180, speed=1, distance=metres_between(before, after))
        stop(load, "again")
        ksptest.read("scatter_record")
    ksptest.finish(options)


def metres_between(a, b, radius=600000.0):
    """How far apart two positions of Kerbin are, in metres, on the ground."""
    north = math.radians(b["latitude"] - a["latitude"]) * radius
    east = math.radians(b["longitude"] - a["longitude"]) * radius * math.cos(math.radians(a["latitude"]))
    return math.hypot(north, east)


# The moments of the flight protocol each object is recorded at, in seconds after it was pinned.
FOLLOW = [0, 1, 4]


def play_flight(options, save):
    """Plays the flight protocol: loads the save once, a pod in orbit 5 km over the Mun; --first seconds after the
    load, then every --every seconds, --records times ("record <n>"), pins the nearest object of scatter and records
    it at the FOLLOW moments after, while the pod flies on and the origin of the world follows it. It never saves
    the game."""
    ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    ksptest.section("load")
    ksptest.read("load_save", folder=folder, save=save)
    # The moments are counted from the end of the load, as a player counts them from the flight showing.
    start = time.time()
    ksptest.call("scatter_show_window", visible=False)
    for number in range(1, options.records + 1):
        moment = options.first + (number - 1) * options.every
        while time.time() - start < moment:
            time.sleep(min(1.0, moment - (time.time() - start)))
        ksptest.section("record %d" % number)
        ksptest.entry("moment", {"seconds": round(time.time() - start, 1)})
        ksptest.read("scatter_pin", rank=1)
        pinned = time.time()
        for after in FOLLOW:
            while time.time() - pinned < after:
                time.sleep(0.05)
            ksptest.read("scatter_record")
    ksptest.finish(options)


def wait_for_list(least=8, most=90):
    """What the protocol of the holders asks a player: watch the list of the nearest objects until it names the same
    objects, at the same root points, three times in a row a second apart, and least seconds have passed. The scatter
    is built over several frames once the ground is. An empty list counts: there may be no scatter at all. Writes the
    list it settled on to the raw log; raises when it did not settle within most seconds."""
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


def put_down(title, where):
    """One visit of the protocol of the holders: puts the pod down at where, (latitude, longitude), as Set Position of
    the Alt+F12 menu does, keeping its attitude, and reads the list of the nearest objects once it has settled. One
    section."""
    ksptest.section(title)
    ksptest.read("set_position", latitude=where[0], longitude=where[1], timeout=120)
    return wait_for_list()


# The points of the protocol of the holders, in the order of the visits: (section, point as the page names it).
HOLDER_VISITS = [("home 1", "home"), ("the plateau 1", "the plateau"), ("home 2", "home"),
                 ("the plateau 2", "the plateau")]


def play_holders(options, save):
    """Plays the protocol of the scatter holders: loads the save, then puts the pod down where it stands ("home 1"),
    on the plateau ("the plateau 1"), home again ("home 2") and on the plateau again ("the plateau 2"), reading the
    nearest objects of scatter at each visit. It never saves the game."""
    ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    ksptest.section("load")
    vessel = ksptest.read("load_save", folder=folder, save=save)["vessel"]
    home = (vessel["latitude"], vessel["longitude"])
    ksptest.call("scatter_show_window", visible=False)
    points = {"home": home, "the plateau": PLATEAU}
    for title, point in HOLDER_VISITS:
        put_down(title, points[point])
    ksptest.finish(options)


# --- Reading the raw log -----------------------------------------------------------------------------------------

def lines_of(entries):
    """The lines recorded in a section: what scatter_record returned, in order."""
    return [e["data"] for e in entries if e["source"] == "scatter_record" and isinstance(e.get("data"), dict)]


def sections(raw, pattern):
    """The sections of a raw log whose title matches pattern: [(match, entries)], in order."""
    found = []
    for title, entries in ksptest.parse_log(raw):
        match = re.match(pattern, title or "")
        if match:
            found.append((match, entries))
    return found


# --- Writing the tables --------------------------------------------------------------------------------------------

def height(v):
    """A distance from the centre of the body, in millimetres, to the thousandth: 600,188,516.821."""
    return "none" if v is None else format(v, ",.3f")


def signed(v, decimals=3):
    """A signed length in millimetres; a value that rounds to zero is written without a sign."""
    if v is None:
        return "none"
    text = format(v, "+,.%df" % decimals)
    return text[1:] if float(text.replace(",", "")) == 0 else text


def mm(v, decimals=3):
    return "none" if v is None else format(v, ",.%df" % decimals)


def spread(values):
    values = [v for v in values if v is not None]
    return max(values) - min(values) if values else None


def object_name(name):
    return "none" if name is None else "`%s`" % name


def versions_table(log):
    names = ["KSPFixNoMoreWorkarounds", "KSPDiagScatter", "KSPUtilMCPServer"]
    found = ksptest.log_versions(log, names)
    return ksptest.table(["assembly", "version"], [[n, v or "none"] for n, v in found.items()])


# What this mod writes in KSP.log for the scatter: once when installed, and once per body it draws the scatter of.
SCATTER_INSTALLED = r"\[NMW/Scatter\] Scatter fix installed"
SCATTER_DRAWN = r"\[NMW/Scatter\] .*: scatter drawn from its terrain quads"
SCATTER_WARNING = r"^\[(WRN|ERR|EXC) [^\]]*\] \[NMW/Scatter\]"


def non_regression_tail(log):
    """The end of the section for the non-regression tests every page shares: KSP.log and the versions."""
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [
        ["Scatter installed", len(ksptest.log_lines(log, SCATTER_INSTALLED))],
        ["scatter drawn from its terrain quads", len(ksptest.log_lines(log, SCATTER_DRAWN))],
        ["Scatter warnings and errors", len(ksptest.log_lines(log, SCATTER_WARNING))]]))
    print()
    print("### Versions")
    print()
    print(versions_table(log))


# --- The loading page --------------------------------------------------------------------------------------------

def extract_loads(raw, log):
    """The loading page: for each series, the line recorded after each load, then the range of each column over the
    loads; and which object was pinned."""
    by_series = {}
    for match, entries in sections(raw, r"^(\S+) load (\d+)$"):
        lines = lines_of(entries)
        by_series.setdefault(match.group(1), []).append(lines[-1] if lines else None)
    series = [s for s in LOADING if s in by_series]

    print("## The object followed")
    print()
    rows = []
    for s in series:
        lines = [l for l in by_series[s] if l]
        names = sorted({l["Scatter"] for l in lines})
        distance = lines[0]["DistanceM"] if lines else None
        rows.append([LOADING[s], ", ".join(object_name(n) for n in names) or "none",
                     "none" if distance is None else "%.2f" % distance])
    print(ksptest.table(["series", "the nearest object, pinned at every load", "from the craft (m)"], rows))
    print()
    for s in series:
        print("## %s" % (LOADING[s][0].upper() + LOADING[s][1:]))
        print()
        rows = []
        lines = by_series[s]
        for load, line in enumerate(lines, 1):
            if line is None:
                rows.append([load, "none", "none", "none"])
                continue
            rows.append([load, height(line["RootMm"]), height(line["GroundMm"]), signed(line["AboveGroundMm"])])
        recorded = [l for l in lines if l]
        rows.append(["**range**"] + ["**%s**" % mm(spread([l[k] for l in recorded]))
                                     for k in ("RootMm", "GroundMm", "AboveGroundMm")])
        print(ksptest.table(["load", "root point, from the centre of the body (mm)",
                             "ground under it, from the centre of the body (mm)", "root point above the ground (mm)"],
                            rows))
        print()
    print("## Non-regression only")
    print()
    print("### Loads")
    print()
    print(ksptest.table(["series", "loads", "lines recorded"],
                        [[s, len(by_series[s]), sum(1 for l in by_series[s] if l)] for s in series]))
    print()
    non_regression_tail(log)


# --- The driving page --------------------------------------------------------------------------------------------

def change(a, b, key):
    if a is None or b is None or a.get(key) is None or b.get(key) is None:
        return None
    return b[key] - a[key]


def extract_moves(raw, log):
    """The driving page: for each load, how the pinned object moved across the move of the origin of the world, and
    between the record after it and the one as far on again, with no move."""
    stops = {}
    for match, entries in sections(raw, r"^load (\d+) (before|after|again)$"):
        lines = lines_of(entries)
        origin = [e["data"] for e in entries if e["source"] == "get_floating_origin"]
        stops[(int(match.group(1)), match.group(2))] = (lines[-1] if lines else None,
                                                        origin[-1]["distance"] if origin else None)
    loads = sorted({load for load, _ in stops})
    keys = ("RootMm", "GroundMm", "AboveGroundMm")
    rows, names = [], set()
    for load in loads:
        before, after, again = (stops.get((load, tag), (None, None))[0] for tag in ("before", "after", "again"))
        for line in (before, after, again):
            if line:
                names.add(line["Scatter"])
        still = [change(after, again, k) for k in keys]
        still = [abs(v) for v in still if v is not None]
        rows.append([load, object_name(before["Scatter"] if before else None),
                     "none" if not before or before["DistanceM"] is None else "%.2f" % before["DistanceM"]] +
                    [signed(change(before, after, k)) for k in keys] +
                    [mm(max(still)) if len(still) == len(keys) else "none"])
    print("## The object followed, across a move of the world")
    print()
    print(ksptest.table(["load", "the nearest object, pinned", "from the rover (m)", "root point (mm)",
                         "ground under it (mm)", "root point above the ground (mm)",
                         "with no move, largest change (mm)"], rows))
    print()
    print("## Non-regression only")
    print()
    print("### Stops")
    print()
    print(ksptest.table(["load", "stop", "origin distance (m)", "object recorded"],
                        [[load, tag, "none" if stops[(load, tag)][1] is None else "%.1f" % stops[(load, tag)][1],
                          object_name(stops[(load, tag)][0]["Scatter"] if stops[(load, tag)][0] else None)]
                         for load in loads for tag in ("before", "after", "again") if (load, tag) in stops]))
    print()
    non_regression_tail(log)


# --- The flight page ---------------------------------------------------------------------------------------------

def extract_flight(raw, log):
    """The flight page: at each record, the nearest object, pinned, and its root point above the ground at each of
    the FOLLOW moments after, while the pod flies on."""
    rows = []
    for match, entries in sections(raw, r"^record (\d+)$"):
        moment = [e["data"]["seconds"] for e in entries if e["source"] == "moment"]
        lines = lines_of(entries)
        names = {l["Scatter"] for l in lines}
        aboves = [l["AboveGroundMm"] for l in lines]
        distances = [l["DistanceM"] for l in lines if l["DistanceM"] is not None]
        rows.append([match.group(1), "%.0f" % moment[-1] if moment else "none",
                     ", ".join(object_name(n) for n in sorted(names)) or "none",
                     "%.0f to %.0f" % (min(distances), max(distances)) if distances else "none"] +
                    [signed(aboves[i]) if i < len(aboves) else "none" for i in range(len(FOLLOW))] +
                    ["**%s**" % mm(spread(aboves))])
    print("## The object followed, along the flight")
    print()
    print(ksptest.table(["record", "seconds into the flight", "the nearest object, pinned", "from the pod (m)"] +
                        ["above the ground, %d s later (mm)" % s if s else "above the ground (mm)" for s in FOLLOW] +
                        ["range (mm)"], rows))
    print()
    print("## Non-regression only")
    print()
    print("### Records")
    print()
    print(ksptest.table(["record", "lines recorded"],
                        [[m.group(1), len(lines_of(e))] for m, e in sections(raw, r"^record (\d+)$")]))
    print()
    non_regression_tail(log)


# --- The scatter holders --------------------------------------------------------------------------------------------

def visits(raw):
    """The visits of a raw log of the protocol of the holders, in order: [(section, pod position {latitude,
    longitude} or None, list or None)]."""
    sections = dict(HOLDER_VISITS)
    found = []
    for title, entries in ksptest.parse_log(raw):
        if title not in sections:
            continue
        placed = [e["data"] for e in entries if e["source"] == "set_position" and isinstance(e.get("data"), dict)]
        lists = [e["data"]["nearby"] for e in entries if e["source"] == "scatter_list"]
        found.append((title, placed[-1].get("vessel") if placed else None, lists[-1] if lists else None))
    return found


def kinds(nearby):
    """The kinds of scatter of a list, counted: 9 `Grass00`, 1 `Tree00`."""
    counts = {}
    for n in nearby:
        counts[n["Kind"]] = counts.get(n["Kind"], 0) + 1
    return ", ".join("%d `%s`" % (c, k) for k, c in sorted(counts.items(), key=lambda kc: (-kc[1], kc[0]))) or "none"


def metres(v):
    return "none" if v is None else format(v, ",.1f")


def again_table(first, again):
    """The objects of a first visit, found again or not at the second: by name, in the order of the first."""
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


# What this mod writes in KSP.log for the scatter density.
DENSITY_INSTALLED = r"\[NMW/ScatterDensity\] Scatter density fix installed"
DENSITY_WARNING = r"^\[(WRN|ERR|EXC) [^\]]*\] \[NMW/ScatterDensity\]"


def extract_holders(raw, log):
    """The holders page: the four visits, then, for each point, the objects of the first visit found again or not at
    the second."""
    found = visits(raw)
    points = dict(HOLDER_VISITS)
    rows = []
    for n, (title, vessel, nearby) in enumerate(found, 1):
        nearby = nearby or []
        rows.append([n, points[title],
                     "none" if not vessel else "%.5f, %.5f" % (vessel["latitude"], vessel["longitude"]),
                     len(nearby), metres(nearby[0]["DistanceM"]) if nearby else "none", kinds(nearby)])
    print("## The visits")
    print()
    print(ksptest.table(["visit", "where", "pod at (latitude, longitude)", "objects listed",
                         "the nearest, from the pod (m)", "kinds"], rows))
    print()
    by_title = {t: (v, nearby) for t, v, nearby in found}
    for point in ("home", "the plateau"):
        print("## %s: the objects of the first visit" % (point[0].upper() + point[1:]))
        print()
        print(again_table(by_title.get(point + " 1", (None, None))[1], by_title.get(point + " 2", (None, None))[1]))
        print()
    print("## Non-regression only")
    print()
    print("### Visits")
    print()
    print(ksptest.table(["visit", "pod put down", "list read"],
                        [[t, "yes" if v else "no", "yes" if nearby is not None else "no"] for t, v, nearby in found]))
    print()
    print("### Points")
    print()
    apart = []
    for point in ("home", "the plateau"):
        a, b = by_title.get(point + " 1", (None,))[0], by_title.get(point + " 2", (None,))[0]
        apart.append([point, format(metres_between(a, b), ".3f") if a and b else "none"])
    print(ksptest.table(["point", "between the two visits (m)"], apart))
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [
        ["Scatter installed", len(ksptest.log_lines(log, SCATTER_INSTALLED))],
        ["Scatter warnings and errors", len(ksptest.log_lines(log, SCATTER_WARNING))],
        ["Scatter density installed", len(ksptest.log_lines(log, DENSITY_INSTALLED))],
        ["Scatter density warnings and errors", len(ksptest.log_lines(log, DENSITY_WARNING))]]))
    print()
    print("### Versions")
    print()
    print(versions_table(log))


# How far an object found again may stand higher or lower against the ground than at the first visit: on stock, where
# the scatter is drawn a few centimetres off the ground, differently each time its quad is built; with this mod, where
# it is drawn from its quad.
STOCK_HOLDER_MM = 100.0
FIX_HOLDER_MM = 1.0


def validate_holders(tables, install, checks):
    """The claims of the holders page, from the Markdown of its extraction."""
    fixed = install == "fix"
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    for line, name in (("Scatter installed", "Scatter fix"), ("Scatter density installed", "Scatter density fix")):
        checks.check("KSP.log: %s installed %s time(s)" % (name, wanted), log.get(line) == wanted, fix=fixed,
                     detail=log.get(line, "not read"))
    for line, name in (("Scatter warnings and errors", "scatter fix"),
                       ("Scatter density warnings and errors", "scatter density fix")):
        checks.check("KSP.log: no warning or error of the %s" % name, log.get(line) == "0",
                     detail=log.get(line, "not read"))
    rows = tables.get("The visits", [[]])[0]
    wanted_points = [p for _, p in HOLDER_VISITS]
    checks.check("four visits: %s" % ", ".join(wanted_points), [r["where"] for r in rows] == wanted_points,
                 detail=", ".join(r["where"] for r in rows) or "none")
    put = tables.get("Visits", [[]])[0]
    checks.check("the pod put down and the list read at every visit",
                 bool(put) and all(r["pod put down"] == "yes" and r["list read"] == "yes" for r in put),
                 detail="; ".join("%s: %s, %s" % (r["visit"], r["pod put down"], r["list read"]) for r in put)
                 or "none")
    apart = tables.get("Points", [[]])[0]
    checks.check("each point: the second visit within 5 m of the first",
                 bool(apart) and all((ksptest.number(r["between the two visits (m)"]) or 99) <= 5.0 for r in apart),
                 detail="; ".join("%s: %s m" % (r["point"], r["between the two visits (m)"]) for r in apart) or "none")
    firsts = [r for r in rows if r["visit"] in ("1", "2")]
    checks.check("each point, first visit: ten objects listed",
                 len(firsts) == 2 and all(r["objects listed"] == "10" for r in firsts),
                 detail="; ".join("%s: %s" % (r["where"], r["objects listed"]) for r in firsts) or "none")
    found = {}
    for point in ("Home", "The plateau"):
        again = tables.get("%s: the objects of the first visit" % point, [[]])[0]
        found[point] = ([r["object"] for r in again if r["second visit"] == "gone"], len(again),
                        [ksptest.number(r["above the ground, change (mm)"]) for r in again
                         if r["second visit"] != "gone"])
    changes = found["Home"][2] + found["The plateau"][2]
    if not fixed:
        # Stock carries what the beaches near home take off the trees and the grass to the quads built after them:
        # home again, some of its objects do not grow (the scatter density, another fix of this mod).
        lost, counted, _ = found["Home"]
        checks.check("home, second visit: some object of the first visit gone", counted > 0 and bool(lost),
                     detail="%d of %d gone%s" % (len(lost), counted, ": " + ", ".join(lost) if lost else ""))
        # Stock places the scatter a few centimetres off the ground, differently each time its quad is built: a
        # holder hung on the wrong quad would draw its objects hundreds of metres away.
        checks.check("every object found again stands as high against the ground, within %g mm" % STOCK_HOLDER_MM,
                     all(c is not None and c <= STOCK_HOLDER_MM for c in changes),
                     detail="%d found again, largest change %s mm" % (len(changes),
                                                                     mm(max(changes)) if changes else "none"))
    else:
        lost = ["%s %s" % (p.lower(), o) for p in found for o in found[p][0]]
        counted = found["Home"][1] + found["The plateau"][1]
        checks.check("each point, second visit: every object of the first visit found again",
                     counted > 0 and not lost, fix=True,
                     detail="%d of %d found again%s" % (counted - len(lost), counted,
                                                       "; gone: " + ", ".join(lost) if lost else ""))
        checks.check("every object found again stands as high against the ground, within %g mm" % FIX_HOLDER_MM,
                     bool(changes) and all(c is not None and c <= FIX_HOLDER_MM for c in changes), fix=True,
                     detail="%d found again, largest change %s mm" % (len(changes),
                                                                     mm(max(changes)) if changes else "none"))
    return rows
