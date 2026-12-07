"""What the scripts of "Checking the ground" share, on top of ksptest.py: the installs, the games and the saves, the
loads of a save played and read by KSP Diag - Landed Vessel and KSP Diag - Terrain Height, and their tables when they
are extracted.

Two solar systems, three games: the four stock worlds are played in the game terrain, on stock (without this mod) and
fix (with it), and in the game terrain-kopernicus under Kopernicus, on kopernicus-stock and kopernicus-fix; the Moon
and Earth of Real Solar System in the game terrain-rss, on rss-stock and rss-fix, the same installs plus Real Solar
System. The game terrain is also played with Deferred (deferred-stock, deferred-fix) and with Kerbal Planetary Base
Systems (kpbs-stock, kpbs-fix) installed; the game terrain-kopernicus with Parallax Continued (parallax-stock,
parallax-fix), which requires Kopernicus.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import terrain
    from terrain import ksptest
"""
import math
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
CHECKING = os.path.join(os.path.dirname(AUTOMATION), "checking")
NON_REGRESSION = os.path.join(os.path.dirname(AUTOMATION), "non-regression")
LIMITS = os.path.join(os.path.dirname(AUTOMATION), "limits")
# The mods of each install, stock first.
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt",
            "kopernicus-stock": "mods-kopernicus-stock.txt", "kopernicus-fix": "mods-kopernicus-fix.txt",
            "rss-stock": "mods-rss-stock.txt", "rss-fix": "mods-rss-fix.txt",
            "deferred-stock": "mods-deferred-stock.txt", "deferred-fix": "mods-deferred-fix.txt",
            "kpbs-stock": "mods-kpbs-stock.txt", "kpbs-fix": "mods-kpbs-fix.txt",
            "parallax-stock": "mods-parallax-stock.txt", "parallax-fix": "mods-parallax-fix.txt"}
# The sandbox game of each install, under saves/: one per solar system, and one under Kopernicus, whose saves no
# install without it loads, and that the installs of Parallax, which requires Kopernicus, share.
GAMES = {"stock": "terrain", "fix": "terrain", "kopernicus-stock": "terrain-kopernicus",
         "kopernicus-fix": "terrain-kopernicus", "rss-stock": "terrain-rss", "rss-fix": "terrain-rss",
         "deferred-stock": "terrain", "deferred-fix": "terrain", "kpbs-stock": "terrain", "kpbs-fix": "terrain",
         "parallax-stock": "terrain-kopernicus", "parallax-fix": "terrain-kopernicus"}


def checking(page, save):
    return os.path.join(CHECKING, page, save + ".sfs.zip")


def non_regression(mod, page, save):
    return os.path.join(NON_REGRESSION, mod, page, save + ".sfs.zip")


# The bodies of the loading page, by series: the save of each, and the body as the page names it.
LOADING = {"kerbin": "Kerbin", "mun": "Mun", "minmus": "Minmus", "gilly": "Gilly", "moon": "the Moon",
           "earth": "Earth"}
STOCK_WORLDS = ["kerbin", "mun", "minmus", "gilly"]
RSS_WORLDS = ["moon", "earth"]
# The non-regression test under Kopernicus: the saves of the loading page, copied under its own name.
RELOADED = "a-landed-craft-reloaded-in-flight"
# The non-regression test of Real Solar System's ground workaround: the saves of the loading page, copied under its own
# name, the craft on Earth set from PRELAUNCH to LANDED, the situation in which the workaround runs.
WORKAROUND = "the-ground-workaround"
# The non-regression test of the approach protocol on the Moon of Real Solar System, its rover set for the low gravity.
PARKED = "coming-back-to-a-craft-left-parked-on-the-moon"
# The non-regression test of the switching protocol on the Moon of Real Solar System, the capsule 3 km away, unloaded.
SWITCHED = "switching-to-a-craft-left-parked-on-the-moon"
# The non-regression test of Deferred, one page and two protocols, each its folder: loading, then approach.
DRAWN = "drawing-the-ground"
DRAWN_LOADING, DRAWN_APPROACH = DRAWN + "-loading", DRAWN + "-approach"
# The non-regression test of Kerbal Planetary Base Systems: a base of its parts on a slope of Kerbin, loaded again and
# again by the protocol of the loading page. Its save was made on stock; step 2 of _setup/setup.py saves it again with
# this mod (kpbs-fix), and the page loads that one, on both installs: made on stock, the base lies 35 mm inside the
# ground of this mod, which throws it up by some 14 mm above where it comes to rest, at every load (2026-12-06).
BASE = "a-base-on-the-ground"
BASE_STOCK = "terrain-%s-kerbin" % BASE
BASE_SAVED_AGAIN = "terrain-%s-save-again-kerbin" % BASE
# The first non-regression test of Parallax Continued: the saves of the loading page on Kerbin and Minmus, copied under
# its own name. Gilly is left out: two groups of Parallax's rocks grow where its capsule stands and throw it off at
# every load, with this mod and without it (Parallax 1.0.5, 2026-10-18); the Mun has a page of its own, in progress.
ON_ITS_GROUND = "loading-a-craft-on-its-ground"
PARALLAX_WORLDS = ["kerbin", "minmus"]
# The second, the approach protocol in the tundra of Kerbin, at 72 degrees north: Parallax grows no object with a
# collider there, that would stop the rover; its own save, made on stock, the rover driving off south-east.
COMING_BACK = "coming-back-to-a-craft-on-its-ground"
# The limit of stock the seam between subdivision levels, which this mod widens: a rocket on the launchpad, reverted to
# launch again and again, Kerbin on stock and fix, the Earth of Real Solar System on rss-stock and rss-fix.
SEAM = "the-seam-between-subdivision-levels"
SEAM_FOLDER = os.path.join(LIMITS, "stock", SEAM)


