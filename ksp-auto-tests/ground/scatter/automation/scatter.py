"""What the scripts of "Checking the scatter" share, on top of ksptest.py: the installs, the game and its saves, the
protocols played with KSP Diag - Scatter, and the tables of the checked pages, three on stock, "A rock of Parallax"
under Parallax Continued and "Under BurstPQS" (the loading and driving protocols again), of the non-regression tests, "The scatter holders" and "A cactus across a move of the world"
on stock and "Scatter with colliders" under Kopernicus, and of the limit "Parallax: a rock that comes and goes".

Two installs, one game: stock (without this mod) and fix (with it, as installed), both playing the sandbox game
scatter. Under Kopernicus, two more: kopernicus-stock and kopernicus-fix, with Kopernicus and the patch that gives the
stock scatter colliders, playing the sandbox game scatter-kopernicus; under Parallax Continued, which requires
Kopernicus, two more, parallax-stock and parallax-fix, playing the same game, and the same again with KSP Diag -
Colliders for the limit, parallax-colliders-stock and parallax-colliders-fix; under BurstPQS, which requires Kopernicus
too, burstpqs-stock (BurstPQS without this mod) and burstpqs-fix, playing the same game. This mod is checked whole: no
install turns its scatter fix off.

KSP Diag - Scatter lists the objects of scatter nearest to the craft, each read at its root point, where the origin of
its model is drawn: its distance to the centre of the body (RootMm), that of the ground right under it (GroundMm), and
the difference (AboveGroundMm). A checked page pins the nearest object, the first of the list, and records its line:
the same save gives the same nearest object at every load. The holders page reads the whole list, the ten nearest.
Everything read goes to the raw log; KSP.log is only read for what this mod writes, and for the versions. The page on
Parallax's rocks reads no scatter of stock: it plays the loading protocol of the ground, with the instruments of the
ground and the tables of terrain.py (terrain_module).

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import scatter
    from scatter import ksptest
"""
import gzip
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
LIMITS = os.path.join(os.path.dirname(AUTOMATION), "limits")
# The installs: without this mod, then with it; on stock, then under Kopernicus.
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt",
            "kopernicus-stock": "mods-kopernicus-stock.txt", "kopernicus-fix": "mods-kopernicus-fix.txt",
            "parallax-stock": "mods-parallax-stock.txt", "parallax-fix": "mods-parallax-fix.txt",
            "parallax-colliders-stock": "mods-parallax-colliders-stock.txt",
            "parallax-colliders-fix": "mods-parallax-colliders-fix.txt",
            "burstpqs-stock": "mods-burstpqs-stock.txt", "burstpqs-fix": "mods-burstpqs-fix.txt"}
STOCK_INSTALLS = ["stock", "fix"]
KOPERNICUS_INSTALLS = ["kopernicus-stock", "kopernicus-fix"]
PARALLAX_INSTALLS = ["parallax-stock", "parallax-fix"]
PARALLAX_COLLIDERS_INSTALLS = ["parallax-colliders-stock", "parallax-colliders-fix"]
BURSTPQS_INSTALLS = ["burstpqs-stock", "burstpqs-fix"]
GAME = "scatter"
# A game of its own under Kopernicus, which writes its own scenario into the saves it plays; Parallax and BurstPQS,
# which require Kopernicus, play it too.
KOPERNICUS_GAME = "scatter-kopernicus"
GAMES = dict([(i, GAME) for i in STOCK_INSTALLS] +
             [(i, KOPERNICUS_GAME) for i in KOPERNICUS_INSTALLS + PARALLAX_INSTALLS + PARALLAX_COLLIDERS_INSTALLS +
              BURSTPQS_INSTALLS])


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


# The non-regression test on stock "A cactus across a move of the world": its save, a rover in a desert of Kerbin, the
# origin of the world on the rover, a cactus about 500 m south of it, a few degrees off due south. It plays the driving
# protocol (play_moves), the rover stopping CACTUS_BEFORE_M metres from the origin before the move, some 30 m from the
# cactus.
# Made with the scatter at full density: at the density of the tests, half of it, that cactus does not grow (the
# nearest is 637 m away, run of 2026-12-14), and the page plays it at full density.
CACTUS = "a-cactus-across-a-move"
CACTUS_SAVE = "scatter-" + CACTUS
CACTUS_BEFORE_M = 496.0
CACTUS_SCATTER_FACTOR = "1"


# The non-regression test under Kopernicus "Scatter with colliders": its save, Jebediah on EVA standing on a boulder
# in a desert of Kerbin, next to his pod. Made with the scatter at full density: at the density of the tests, half of
# it, that boulder does not grow, and the page plays it at full density.
COLLIDERS = "scatter-with-colliders"
COLLIDERS_SAVE = "scatter-" + COLLIDERS
COLLIDERS_SCATTER_FACTOR = "1"

# The checked page under Parallax Continued "A rock of Parallax": its save, a Mk1 command pod on an empty
# FL-T100 fuel tank resting on top of a rock of Parallax on the Mun; two parts, because KSP puts a craft of one
# part back down onto whatever lies under it at every load, which would hide where the rock came back. Loaded twelve
# times, an hour of time warp before each load, in two sessions of KSP.
ROCK = "parallax-rocks"
ROCK_SAVE = "scatter-" + ROCK
ROCK_LOADS = 12
ROCK_WARP_S = 3600
ROCK_SESSIONS = 2


def limit(mod, page, save):
    return os.path.join(LIMITS, mod, page, save + ".sfs.zip")


