"""What the scripts of "Checking the scatter" share, on top of ksptest.py: the installs, the game and its saves, the
protocols played with KSP Diag - Scatter, and the tables of the three pages.

Two installs, one game: stock (without this mod) and fix (with it, as installed), both playing the sandbox game
scatter. This mod is checked whole: no install turns its scatter fix off.

KSP Diag - Scatter lists the objects of scatter nearest to the craft, each read at its root point, where the origin of
its model is drawn: its distance to the centre of the body (RootMm), that of the ground right under it (GroundMm), and
the difference (AboveGroundMm). A script pins the nearest object, the first of the list, and records its line: the
same save gives the same nearest object at every load. Everything read goes to the raw log; KSP.log is only read for
what this mod writes, and for the versions.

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
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt"}
GAME = "scatter"


def checking(page, save):
    return os.path.join(CHECKING, page, save + ".sfs.zip")


# The series of the loading page: the save of each, and the body as the page names it.
LOADING = {"kerbin": "Kerbin", "mun": "the Mun"}
LOADING_SAVES = ["scatter-loading-" + s for s in LOADING]
DRIVING_SAVE = "scatter-driving-kerbin"
FLIGHT_SAVE = "scatter-flight"

# The saves no script makes; the first is a sandbox save, the persistent.sfs of the game is made from it.
PROVIDED = {GAME: [checking("loading", s) for s in LOADING_SAVES] +
                  [checking("driving", DRIVING_SAVE), checking("flight", FLIGHT_SAVE)]}
# The saves each page loads, by install.
SAVES = {"loading": {i: list(LOADING_SAVES) for i in INSTALLS},
         "driving": {i: [DRIVING_SAVE] for i in INSTALLS},
         "flight": {i: [FLIGHT_SAVE] for i in INSTALLS}}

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