def saved_again(save):
    """The name of a save once saved again with this mod: -save-again before the body it ends with (terrain-loading-moon
    → terrain-loading-save-again-moon), or at its end when it names none."""
    head, _, body = save.rpartition("-")
    if body in LOADING and save not in RSS_PROVIDED_WHOLE:
        return "%s-save-again-%s" % (head, body)
    return save + "-save-again"


# The saves of Real Solar System, made by hand under Real Solar System 20.1.3, the starting point of those the pages
# load: step 3 of _setup/setup.py loads each with this mod under the release CKAN offers (rss-fix), and saves it again
# once it has come to rest (saved_again). The ground of the Moon of 20.2.0.0 lies 135 mm below that of 20.1.3, beyond
# what KSP sets back onto the ground on its own; the pages load the saves made again, on both installs.
RSS_PROVIDED_WHOLE = ["terrain-" + PARKED, "terrain-" + SWITCHED]
RSS_STARTS = (["terrain-loading-" + s for s in RSS_WORLDS] + ["terrain-driving-earth"] +
              ["terrain-%s-%s" % (WORKAROUND, s) for s in RSS_WORLDS] + RSS_PROVIDED_WHOLE)
# Of those, the saves whose craft is flown away from (the switching protocol switches to the capsule, unloaded): saved
# again with what this mod writes into them. The others lose it (strip_this_mod): without this mod, KSP must load them
# as it would a save of its own, its pass that sets a craft back onto the ground included.
RSS_KEEPS_THIS_MOD = ["terrain-" + SWITCHED]