# The limit "Parallax: a rock that comes and goes": a kerbal standing on a rock of Parallax on the Mun, loaded again
# and again with nothing played in between; at some loads the rock does not grow. Each install plays both saves, one
# after the other in the same session: rock-flips-mun-bob, whose rock this mod holds, and rock-flips-nmw, whose rock
# still comes and goes with this mod (Parallax computes in float the direction its noise is drawn from, which pull
# request #175 of Parallax fixes, not this mod). The third save of the page, rock-flips-stock-ground, is not played:
# its rock grows only with that pull request, which no release of Parallax holds yet.
FLIPS = "a-rock-that-comes-and-goes"
FLIPS_SAVES = ["rock-flips-mun-bob", "rock-flips-nmw"]
# What each save shows with this mod: True when its rock is there at every load (this mod fixes it), False when it
# still comes and goes (the limit). Without this mod, the rock of both comes and goes. Once pull request #175 is in a
# release of Parallax, rock-flips-nmw turns round too.
FLIPS_FIXED = {"rock-flips-mun-bob": True, "rock-flips-nmw": False}
FLIPS_LOADS = 48
# Parallax places its objects, then gives the nearest their colliders, over the first seconds after a load: the count
# is read once it has not changed for that long.
FLIPS_SETTLE_S = 10

# The checked page under BurstPQS "Checking the scatter: under BurstPQS": the protocols of loading and driving, each
# its folder of automation/, BurstPQS installed, on copies of the saves of their pages under other names (the game
# scatter-kopernicus holds the copies only: Kopernicus writes its scenario into the saves it plays). Not the flight
# protocol: above 500 m/s of surface speed, BurstPQS builds the terrain one level short of its finest
# (PrepareSubdivisionTargetsJob.DropLevelSpeed), and the Mun grows its rocks only on that level; the pod of the
# flight page, at 554 m/s, has no scatter around it once the quads of the scene's opening are gone.
BURSTPQS = "burst-pqs"
BURSTPQS_LOADING, BURSTPQS_DRIVING = (BURSTPQS + "-" + p for p in ("loading", "driving"))
BURSTPQS_LOADING_SAVES = ["scatter-%s-loading-%s" % (BURSTPQS, s) for s in LOADING]
BURSTPQS_DRIVING_SAVE = "scatter-%s-driving-kerbin" % BURSTPQS


# The saves no script makes; the first is a sandbox save, the persistent.sfs of the game is made from it.
PROVIDED = {GAME: [checking("loading", s) for s in LOADING_SAVES] +
                  [checking("driving", DRIVING_SAVE), checking("flight", FLIGHT_SAVE)] +
                  [non_regression("stock", HOLDERS, HOLDERS_SAVE), non_regression("stock", CACTUS, CACTUS_SAVE)],
            KOPERNICUS_GAME: [non_regression("kopernicus", COLLIDERS, COLLIDERS_SAVE),
                              checking(ROCK, ROCK_SAVE)] +
                             [limit("parallax", FLIPS, s) for s in FLIPS_SAVES] +
                             [checking(BURSTPQS, s) for s in
                              BURSTPQS_LOADING_SAVES + [BURSTPQS_DRIVING_SAVE]]}
# The saves each page loads, by install.
SAVES = {"loading": {i: list(LOADING_SAVES) for i in STOCK_INSTALLS},
         "driving": {i: [DRIVING_SAVE] for i in STOCK_INSTALLS},
         "flight": {i: [FLIGHT_SAVE] for i in STOCK_INSTALLS},
         HOLDERS: {i: [HOLDERS_SAVE] for i in STOCK_INSTALLS},
         CACTUS: {i: [CACTUS_SAVE] for i in STOCK_INSTALLS},
         COLLIDERS: {i: [COLLIDERS_SAVE] for i in KOPERNICUS_INSTALLS},
         ROCK: {i: [ROCK_SAVE] for i in PARALLAX_INSTALLS},
         FLIPS: {i: list(FLIPS_SAVES) for i in PARALLAX_COLLIDERS_INSTALLS},
         BURSTPQS_LOADING: {i: list(BURSTPQS_LOADING_SAVES) for i in BURSTPQS_INSTALLS},
         BURSTPQS_DRIVING: {i: [BURSTPQS_DRIVING_SAVE] for i in BURSTPQS_INSTALLS}}

GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, games=GAMES)

def set_scatter_factor(ksp, factor):
    """Sets PLANET_SCATTER_FACTOR, the density of the scatter, in the settings.cfg of ksp, KSP closed, and leaves
    every other line as it is. Stops when the line is not found."""
    if ksptest.ksp_running():
        raise SystemExit("quit KSP first: it writes settings.cfg back as it quits")
    path = os.path.join(ksp, "settings.cfg")
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.readlines()
    for i, line in enumerate(lines):
        match = re.match(r"^(PLANET_SCATTER_FACTOR\s*=\s*)(\S+)(\s*)$", line)
        if match:
            lines[i] = match.group(1) + factor + match.group(3)
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.writelines(lines)
            ksptest.say("settings.cfg: PLANET_SCATTER_FACTOR = %s (was %s)" % (factor, match.group(2)))
            return
    raise SystemExit("%s: no PLANET_SCATTER_FACTOR" % path)


def setup_page_with_scatter_factor(description, page, factor):
    """The setup of a page played at a density of scatter of its own: GROUP.setup_page, then PLANET_SCATTER_FACTOR in
    the settings.cfg it wrote. With --no-install too: setup_page writes the settings.cfg of the tests either way."""
    GROUP.setup_page(description, page)
    if "--list-installs" in sys.argv[1:]:
        return
    set_scatter_factor(ksptest.ksp_folder(), factor)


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


def versions_table(log, more=()):
    names = ["KSPFixNoMoreWorkarounds", "KSPDiagScatter", "KSPUtilMCPServer"] + list(more)
    found = ksptest.log_versions(log, names)
    return ksptest.table(["assembly", "version"], [[n, v or "none"] for n, v in found.items()])


# What this mod writes in KSP.log for the scatter: once when installed, and once per body it draws the scatter of.
SCATTER_INSTALLED = r"\[NMW/Scatter\] Scatter fix installed"
SCATTER_DRAWN = r"\[NMW/Scatter\] .*: scatter drawn from its terrain quads"
SCATTER_WARNING = r"^\[(WRN|ERR|EXC) [^\]]*\] \[NMW/Scatter\]"


def non_regression_tail(log, burstpqs=False):
    """The end of the section for the non-regression tests every page shares: KSP.log and the versions. Under BurstPQS
    (burstpqs), also what BurstPQS and this mod write of the terrain of Kerbin and the Mun, and the versions of
    BurstPQS and what it requires."""
    rows = [["Scatter installed", len(ksptest.log_lines(log, SCATTER_INSTALLED))],
            ["scatter drawn from its terrain quads", len(ksptest.log_lines(log, SCATTER_DRAWN))],
            ["Scatter warnings and errors", len(ksptest.log_lines(log, SCATTER_WARNING))]]
    if burstpqs:
        rows += [[line, len(ksptest.log_lines(log, pattern))] for line, pattern in burstpqs_log()]
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], rows))
    print()
    print("### Versions")
    print()
    print(versions_table(log, BURSTPQS_VERSIONS if burstpqs else ()))


# --- Under BurstPQS ---------------------------------------------------------------------------------------------------

# BurstPQS and what it requires, by the name of their assembly in KSP.log: Kopernicus, and KSPBurst with its compiler.
BURSTPQS_VERSIONS = ["BurstPQS", "KSPBurst", "Kopernicus", "ModularFlightIntegrator", "KSPTextureLoader"]
# The bodies the protocols play: by the name of their sphere, which BurstPQS writes and this mod too.
BURSTPQS_BODIES = ["Kerbin", "Mun"]


def burstpqs_log():
    """What BurstPQS and this mod write in KSP.log of the terrain of each body played, once per body: [(line,
    pattern)]. BurstPQS writes whether it builds a body or gives it back to stock; this mod, whether it leaves a body
    to BurstPQS (its terrain placed by BurstPQS, and the holders of the scatter hung from their quads wherever the
    quads hang)."""
    found = []
    for body in BURSTPQS_BODIES:
        found += [("BurstPQS builds %s" % body, r"\[BurstPQS\] BatchPQS enabled for surface %s\b" % body),
                  ("BurstPQS gives %s back to stock" % body,
                   r"\[BurstPQS\] BatchPQS not supported for surface %s\. Falling back" % body),
                  ("%s left to BurstPQS by this mod" % body,
                   r"\[NMW/BurstPQSCompat\] %s: terrain placed by BurstPQS" % body)]
    return found


def check_burstpqs(checks, tables, bodies, fixed):
    """The claims every page under BurstPQS checks on the KSP.log of its run, from the Markdown of its extraction:
    BurstPQS loaded, building each body of bodies (those its protocol plays); this mod's scatter fix installed with it
    (fixed) and not without, with no warning nor error; with it, each body left to BurstPQS, and the scatter drawn
    from its quads."""
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    versions = {row["assembly"]: row["version"] for row in tables.get("Versions", [[]])[0]}

    def count(line):
        return ksptest.number(log.get(line)) or 0

    checks.check("KSP.log: BurstPQS loaded", versions.get("BurstPQS", "none") != "none",
                 detail="BurstPQS %s, KSPBurst %s, Kopernicus %s" % tuple(
                     versions.get(n, "not read") for n in ("BurstPQS", "KSPBurst", "Kopernicus")))
    for body in bodies:
        builds, back = count("BurstPQS builds %s" % body), count("BurstPQS gives %s back to stock" % body)
        checks.check("KSP.log: BurstPQS builds %s" % body, builds and not back,
                     detail="built %d, given back %d" % (builds, back))
    wanted = 1 if fixed else 0
    checks.check("KSP.log: Scatter fix installed %d time(s)" % wanted, count("Scatter installed") == wanted,
                 fix=fixed, detail=log.get("Scatter installed", "not read"))
    checks.check("KSP.log: no warning or error of the Scatter fix", log.get("Scatter warnings and errors") == "0",
                 detail=log.get("Scatter warnings and errors", "not read"))
    if fixed:
        left = {b: count("%s left to BurstPQS by this mod" % b) for b in bodies}
        checks.check("KSP.log: this mod leaves %s to BurstPQS" % " and ".join(bodies), all(left.values()), fix=True,
                     detail=", ".join("%s %d" % i for i in left.items()))
        drawn = count("scatter drawn from its terrain quads")
        checks.check("KSP.log: the scatter drawn from its terrain quads", drawn >= 1, fix=True,
                     detail="%d bodies" % drawn)


# --- The loading page --------------------------------------------------------------------------------------------