# The saves no script makes, by game; the first of each is a sandbox save, the persistent.sfs of the game is made from
# it. Each page has its own.
PROVIDED = {
    "terrain": [checking("loading", "terrain-loading-" + s) for s in STOCK_WORLDS] +
               [checking("approach", "terrain-approach"), checking("switching", "terrain-switching"),
                checking("driving", "terrain-driving-kerbin")] +
               [non_regression("deferred", DRAWN, "terrain-%s-%s" % (DRAWN, s)) for s in STOCK_WORLDS] +
               [non_regression("deferred", DRAWN, "terrain-%s-approach" % DRAWN)] +
               [non_regression("kerbal-planetary-base-systems", BASE, BASE_STOCK)],
    # The starting points of step 3 of _setup/setup.py (RSS_STARTS).
    "terrain-rss": [checking("loading", "terrain-loading-" + s) for s in RSS_WORLDS] +
                   [checking("driving", "terrain-driving-earth")] +
                   [non_regression("real-solar-system", WORKAROUND, "terrain-%s-%s" % (WORKAROUND, s))
                    for s in RSS_WORLDS] +
                   [non_regression("real-solar-system", PARKED, "terrain-" + PARKED),
                    non_regression("real-solar-system", SWITCHED, "terrain-" + SWITCHED)],
    "terrain-kopernicus": [non_regression("kopernicus", RELOADED, "terrain-%s-%s" % (RELOADED, s))
                           for s in STOCK_WORLDS] +
                          [non_regression("parallax", ON_ITS_GROUND, "terrain-%s-%s" % (ON_ITS_GROUND, s))
                           for s in PARALLAX_WORLDS] +
                          [non_regression("parallax", COMING_BACK, "terrain-" + COMING_BACK)],
}
# The saves each page loads, by install: a page is played in these installs alone.
SAVES = {
    "loading": {"stock": ["terrain-loading-" + s for s in STOCK_WORLDS],
                "fix": ["terrain-loading-" + s for s in STOCK_WORLDS],
                "rss-stock": [saved_again("terrain-loading-" + s) for s in RSS_WORLDS],
                "rss-fix": [saved_again("terrain-loading-" + s) for s in RSS_WORLDS]},
    "approach": {"stock": ["terrain-approach"], "fix": ["terrain-approach"]},
    "switching": {"stock": ["terrain-switching"], "fix": ["terrain-switching"]},
    "driving": {"stock": ["terrain-driving-kerbin"], "fix": ["terrain-driving-kerbin"],
                "rss-stock": [saved_again("terrain-driving-earth")], "rss-fix": [saved_again("terrain-driving-earth")]},
    # Launched from the Vehicle Assembly Building, not loaded: loaded on the launchpad from a save, the same craft flew
    # a lower curve than launched, and on Earth hit the coast in three flights out of eight.
    "flight": {"stock": [], "fix": [], "rss-stock": [], "rss-fix": []},
    RELOADED: {"kopernicus-stock": ["terrain-%s-%s" % (RELOADED, s) for s in STOCK_WORLDS],
               "kopernicus-fix": ["terrain-%s-%s" % (RELOADED, s) for s in STOCK_WORLDS]},
    WORKAROUND: {"rss-stock": [saved_again("terrain-%s-%s" % (WORKAROUND, s)) for s in RSS_WORLDS],
                 "rss-fix": [saved_again("terrain-%s-%s" % (WORKAROUND, s)) for s in RSS_WORLDS]},
    PARKED: {"rss-stock": [saved_again("terrain-" + PARKED)], "rss-fix": [saved_again("terrain-" + PARKED)]},
    SWITCHED: {"rss-stock": [saved_again("terrain-" + SWITCHED)], "rss-fix": [saved_again("terrain-" + SWITCHED)]},
    DRAWN_LOADING: {"deferred-stock": ["terrain-%s-%s" % (DRAWN, s) for s in STOCK_WORLDS],
                    "deferred-fix": ["terrain-%s-%s" % (DRAWN, s) for s in STOCK_WORLDS]},
    DRAWN_APPROACH: {"deferred-stock": ["terrain-%s-approach" % DRAWN], "deferred-fix": ["terrain-%s-approach" % DRAWN]},
    BASE: {"kpbs-stock": [BASE_SAVED_AGAIN], "kpbs-fix": [BASE_SAVED_AGAIN]},
    ON_ITS_GROUND: {"parallax-stock": ["terrain-%s-%s" % (ON_ITS_GROUND, s) for s in PARALLAX_WORLDS],
                    "parallax-fix": ["terrain-%s-%s" % (ON_ITS_GROUND, s) for s in PARALLAX_WORLDS]},
    COMING_BACK: {"parallax-stock": ["terrain-" + COMING_BACK], "parallax-fix": ["terrain-" + COMING_BACK]},
    # Launched from the Vehicle Assembly Building, then reverted to launch: no save loaded.
    SEAM: {"stock": [], "fix": [], "rss-stock": [], "rss-fix": []},
}
# The crafts each page launches, put into Ships/VAB of both games.
CRAFTS = {"flight": [os.path.join(CHECKING, "flight", "Quad-Rocket.craft")],
          SEAM: [os.path.join(SEAM_FOLDER, "Diag3-Rocket.craft")]}

GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, games=GAMES, crafts=CRAFTS)


def series_of(save):
    """The series a save plays: terrain-loading-kerbin → kerbin."""
    return save.rsplit("-", 1)[1]


# --- Playing -----------------------------------------------------------------------------------------------------

# What each instrument records, and the live value the protocol waits for until it stops moving.
INSTRUMENTS = {"landedvessel": "SettledMm", "terrainheight": "CollisionSurfaceMm"}


def wait_for_digits(instrument, within=0.0005, hold=4, most=30):
    """What the protocol asks a player: watch the live line of the instrument until its digits stop moving (within
    0.0005 mm over two seconds, read every half second). Returns the seconds it took, or None when they still moved
    after most seconds."""
    last, still, waited = None, 0, 0.0
    while waited < most:
        value = ksptest.call(instrument + "_read")["live"][INSTRUMENTS[instrument]]
        still = still + 1 if last is not None and value is not None and abs(value - last) < within else 0
        if still >= hold:
            return waited
        last = value
        ksptest.wait(0.5)
        waited += 0.5
    return None


def play_loads(options, saves):
    """Loads each save again and again (--loads), in the order given; for each load waits until the craft lies still
    and the digits of both instruments stop moving, then records in both. One section per load, "<series> load <n>".
    It never saves the game."""
    ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    for save in saves:
        for load in range(1, options.loads + 1):
            ksptest.section("%s load %d" % (series_of(save), load))
            ksptest.read("load_save", folder=folder, save=save)
            for instrument in INSTRUMENTS:
                ksptest.call(instrument + "_clear")
                ksptest.call(instrument + "_show_window", visible=False)
            ksptest.wait_for_rest(speed=0.005, least=5, most=120)
            ksptest.entry("digits", {i: wait_for_digits(i) for i in INSTRUMENTS})
            for instrument in INSTRUMENTS:
                ksptest.read(instrument + "_record")
    ksptest.finish(options)