def extract_loads(raw, log, burstpqs=False):
    """The loading page: for each series, the line recorded after each load, then the range of each column over the
    loads; and which object was pinned. Under BurstPQS (burstpqs), the same, with what non_regression_tail adds."""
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
    non_regression_tail(log, burstpqs)


# --- The driving page --------------------------------------------------------------------------------------------

def change(a, b, key):
    if a is None or b is None or a.get(key) is None or b.get(key) is None:
        return None
    return b[key] - a[key]


def extract_moves(raw, log, burstpqs=False):
    """The driving page: for each load, how the pinned object moved across the move of the origin of the world, and
    between the record after it and the one as far on again, with no move. burstpqs: as extract_loads."""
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
    non_regression_tail(log, burstpqs)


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


# --- Scatter with colliders, under Kopernicus ---------------------------------------------------------------------

def collides(line):
    """Whether a line of KSP Diag - Scatter is that of an object with a collider."""
    return line.get("ColliderUpMm") is not None


def play_colliders(options, save):
    """Plays the protocol of "Scatter with colliders": loads the save again and again (--loads); after each load, waits
    for the list of the nearest objects to settle, then pins each object of the list that carries a collider, the
    nearest first, and records its line: its root point, and where the physics engine holds its collider against
    where it is drawn. One section per load, "load <n>". It never saves the game."""
    ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    for load in range(1, options.loads + 1):
        ksptest.section("load %d" % load)
        ksptest.read("load_save", folder=folder, save=save)
        ksptest.call("scatter_show_window", visible=False)
        nearby = wait_for_list()
        for rank, line in enumerate(nearby, 1):
            if not collides(line):
                continue
            pinned = ksptest.read("scatter_pin", rank=rank)
            if pinned["Scatter"] != line["Scatter"]:
                raise SystemExit("rank %d names %s, not %s: the list changed" % (rank, pinned["Scatter"],
                                                                                 line["Scatter"]))
            ksptest.read("scatter_record")
        ksptest.call("scatter_unpin")
    ksptest.finish(options)


def collider_loads(raw):
    """The loads of a raw log of "Scatter with colliders", in order: [(load, list read or None, lines recorded)]."""
    found = []
    for match, entries in sections(raw, r"^load (\d+)$"):
        lists = [e["data"]["nearby"] for e in entries if e["source"] == "scatter_list"]
        found.append((int(match.group(1)), lists[-1] if lists else None, lines_of(entries)))
    return found


def rms(values):
    return math.sqrt(sum(v * v for v in values) / len(values)) if values else None


def span(values, decimals=3):
    """The range of signed values: "−71.300 to +59.900"; "none" when there are none."""
    values = [v for v in values if v is not None]
    if not values:
        return "none"
    return "%s to %s" % (signed(min(values), decimals), signed(max(values), decimals))


# Kopernicus and what it requires, by the name of their assembly in KSP.log.
KOPERNICUS_VERSIONS = ["Kopernicus", "ModularFlightIntegrator", "KSPTextureLoader"]
# What ModuleManager writes in KSP.log when it applies the Stock Scatter Collider Enabler Patch, a config file only.
COLLIDER_PATCH = r"Config\(@Kopernicus:AFTER\[Kopernicus\]\) SSCEP/"


def extract_colliders(raw, log):
    """The page "Scatter with colliders": every reading of a collider against its object over the loads, load by load,
    then object by object, with how far its root point moved over the loads."""
    loads = collider_loads(raw)
    readings = [l for _, _, lines in loads for l in lines if collides(l)]
    ups = [l["ColliderUpMm"] for l in readings]
    acrosses = [l["ColliderAcrossMm"] for l in readings]
    print("## Over every reading")
    print()
    print(ksptest.table(["readings", "*up*", "*up*, root mean square", "*across*, at most"],
                        [[len(readings), span(ups) + " mm", "%s mm" % mm(rms(ups)),
                          "%s mm" % mm(max(acrosses) if acrosses else None)]]))
    print()
    print("## Load by load")
    print()
    rows = []
    for load, _, lines in loads:
        lines = [l for l in lines if collides(l)]
        rows.append([load, len(lines), span([l["ColliderUpMm"] for l in lines]),
                     mm(max(l["ColliderAcrossMm"] for l in lines)) if lines else "none"])
    print(ksptest.table(["load", "objects with a collider", "*up* (mm)", "largest *across* (mm)"], rows))
    print()
    print("## Object by object")
    print()
    by_name = {}
    for l in readings:
        by_name.setdefault(l["Scatter"], []).append(l)
    rows = []
    for name, lines in by_name.items():
        rows.append([object_name(name), len(lines), metres(lines[0]["DistanceM"]),
                     span([l["ColliderUpMm"] for l in lines]), mm(max(l["ColliderAcrossMm"] for l in lines)),
                     mm(spread([l["RootMm"] for l in lines]))])
    print(ksptest.table(["object", "loads", "from the kerbal, first load (m)", "*up* (mm)", "largest *across* (mm)",
                         "root point, range over the loads (mm)"], rows))
    print()
    print("## Non-regression only")
    print()
    print("### Loads")
    print()
    print(ksptest.table(["load", "list read", "objects listed", "objects with a collider listed", "lines recorded"],
                        [[load, "yes" if nearby is not None else "no", len(nearby or []),
                          sum(1 for n in nearby or [] if collides(n)), len(lines)] for load, nearby, lines in loads]))
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [
        ["Scatter installed", len(ksptest.log_lines(log, SCATTER_INSTALLED))],
        ["Scatter warnings and errors", len(ksptest.log_lines(log, SCATTER_WARNING))],
        ["Stock Scatter Collider Enabler Patch applied", len(ksptest.log_lines(log, COLLIDER_PATCH))]]))
    print()
    print("### Versions")
    print()
    found = ksptest.log_versions(log, ["KSPFixNoMoreWorkarounds", "KSPDiagScatter", "KSPUtilMCPServer"] +
                                 KOPERNICUS_VERSIONS)
    print(ksptest.table(["assembly", "version"], [[n, v or "none"] for n, v in found.items()]))