def play_trips(options, save, heading=180.0, speed=15, slow_from=80, home_speed=5):
    """Plays the approach protocol in one single flight: loads the save once, the rover beside the parked craft, which
    is its target, and drives round trips (--trips): away along heading at speed (m/s) until the game unloads the
    craft, then back until physics takes it over again, the last slow_from metres at home_speed onto its starting spot.
    Records in both instruments at the five lines of each trip, one section per line, "trip <n> line <k>", with the
    distance to the craft. Infinite Electricity is turned on for the rover. It never saves the game."""
    away, back = heading, (heading + 180) % 360

    def distance_to_target():
        return [v for v in ksptest.call("list_vessels") if v["target"]][0]["distance"]

    def record(trip, line):
        ksptest.section("trip %d line %d" % (trip, line))
        ksptest.read("landedvessel_record")
        ksptest.read("terrainheight_record")
        ksptest.entry("distance", round(distance_to_target(), 1))

    ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    ksptest.section("load")
    ksptest.read("load_save", folder=folder, save=save)
    ksptest.call("set_cheats", infinite_electricity=True)
    for instrument in INSTRUMENTS:
        ksptest.call(instrument + "_clear")
        ksptest.call(instrument + "_show_window", visible=False)
    rover = ksptest.call("get_state")["vessel"]
    home = (rover["latitude"], rover["longitude"])
    ksptest.wait(5)

    for trip in range(1, options.trips + 1):
        # Line 1: beside the craft.
        wait_for_digits("terrainheight")
        record(trip, 1)
        # Line 2: past 350 m, the craft packed again.
        ksptest.call("drive", heading=away, speed=speed, distance=700)
        ksptest.wait(2)
        record(trip, 2)
        # Line 3: past 2500 m, the craft unloaded.
        ksptest.call("drive", heading=away, speed=speed, distance=1900)
        ksptest.wait(2)
        record(trip, 3)
        # Turn round beyond 3 km. Line 4: back under 2250 m, the craft loaded again, still packed.
        ksptest.call("drive", heading=away, speed=speed, distance=500)
        ksptest.call("drive", heading=back, speed=speed, distance=distance_to_target() - 2000)
        ksptest.wait(3)
        record(trip, 4)
        # Line 5: back on the starting spot, the craft handed over to physics a few seconds ago.
        ksptest.call("drive", heading=back, speed=speed, distance=distance_to_target() - slow_from)
        ksptest.call("drive_to", latitude=home[0], longitude=home[1], speed=home_speed, tolerance=1)
        ksptest.wait(4)
        wait_for_digits("terrainheight")
        record(trip, 5)
    ksptest.finish(options)


def play_switches(options, save):
    """Plays the switching protocol: loads the save again and again (--rounds), which opens on the rover with the
    capsule as its target, and records in both instruments three seconds after the scene opens (line 1: the capsule
    packed, or unloaded and nothing to read when it lies beyond 2500 m); then switches to the capsule as the ] key does
    (as Switch To of the map view does when it is not loaded), waits four seconds and for the digits of both
    instruments to stop moving, and records again (line 2). One section per line, "round <n> line <k>", with the
    target and the craft flown. It never saves the game."""

    def record(round_, line):
        ksptest.section("round %d line %d" % (round_, line))
        ksptest.read("landedvessel_record")
        ksptest.read("terrainheight_record")
        ksptest.entry("flying", ksptest.call("get_state")["vessel"]["name"])

    ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    for round_ in range(1, options.rounds + 1):
        ksptest.section("round %d load" % round_)
        ksptest.read("load_save", folder=folder, save=save)
        for instrument in INSTRUMENTS:
            ksptest.call(instrument + "_clear")
            ksptest.call(instrument + "_show_window", visible=False)
        targets = [v for v in ksptest.call("list_vessels") if v["target"]]
        if len(targets) != 1:
            raise SystemExit("the save should open with the capsule as the target of the rover")
        ksptest.entry("target", {"name": targets[0]["name"], "distance": round(targets[0]["distance"], 1)})
        # Line 1: flying the rover, the capsule held where the save put it.
        ksptest.wait(3)
        record(round_, 1)
        # Line 2: the capsule flown, physics running on it, its digits still.
        ksptest.call("switch_vessel", vessel=targets[0]["id"])
        ksptest.wait(4)
        ksptest.entry("digits", {i: wait_for_digits(i) for i in INSTRUMENTS})
        record(round_, 2)
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

def mm3(value):
    """A length in millimetres to three decimals, as the pages of the ground write them: +30.145."""
    return "none" if value is None else format(value, "+,.3f")


def float_step_mm(distance_mm):
    """The step of a float at that distance from the centre of the body, in millimetres: 2^(e - 23) m, e the exponent
    of the distance in metres."""
    return 2.0 ** (math.floor(math.log2(distance_mm / 1000.0)) - 23) * 1000.0


def moves_by_load(log):
    """KSP's own pass that sets a landed craft back onto the ground at loading, load by load: [None, "up 0.128m"...],
    one item per "initializing flight mode" of KSP.log (one per load, in order), the move it wrote, or None."""
    loads = []
    for line in ksptest.log_lines(log, r"initializing flight mode|ground contact! - error\. Moving Vessel"):
        if "initializing flight mode" in line:
            loads.append(None)
        elif loads:
            loads[-1] = re.search(r"Moving Vessel\s+(.*)$", line).group(1).strip()
    return loads