# Loads of the protocol.
COLLIDER_LOADS = 6
# Without this mod, the collider stood up to 71 mm off the object drawn, and every object of the quad was drawn 112 to
# 182 mm apart over six loads (KSP 1.12.5, Kopernicus 1.12.1-247, 2026-10). A centimetre is far below either: six
# loads reading less is not a draw, but the fault gone.
STOCK_COLLIDER_MM = 10.0
# With this mod, the collider stood within 0.022 mm of the object up and 0.065 mm across, and no object moved. The
# objects are a few metres from the kerbal, where single precision resolves a few micrometres: a tenth of a
# millimetre leaves room for the gap, half a millimetre for the root point, as on the checked pages.
FIX_COLLIDER_MM = 0.1
FIX_ROOT_MM = 0.5


def validate_colliders(tables, install, checks):
    """The claims of "Scatter with colliders", from the Markdown of its extraction."""
    fixed = not install.endswith("stock")
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Scatter fix installed %s time(s)" % wanted, log.get("Scatter installed") == wanted,
                 fix=fixed, detail=log.get("Scatter installed", "not read"))
    checks.check("KSP.log: no warning or error of the scatter fix", log.get("Scatter warnings and errors") == "0",
                 detail=log.get("Scatter warnings and errors", "not read"))
    patch = log.get("Stock Scatter Collider Enabler Patch applied", "not read")
    checks.check("KSP.log: the Stock Scatter Collider Enabler Patch applied", patch not in ("0", "not read"),
                 detail=patch)
    versions = {row["assembly"]: row["version"] for row in tables.get("Versions", [[]])[0]}
    checks.check("Kopernicus and what it requires loaded",
                 all(versions.get(n, "none") != "none" for n in KOPERNICUS_VERSIONS),
                 detail=", ".join("%s %s" % (n, versions.get(n, "none")) for n in KOPERNICUS_VERSIONS))
    loads = tables.get("Loads", [[]])[0]
    checks.check("%d loads, the list read at each" % COLLIDER_LOADS,
                 len(loads) == COLLIDER_LOADS and all(r["list read"] == "yes" for r in loads),
                 detail="%d loads" % len(loads))
    # No collider listed means Kopernicus gave the scatter none: the patch is missing, or Kopernicus did not run.
    checks.check("every load: some object with a collider listed, each one recorded",
                 bool(loads) and all(r["objects with a collider listed"] not in ("0", "") and
                                     r["objects with a collider listed"] == r["lines recorded"] for r in loads),
                 detail="; ".join("%s: %s listed, %s recorded" % (r["load"], r["objects with a collider listed"],
                                                                 r["lines recorded"]) for r in loads) or "none")
    objects = tables.get("Object by object", [[]])[0]
    checks.check("every object with a collider read at every load",
                 bool(objects) and all(r["loads"] == str(COLLIDER_LOADS) for r in objects),
                 detail="; ".join("%s: %s" % (r["object"], r["loads"]) for r in objects) or "none")

    def largest_gap(row):
        ends = [ksptest.number(v) for v in row["*up* (mm)"].split(" to ")]
        across = ksptest.number(row["largest *across* (mm)"])
        if None in ends or across is None:
            return None
        return max(abs(ends[0]), abs(ends[1]), across)

    gaps = [largest_gap(r) for r in objects]
    roots = [ksptest.number(r["root point, range over the loads (mm)"]) for r in objects]
    largest = "none" if not gaps or None in gaps else mm(max(gaps))
    moved = "none" if not roots or None in roots else mm(max(roots))
    if not fixed:
        checks.check("some collider stands more than %g mm off its object" % STOCK_COLLIDER_MM,
                     bool(gaps) and None not in gaps and max(gaps) > STOCK_COLLIDER_MM,
                     detail="largest gap %s mm" % largest)
        checks.check("every object drawn more than %g mm apart over the loads" % STOCK_COLLIDER_MM,
                     bool(roots) and None not in roots and min(roots) > STOCK_COLLIDER_MM,
                     detail="root points, from %s to %s mm" % (mm(min(roots)) if roots and None not in roots
                                                               else "none", moved))
    else:
        checks.check("every collider within %g mm of its object, up and across" % FIX_COLLIDER_MM,
                     bool(gaps) and None not in gaps and max(gaps) <= FIX_COLLIDER_MM, fix=True,
                     detail="largest gap %s mm" % largest)
        checks.check("every object drawn at the same place, within %g mm, at every load" % FIX_ROOT_MM,
                     bool(roots) and None not in roots and max(roots) <= FIX_ROOT_MM, fix=True,
                     detail="largest range %s mm" % moved)


# --- Checking the scatter: a rock of Parallax --------------------------------------------------------------------