def loads(raw, log):
    """The loads of a raw log of play_loads, in order: dicts with series, load, the two records (landed, ground: None
    when the instrument recorded nothing), the situation the load gave back, the seconds the craft took to lie still,
    and the move KSP wrote in KSP.log (None)."""
    found = []
    for title, entries in ksptest.parse_log(raw):
        match = re.match(r"^(\w+) load (\d+)$", title or "")
        if not match:
            continue
        load = {"series": match.group(1), "load": int(match.group(2)), "landed": None, "ground": None,
                "situation": None, "rest": None}
        for e in entries:
            if e["source"] == "load_save":
                load["situation"] = (e["data"].get("vessel") or {}).get("situation")
            elif e["source"] == "rest":
                load["rest"] = None if e["data"].get("timeout") else e["data"]["seconds"]
            elif e["source"] == "landedvessel_record":
                load["landed"] = e["data"]
            elif e["source"] == "terrainheight_record":
                load["ground"] = e["data"]
        found.append(load)
    moves = moves_by_load(log)
    for i, load in enumerate(found):
        load["moved by KSP"] = moves[i] if i < len(moves) else None
    return found, len(moves)


def value(record, key):
    return None if record is None else record.get(key)


def difference(load):
    collision, computed = value(load["ground"], "CollisionSurfaceMm"), value(load["ground"], "ComputedTerrainMm")
    return None if collision is None or computed is None else collision - computed


def spread(values):
    values = [v for v in values if v is not None]
    return max(values) - min(values) if values else None


def by_load(found, series, cell):
    """A table with one row per load and one column per series."""
    count = max([l["load"] for l in found] or [0])
    rows = []
    for n in range(1, count + 1):
        cells = {l["series"]: cell(l) for l in found if l["load"] == n}
        rows.append([n] + [cells.get(s, "none") for s in series])
    return rows


def marked(text, load):
    """A cell marked with KSP's own move, as the page writes it: +126.724 *(moved up)*."""
    move = load["moved by KSP"]
    return text if move is None else "%s *(moved %s)*" % (text, move.split()[0])


# What this mod writes in KSP.log: the Terrain fix once when installed, at the Info level.
TERRAIN_INSTALLED = r"\[NMW/Terrain\] Terrain fix installed"
# What this mod writes about each body it places the terrain of, or leaves as stock builds it when a correction is
# too large to be a rounding error (its safeguard): under Kopernicus, under Deferred.
KOPERNICUS_LOG = [("terrain placed in double precision", r"\[NMW/Terrain\] .*: terrain placed in double precision"),
                  ("correction refused", r"\[NMW/Terrain\] .*too large to be a rounding error")]
DEFERRED_LOG = KOPERNICUS_LOG
KPBS_LOG = KOPERNICUS_LOG
PARALLAX_LOG = KOPERNICUS_LOG
# Under Real Solar System: its ground workaround (VesselGroundPositionEnhancer), once per landed craft going off rails,
# and what this mod writes about each body, as above.
RSS_LOG = [("Real Solar System's workaround ran", r"\[RSS-VGPE\] CheckGroundCollision\(\)")] + KOPERNICUS_LOG
# The assemblies whose version KSP.log gives, for the pages to tell what they ran with: their mods.txt asks CKAN for
# the latest version.
KOPERNICUS_VERSIONS = ["Kopernicus", "ModularFlightIntegrator", "KSPTextureLoader"]
RSS_VERSIONS = ["RealSolarSystem"] + KOPERNICUS_VERSIONS
DEFERRED_VERSIONS = ["Deferred", "Shabby"]
# The plugin of Kerbal Planetary Base Systems; Community Category Kit writes its line in a form log_versions does not
# read ("CCK v5.1.0.0 / v5.1.0.0 for KSP v1"), Community Resource Pack has no assembly.
KPBS_VERSIONS = ["PlanetarySurfaceStructures"]
# Parallax Continued and what it requires: Kopernicus, KSPBurst, and Deferred, which nobody plays Parallax without.
PARALLAX_VERSIONS = ["ParallaxContinued", "KSPBurst"] + KOPERNICUS_VERSIONS + DEFERRED_VERSIONS


def versions_table(log, names):
    """The table of the versions KSP.log gives for the assemblies of names ("not loaded" for one it does not list)."""
    return ksptest.table(["assembly", "version"], [[name, version or "not loaded"]
                                                   for name, version in ksptest.log_versions(log, names).items()])


# What this mod writes into a save: a node per vessel for each of its vessel modules, and skipGroundPositioning set on
# a craft in PRELAUNCH (KSP then skips its pass that sets a craft back onto the ground, which the mod replaces).
THIS_MOD_NODES = ("PhysicsHold", "LandedShapeModule")