def terrain_module():
    """terrain.py, the module of the tests of the ground: its loading protocol, the instruments it reads (KSP Diag -
    Landed Vessel and KSP Diag - Terrain Height) and its tables. The page on Parallax's rocks plays them as they are,
    on a craft resting on a rock instead of on the ground."""
    folder = os.path.join(AUTOMATION, "..", "..", "terrain", "automation")
    if folder not in sys.path:
        sys.path.insert(0, folder)
    import terrain
    return terrain


def read_text_log(path):
    """The text of a KSP.log copied by ksptest.copy_log: gzipped when path ends with .gz."""
    if path.endswith(".gz"):
        with gzip.open(path, "rb") as f:
            return f.read()
    with open(path, "rb") as f:
        return f.read()


def play_rock(options, save):
    """Plays the protocol of "A rock of Parallax": the loading protocol of the ground (terrain.play_loads), in
    --sessions sessions of KSP, each loading the save --loads times and warping --warp seconds of game time after each
    load but the last. For each load: load the save, wait until the craft lies still, watch the live line of both
    instruments until their digits stop moving, record in both. One section per load, "session<s> load <n>". Between
    two sessions KSP is quit and started again; --log then holds the KSP.log of every session, one after the other.
    It never saves the game."""
    terrain = terrain_module()
    ksp = ksptest.begin(options)
    folder = GROUP.folder(options)
    earlier = b""
    for session in range(1, options.sessions + 1):
        if session > 1:
            ksptest.section("restart %d" % session)
            ksptest.quit_ksp()
            earlier += read_text_log(os.path.join(ksp, "KSP.log"))
            ksptest.start_ksp(ksp)
            ksptest.hide_diag_windows()
        ksptest.open_game(folder)
        for load in range(1, options.loads + 1):
            ksptest.section("session%d load %d" % (session, load))
            ksptest.read("load_save", folder=folder, save=save)
            for instrument in terrain.INSTRUMENTS:
                ksptest.call(instrument + "_clear")
                ksptest.call(instrument + "_show_window", visible=False)
            ksptest.wait_for_rest(speed=0.005, least=5, most=120)
            ksptest.entry("digits", {i: terrain.wait_for_digits(i) for i in terrain.INSTRUMENTS})
            for instrument in terrain.INSTRUMENTS:
                ksptest.read(instrument + "_record")
            if options.warp and load < options.loads:
                # The time played between two loads, as a player who warps before loading the save again: the save
                # itself comes back at its own time.
                ksptest.read("warp_to", seconds=options.warp)
    ksptest.finish(options)
    if options.log and earlier:
        last = read_text_log(options.log)
        if options.log.endswith(".gz"):
            with gzip.open(options.log, "wb") as f:
                f.write(earlier + last)
        else:
            with open(options.log, "wb") as f:
                f.write(earlier + last)


# How the tables of terrain.py name the series of this page: its two sessions.
ROCK_SESSION_NAMES = {"session1": "first session", "session2": "after a restart"}


def extract_rock(raw, log):
    """The page "A rock of Parallax": the tables of the loading page of the ground (terrain.extract_loads),
    one column per session, then its section for the non-regression tests, with the versions of Parallax and what it
    requires."""
    terrain = terrain_module()
    terrain.LOADING.update(ROCK_SESSION_NAMES)
    terrain.extract_loads(raw, log, log_counts=terrain.PARALLAX_LOG, versions=terrain.PARALLAX_VERSIONS)


# The craft stays on its rock, with this mod: it moved by 3.7 mm at most over the 24 loads (Parallax 1.1.2,
# 2026-12-12). A craft that slides off the rock, some 3 m above the ground, ends metres away: a tenth of a metre tells
# the two apart. Without this mod nothing is claimed: the rock comes back at another height at every load, and once in
# 24 loads it threw the craft off (Moved -1,921.6 mm).
ROCK_STAY_MM = 100.0
# Without this mod, the top of the rock under the craft came back 54 mm apart over twelve loads, where a float steps by
# 15.6 mm: a tenth of a step, as on the loading page of the ground, is far below it.
ROCK_STOCK_STEPS = 0.1
# With this mod, the top of the rock came back at one of two heights 3.6 mm apart, the craft settled within 3.8 mm,
# and the ground KSP computes stayed within 0.009 mm (Parallax 1.1.2, 2026-12-12). Why the rock comes back at two
# heights is not known; it is no worse than that.
ROCK_FIX_MM = 5.0
ROCK_FIX_COMPUTED_MM = 0.1