def strip_this_mod(path):
    """Takes out of a save what this mod wrote into it: the nodes of its vessel modules, and skipGroundPositioning set
    back to False on every vessel. Returns how many nodes it took out."""
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.read().splitlines(keepends=True)
    kept, removed, i = [], 0, 0
    while i < len(lines):
        if lines[i].strip() in THIS_MOD_NODES and i + 1 < len(lines) and lines[i + 1].strip() == "{":
            # The node, its braces and all it holds.
            depth, i = 0, i + 1
            while i < len(lines):
                text = lines[i].strip()
                depth += (text == "{") - (text == "}")
                i += 1
                if depth == 0:
                    break
            removed += 1
            continue
        kept.append(re.sub(r"^(\s*skipGroundPositioning = )True(\s*)$", r"\g<1>False\g<2>", lines[i]))
        i += 1
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("".join(kept))
    return removed


# The same, with the moves of that workaround, or of KSP's own pass, written in KSP.log: for the pages that do not
# load a save at every reading, where moves_by_load does not apply.
RSS_MOVES_LOG = RSS_LOG[:1] + [("Moving Vessel", r"ground contact! - error\. Moving Vessel")] + RSS_LOG[1:]


def extract_loads(raw, log, highest=False, log_counts=(), versions=()):
    """Prints the Markdown of the loads of the saves, from the raw log of play_loads and the KSP.log of its session.
    First the tables the page shows: Moved by load, the spread of Settled set against the step of a float, Difference
    by load with its spread; with highest, Highest by load, how far the craft rose above where the save put it, with
    the most of each world. Then a section the page does not show, for the non-regression tests only: log_counts adds
    to its table of KSP.log a count per (name, pattern), versions a table of the version KSP.log gives for each
    assembly it names (the page tells it: its mods.txt asks CKAN for the latest)."""
    found, inits = loads(raw, log)
    series = []
    for l in found:
        if l["series"] not in series:
            series.append(l["series"])
    names = [LOADING.get(s, s) for s in series]

    print("## Moved (mm)")
    print()
    print(ksptest.table(["load"] + names, by_load(found, series,
                                                  lambda l: marked(mm3(value(l["landed"], "MovedMm")), l))))
    print()
    print("## Settled")
    print()
    rows = []
    for s, name in zip(series, names):
        mine = [l for l in found if l["series"] == s]
        rails = [value(l["landed"], "OnRailsMm") for l in mine]
        settled = spread([value(l["landed"], "SettledMm") for l in mine])
        known = [r for r in rails if r is not None]
        step = float_step_mm(known[0]) if known else None
        rows.append([name, len(mine), "%s km" % format(known[0] / 1e6, ",.1f") if known else "none",
                     "%.3g mm" % step if step else "none", "%.3f mm" % spread(rails) if known else "none",
                     "%.3f mm" % settled if settled is not None else "none",
                     "%.2f" % (settled / step) if settled is not None and step else "none"])
    print(ksptest.table(["series", "loads", "distance to the centre", "float step there", "spread of *On rails*",
                         "spread of *Settled*", "in steps"], rows))
    print()
    print("## Difference (mm)")
    print()
    rows = by_load(found, series, lambda l: marked(mm3(difference(l)), l))
    rows.append(["**lowest to highest**"] +
                ["**%.3f**" % spread([difference(l) for l in found if l["series"] == s]) for s in series])
    rows.append(["*the same, for the height KSP computes*"] +
                ["*%.3f*" % spread([value(l["ground"], "ComputedTerrainMm") for l in found if l["series"] == s])
                 for s in series])
    print(ksptest.table(["load"] + names, rows))
    print()
    if highest:
        print("## Highest (mm)")
        print()
        rows = by_load(found, series, lambda l: mm3(value(l["landed"], "HighestMm")))
        rows.append(["**most**"] + ["**%.3f**" % max([v for v in (value(l["landed"], "HighestMm") for l in found
                                                                     if l["series"] == s) if v is not None] or [0])
                                    for s in series])
        print(ksptest.table(["load"] + names, rows))
        print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [
        ["Terrain installed", len(ksptest.log_lines(log, TERRAIN_INSTALLED))],
        ["initializing flight mode", inits],
        ["Moving Vessel", sum(1 for l in found if l["moved by KSP"])]] +
        [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in log_counts]))
    if versions:
        print()
        print("### Versions")
        print()
        print(versions_table(log, versions))
    print()
    print("### Loads")
    print()
    print(ksptest.table(["series", "load", "situation", "rest (s)", "moved by KSP"],
                        [[l["series"], l["load"], l["situation"] or "none",
                          "none" if l["rest"] is None else l["rest"], l["moved by KSP"] or "—"] for l in found]))