def validate_rock(tables, install, checks):
    """The claims of "A rock of Parallax", from the Markdown of its extraction."""
    fixed = not install.endswith("stock")
    sessions = list(ROCK_SESSION_NAMES.values())
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    versions = {row["assembly"]: row["version"] for row in tables.get("Versions", [[]])[0]}
    for name in ("ParallaxContinued", "Kopernicus"):
        version = versions.get(name, "not read")
        checks.check("KSP.log: %s loaded" % name, version not in ("not read", "not loaded"), detail=version)
    wanted = str(ROCK_SESSIONS) if fixed else "0"
    checks.check("KSP.log: Terrain fix installed %s time(s), once a session" % wanted,
                 log.get("Terrain installed") == wanted, fix=fixed, detail=log.get("Terrain installed", "not read"))

    rows = tables.get("Loads", [[]])[0]
    loads = ROCK_SESSIONS * ROCK_LOADS
    checks.check("%d loads in each of %d sessions, KSP.log saying the same" % (ROCK_LOADS, ROCK_SESSIONS),
                 len(rows) == loads and log.get("initializing flight mode") == str(loads),
                 detail="%d loads read, %s in KSP.log" % (len(rows), log.get("initializing flight mode", "none")))
    landed = [r for r in rows if r["situation"] == "LANDED"]
    checks.check("the craft is landed at every load", bool(rows) and len(landed) == len(rows),
                 detail="%d of %d" % (len(landed), len(rows)))

    moved = tables.get("Moved (mm)", [[]])[0]
    values = [ksptest.number(r.get(s, "").split(" *")[0]) for r in moved for s in sessions]
    checks.check("both instruments recorded at every load", len(moved) == ROCK_LOADS and None not in values,
                 detail="%d values read" % len([v for v in values if v is not None]))
    if fixed:
        far = [v for v in values if v is not None and abs(v) > ROCK_STAY_MM]
        checks.check("the craft stays on its rock: Moved within %g mm at every load" % ROCK_STAY_MM, not far, fix=True,
                     detail="largest %s mm" % (max([abs(v) for v in values if v is not None] or [0])))

    def first(cell):
        return ksptest.number((cell or "").split(" ")[0].strip("*"))

    settled = {r["series"]: r for r in tables.get("Settled", [[]])[0]}
    ground = {r["load"]: r for r in tables.get("Difference (mm)", [[]])[0]}
    rock = {s: first(ground.get("**lowest to highest**", {}).get(s)) for s in sessions}
    computed = {s: first(ground.get("*the same, for the height KSP computes*", {}).get(s)) for s in sessions}
    spread_settled = {s: first(settled.get(s, {}).get("spread of *Settled*")) for s in sessions}
    steps = {s: first(settled.get(s, {}).get("float step there")) for s in sessions}
    if not fixed:
        low = [s for s in sessions if rock[s] is None or not steps[s] or rock[s] < ROCK_STOCK_STEPS * steps[s]]
        checks.check("the rock comes back somewhere else: Difference spreads over more than %g float step in each "
                     "session" % ROCK_STOCK_STEPS, not low,
                     detail=", ".join("%s %s mm (step %s)" % (s, rock[s], steps[s]) for s in sessions))
    else:
        checks.check("the rock comes back at the same place: Difference within %g mm in each session" % ROCK_FIX_MM,
                     all(v is not None and v <= ROCK_FIX_MM for v in rock.values()), fix=True,
                     detail=", ".join("%s %s mm" % (s, v) for s, v in rock.items()))
        checks.check("the craft comes to rest at the same place: Settled within %g mm in each session" % ROCK_FIX_MM,
                     all(v is not None and v <= ROCK_FIX_MM for v in spread_settled.values()), fix=True,
                     detail=", ".join("%s %s mm" % (s, v) for s, v in spread_settled.items()))
        checks.check("the ground KSP computes under the craft stays within %g mm in each session"
                     % ROCK_FIX_COMPUTED_MM,
                     all(v is not None and v <= ROCK_FIX_COMPUTED_MM for v in computed.values()), fix=True,
                     detail=", ".join("%s %s mm" % (s, v) for s, v in computed.items()))
        checks.check("KSP.log: its safeguard never left a terrain as stock builds it",
                     log.get("correction refused") == "0", fix=True, detail=log.get("correction refused", "not read"))


# --- Parallax: a rock that comes and goes --------------------------------------------------------------------------
# A limit: with the Parallax released (1.1.2), the rock under the kerbal is missing at some loads, without this mod and
# with it. Once pull request #175 is in a release of Parallax, the page moves to Checked and the claim with this mod
# turns round: the rock there at every load.

def parallax_colliders():
    """How many colliders of Parallax KSP Diag - Colliders lists near the active craft (named ParallaxCollider)."""
    return sum(1 for c in ksptest.call("colliders_read")["colliders"] if "ParallaxCollider" in c["name"])


def settled_colliders(seconds, most=120):
    """The count of the colliders of Parallax once it has not changed for that many seconds."""
    last, since, start = None, time.time(), time.time()
    while time.time() - start < most:
        now = parallax_colliders()
        if now != last:
            last, since = now, time.time()
        elif time.time() - since >= seconds:
            return now
        time.sleep(1)
    raise SystemExit("the colliders of Parallax kept changing for %d s" % most)


def play_flips(options, saves):
    """Plays the protocol of "Parallax: a rock that comes and goes": loads each save --loads times, one save after
    the other in the same session, nothing played in between; after each load, waits until the count of the colliders
    of Parallax near the kerbal has not changed for --settle seconds, and writes it. One section per load,
    "<save> load <n>". It never saves the game."""
    ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    for save in saves:
        for load in range(1, options.loads + 1):
            ksptest.section("%s load %d" % (save, load))
            state = ksptest.call("load_save", folder=folder, save=save)
            vessel = state["vessel"]
            ksptest.entry("load_save", {"vessel": vessel["name"], "situation": vessel["situation"]},
                          {"folder": folder, "save": save})
            ksptest.entry("colliders", {"parallax": settled_colliders(options.settle)})
    ksptest.finish(options)


def flip_loads(raw, save):
    """The loads of one save in a raw log of the page: [(load, vessel, situation, colliders of Parallax or None)]."""
    found = []
    for match, entries in sections(raw, r"^%s load (\d+)$" % re.escape(save)):
        state = next((e["data"] for e in entries if e["source"] == "load_save"), {})
        count = next((e["data"]["parallax"] for e in entries if e["source"] == "colliders"), None)
        found.append((int(match.group(1)), state.get("vessel"), state.get("situation"), count))
    return found


FLIPS_VERSIONS = ["KSPFixNoMoreWorkarounds", "ParallaxContinued", "KSPBurst", "Kopernicus", "ModularFlightIntegrator",
                  "KSPTextureLoader", "Deferred", "Shabby", "KSPDiagColliders", "KSPUtilMCPServer"]
TERRAIN_INSTALLED = r"\[NMW/Terrain\] Terrain fix installed"


def extract_flips(raw, log):
    """The page "Parallax: a rock that comes and goes", save by save: the colliders of Parallax near the kerbal load by
    load, the rock there when they are as many as at most for that save, missing when one or more fewer; then what
    KSP.log says and the versions. The titles of the tables name the save, which validate.py reads."""
    every = []
    for save in FLIPS_SAVES:
        loads = flip_loads(raw, save)
        every += [(save, l, v, st) for l, v, st, _ in loads]
        counts = [c for _, _, _, c in loads if c is not None]
        most = max(counts) if counts else None
        missing = [l for l, _, _, c in loads if c is not None and c < most]
        print("## %s" % save)
        print()
        print("### Over the loads: %s" % save)
        print()
        print(ksptest.table(["loads", "colliders of Parallax, at most", "loads with the rock", "loads without it",
                             "missing at loads"],
                            [[len(loads), most if most is not None else "none", len(counts) - len(missing),
                              len(missing), ", ".join(map(str, missing)) or "none"]]))
        print()
        print("### Load by load: %s" % save)
        print()
        print(ksptest.table(["load", "colliders of Parallax", "the rock"],
                            [[l, "none" if c is None else c,
                              "none" if c is None else ("missing" if c < most else "there")]
                             for l, _, _, c in loads]))
        print()
    print("## Non-regression only")
    print()
    print("### Loads")
    print()
    print(ksptest.table(["save", "load", "vessel", "situation"],
                        [[sv, l, v or "none", st or "none"] for sv, l, v, st in every]))
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [
        ["Terrain installed", len(ksptest.log_lines(log, TERRAIN_INSTALLED))],
        ["initializing flight mode", len(ksptest.log_lines(log, r"initializing flight mode"))]]))
    print()
    print("### Versions")
    print()
    found = ksptest.log_versions(log, FLIPS_VERSIONS)
    print(ksptest.table(["assembly", "version"], [[n, v or "none"] for n, v in found.items()]))


def validate_flips(tables, install, checks):
    """The claims of "Parallax: a rock that comes and goes", from the Markdown of its extraction, save by save. Without
    this mod, the rock of both saves grows at some loads and not at others. With this mod, the rock of
    rock-flips-mun-bob is there at every load, marked (fix): what this mod promises; the rock of rock-flips-nmw still
    comes and goes, the limit: this mod alone is not enough. Once pull request #175 is in a release of Parallax, that
    last claim turns round."""
    fixed = not install.endswith("stock")
    versions = {row["assembly"]: row["version"] for row in tables.get("Versions", [[]])[0]}
    for name in ("ParallaxContinued", "Kopernicus", "KSPDiagColliders"):
        version = versions.get(name, "not read")
        checks.check("KSP.log: %s loaded" % name, version not in ("not read", "none"), detail=version)
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Terrain fix installed %s time(s): this mod %s" % (wanted, "there" if fixed else "absent"),
                 log.get("Terrain installed") == wanted, detail=log.get("Terrain installed", "not read"))
    loads = tables.get("Loads", [[]])[0]
    total = FLIPS_LOADS * len(FLIPS_SAVES)
    checks.check("%d loads of each save, KSP.log saying %d in all" % (FLIPS_LOADS, total),
                 all(len([r for r in loads if r["save"] == s]) == FLIPS_LOADS for s in FLIPS_SAVES)
                 and log.get("initializing flight mode") == str(total),
                 detail="%s, %s in KSP.log" % (", ".join("%s %d" % (s, len([r for r in loads if r["save"] == s]))
                                                         for s in FLIPS_SAVES),
                                               log.get("initializing flight mode", "none")))
    kerbal = [r for r in loads if r["situation"] == "LANDED" and r["vessel"].endswith("Kerman")]
    checks.check("the kerbal is the active craft, landed, at every load", bool(loads) and len(kerbal) == len(loads),
                 detail="%d of %d" % (len(kerbal), len(loads)))
    for save in FLIPS_SAVES:
        over, = tables.get("Over the loads: %s" % save, [[{}]])[0] or [{}]
        there = ksptest.number(over.get("loads with the rock"))
        missing = ksptest.number(over.get("loads without it"))
        read = there is not None and missing is not None and there + missing == FLIPS_LOADS
        checks.check("%s: the colliders of Parallax read at every load" % save, read,
                     detail="%s with the rock, %s without" % (over.get("loads with the rock", "none"),
                                                             over.get("loads without it", "none")))
        detail = "missing at loads %s" % over.get("missing at loads", "none")
        if fixed and FLIPS_FIXED[save]:
            checks.check("%s: the rock under the kerbal is there at every load" % save, read and missing == 0,
                         fix=True, detail=detail)
            continue
        checks.check("%s: the rock under the kerbal grows at some loads" % save, bool(there),
                     detail="%s of %d" % (over.get("loads with the rock", "none"), FLIPS_LOADS))
        checks.check("%s: and is missing at others%s" % (save, ": this mod alone is not enough" if fixed else ""),
                     bool(missing), detail=detail)