def trip_lines(raw):
    """The lines of the protocol, in order: dicts with trip, line, the two records and the distance."""
    found = []
    for title, entries in ksptest.parse_log(raw):
        match = re.match(r"^trip (\d+) line (\d+)$", title or "")
        if not match:
            continue
        line = {"trip": int(match.group(1)), "line": int(match.group(2)), "landed": None, "ground": None,
                "distance": None}
        for e in entries:
            if e["source"] == "landedvessel_record":
                line["landed"] = e["data"]
            elif e["source"] == "terrainheight_record":
                line["ground"] = e["data"]
            elif e["source"] == "distance":
                line["distance"] = e["data"]
        found.append(line)
    return found


def trip_at(found, trip, line):
    return next((l for l in found if l["trip"] == trip and l["line"] == line), None)


def extract_trips(raw, log, log_counts=(), versions=()):
    """Prints the Markdown of the round trips of play_trips, from its raw log and the KSP.log of its session. First
    the tables the page shows: the craft, Moved once physics has taken it over again, round trip by round trip; the
    ground, Difference before each round trip, back in range and once settled; the spreads over the whole series,
    against the step of a float there. Then a section the page does not show, for the non-regression tests only: what
    KSP.log says of this mod, plus a count per (name, pattern) of log_counts, the version of each assembly of versions,
    and each line of the protocol with the distance it was recorded at and the craft's Highest."""
    found = trip_lines(raw)
    trips = sorted({l["trip"] for l in found})

    def moved(l):
        return value(l and l["landed"], "MovedMm")

    def ground(l):
        return None if l is None else difference(l)

    print("## The craft (mm)")
    print()
    rows = [["start: the save loaded", mm3(moved(trip_at(found, 1, 1)))]]
    rows += [[t, mm3(moved(trip_at(found, t, 5)))] for t in trips]
    print(ksptest.table(["round trip", "*Moved*, back in physics"], rows))
    print()

    print("## The ground (mm)")
    print()
    rows = []
    for t in trips:
        before, back, settled = (ground(trip_at(found, t, line)) for line in (2, 4, 5))
        rows.append([t, mm3(before), mm3(back), mm3(settled),
                     "**%s**" % mm3(None if before is None or settled is None else settled - before)])
    print(ksptest.table(["round trip", "line 2, before", "line 4, back in range", "line 5, settled",
                         "across the round trip"], rows))
    print()

    print("## Over the series")
    print()
    def rails(trip, line):
        l = trip_at(found, trip, line)
        return value(l and l["landed"], "OnRailsMm")

    known = [rails(t, 4) for t in trips if rails(t, 4) is not None]
    away = [abs(rails(t, 4) - rails(t, 2)) for t in trips if rails(t, 4) is not None and rails(t, 2) is not None]
    ends = [trip_at(found, 1, 1)] + [trip_at(found, t, 5) for t in trips]
    settled = [value(l and l["landed"], "SettledMm") for l in ends]
    steps = [abs(ground(trip_at(found, t, 5)) - ground(trip_at(found, t, 4))) for t in trips
             if ground(trip_at(found, t, 5)) is not None and ground(trip_at(found, t, 4)) is not None]
    computed = [value(l["ground"], "ComputedTerrainMm") for l in found if l["line"] != 3]

    def mm(v):
        return "none" if v is None else "%.3f mm" % v

    print(ksptest.table(["what", "spread"], [
        ["distance to the centre", "%s km" % format(known[0] / 1e6, ",.1f") if known else "none"],
        ["float step there", "%.3g mm" % float_step_mm(known[0]) if known else "none"],
        ["*On rails*, from line 2 to line 4, at most", mm(max(away) if away else None)],
        ["*Settled*, at the start and after each round trip", mm(spread(settled))],
        ["*Difference*, the same", mm(spread([ground(l) for l in ends]))],
        ["*Difference*, from line 4 to line 5, at most", mm(max(steps) if steps else None)],
        ["the height KSP computes, every line read", mm(spread(computed))]]))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"],
                        [["Terrain installed", len(ksptest.log_lines(log, TERRAIN_INSTALLED))]] +
                        [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in log_counts]))
    if versions:
        print()
        print("### Versions")
        print()
        print(versions_table(log, versions))
    print()
    print("### Lines")
    print()
    # *Highest*: how far above where it was handed back the craft went before coming to rest, which tells a craft
    # thrown up by the ground, and perhaps come down on another spot.
    print(ksptest.table(["trip", "line", "distance (m)", "read", "*Highest* (mm)"],
                        [[l["trip"], l["line"], "none" if l["distance"] is None else "%.0f" % l["distance"],
                          "yes" if value(l["landed"], "SettledMm") is not None else "no",
                          mm3(value(l["landed"], "HighestMm"))] for l in found]))


def switch_lines(raw):
    """The lines of the protocol, in order: dicts with round, line, the two records, the craft flown and the target
    of the round (its name, its distance)."""
    found, target = [], None
    for title, entries in ksptest.parse_log(raw):
        for e in entries:
            if e["source"] == "target":
                target = e["data"]
        match = re.match(r"^round (\d+) line (\d+)$", title or "")
        if not match:
            continue
        line = {"round": int(match.group(1)), "line": int(match.group(2)), "landed": None, "ground": None,
                "flying": None, "target": target}
        for e in entries:
            if e["source"] == "landedvessel_record":
                line["landed"] = e["data"]
            elif e["source"] == "terrainheight_record":
                line["ground"] = e["data"]
            elif e["source"] == "flying":
                line["flying"] = e["data"]
        found.append(line)
    return found


def switch_at(found, round_, line):
    return next((l for l in found if l["round"] == round_ and l["line"] == line), None)


def extract_switches(raw, log, highest=False, log_counts=(), versions=()):
    """Prints the Markdown of the switches of play_switches, from its raw log and the KSP.log of its session. First
    the tables the page shows: the capsule, Moved once the switch has handed it to physics, round by round; the
    ground, Difference (the collision surface minus the height KSP computes) as the save opens and after the switch;
    the spreads over the whole series, against the step of a float there. When the capsule is never read as the save
    opens (unloaded, beyond 2500 m), what line 1 would give is left out. With highest, the capsule's table also gives
    Highest, how far above where it was handed back it went before coming to rest. Then a section the page does not show, for
    the non-regression tests only: what KSP.log says of this mod, plus a count per (name, pattern) of log_counts, the
    version of each assembly of versions, and each line of the protocol with the craft flown when it was recorded."""
    found = switch_lines(raw)
    rounds = sorted({l["round"] for l in found})

    def landed(l, key):
        return value(l and l["landed"], key)

    def ground(l):
        return None if l is None else difference(l)

    print("## The capsule (mm)")
    print()
    print(ksptest.table(["round", "*Moved*, after the switch"] + (["*Highest*"] if highest else []),
                        [[r, mm3(landed(switch_at(found, r, 2), "MovedMm"))] +
                         ([mm3(landed(switch_at(found, r, 2), "HighestMm"))] if highest else []) for r in rounds]))
    print()

    print("## The ground (mm)")
    print()
    # A capsule beyond 2500 m is not loaded as the save opens: line 1 reads nothing, and is left out.
    opened = any(ground(switch_at(found, r, 1)) is not None for r in rounds)
    rows = []
    for r in rounds:
        before, after = ground(switch_at(found, r, 1)), ground(switch_at(found, r, 2))
        moved = landed(switch_at(found, r, 2), "MovedMm")
        gap = "**%s**" % mm3(None if moved is None or after is None else moved - after)
        rows.append([r, mm3(before), mm3(after), mm3(None if before is None or after is None else after - before),
                     gap] if opened else [r, mm3(after), gap])
    print(ksptest.table(["round", "line 1, the save opened", "line 2, after the switch", "across the switch",
                         "*Moved* minus *Difference*"] if opened else
                        ["round", "line 2, after the switch", "*Moved* minus *Difference*"], rows))
    print()

    print("## Over the series")
    print()
    firsts = [switch_at(found, r, 1) for r in rounds]
    seconds = [switch_at(found, r, 2) for r in rounds]
    rails = [landed(l, "OnRailsMm") for l in found]
    known = [v for v in rails if v is not None]
    switch = [abs(ground(b) - ground(a)) for a, b in zip(firsts, seconds)
              if ground(a) is not None and ground(b) is not None]
    gap = [landed(b, "MovedMm") - ground(b) for b in seconds
           if landed(b, "MovedMm") is not None and ground(b) is not None]
    computed = [value(l["ground"], "ComputedTerrainMm") for l in found]

    def mm(v):
        return "none" if v is None else "%.3f mm" % v

    print(ksptest.table(["what", "spread"], [
        ["distance to the centre", "%s km" % format(known[0] / 1e6, ",.1f") if known else "none"],
        ["float step there", "%.3g mm" % float_step_mm(known[0]) if known else "none"],
        ["*On rails*, every line read", mm(spread(rails))],
        ["*Settled*, after the switch", mm(spread([landed(l, "SettledMm") for l in seconds]))]] +
        ([["*Difference*, the save opened", mm(spread([ground(l) for l in firsts]))]] if opened else []) +
        [["*Difference*, after the switch", mm(spread([ground(l) for l in seconds]))]] +
        ([["*Difference*, across the switch, at most", mm(max(switch) if switch else None)]] if opened else []) +
        [["*Moved* minus *Difference*, after the switch", mm(spread(gap))],
         ["the height KSP computes, every line read", mm(spread(computed))]]))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"],
                        [["Terrain installed", len(ksptest.log_lines(log, TERRAIN_INSTALLED))]] +
                        [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in log_counts]))
    if versions:
        print()
        print("### Versions")
        print()
        print(versions_table(log, versions))
    print()
    print("### Lines")
    print()
    print(ksptest.table(["round", "line", "target", "distance (m)", "flying", "*Moved*"], [
        [l["round"], l["line"], (l["target"] or {}).get("name") or "none",
         "none" if (l["target"] or {}).get("distance") is None else "%.0f" % l["target"]["distance"],
         l["flying"] or "none", mm3(landed(l, "MovedMm"))] for l in found]))
