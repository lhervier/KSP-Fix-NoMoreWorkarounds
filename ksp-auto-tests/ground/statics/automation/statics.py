"""What the scripts of "Checking the statics" share, on top of ksptest.py: the installs, the game and the saves, the
loads of a save that holds two identical craft, one on a runway and one on the ground beside it, played and read by
KSP Diag - Landed Vessel and KSP Diag - Terrain Height, and their tables when they are extracted.

One game, statics, four installs: Kerbin and the runway of the KSC on stock (without this mod) and fix (with it); the
Mun and a runway placed there by Kerbal Konstructs on kk-stock and kk-fix, the same installs plus Kerbal Konstructs,
the files of that runway (and of a launch pad, far from it) merged into GameData, and KSP Diag - Colliders, which lists the colliders of the statics
near the craft. Then the shifts of the floating origin under a rover driving along the runway of the KSC, read by KSP
Diag - Terrain Height and KSP Diag - Floating Origin, and their tables. And on rss-stock and rss-fix, in a game of
their own, statics-rss, the runway of Cape Canaveral under Real Solar System, whose runway fix this mod turns off: a
rover launched onto it, the deck read at the edge between two of its pieces at each load, then across the moves of
the world. Then a capsule launched from a launch pad of Making History in several sessions of KSP; and a rover on the
runway of the KSC through days of time warp, a night and a day, the deck read under it and the lights of the KSC shot;
and, on kk-stock and kk-fix, a capsule on a launch pad Kerbal Konstructs places on the Mun, read before and after that
rover passes low over it in time warp on rails. And on career-stock and career-fix, the installs of stock and fix in
a career game of their own, statics-career: the VAB brought down by a heavy craft dropped onto it, flights around it
in ruins, then repaired, the launchpad and the runway read at each arrival; the launchpad and the runway at each of
their levels; and a craft on the launchpad through every way of leaving the flight and coming back to it, a trip of a
second craft to the Mun included. The same scene changes on Earth, on rss-career-stock and rss-career-fix, the installs
of rss-stock and rss-fix in a career game of their own, statics-rss-career. And, on stock and fix, rss-stock and
rss-fix, and opm-stock and opm-fix (the mods of stock and fix, Outer Planets Mod and Kopernicus, in a sandbox game of
their own, statics-opm), a rover moved from orbit to orbit, body by body, to read the altitude above which KSP turns
the body rather than the world around the craft. And, on rss-stock and rss-fix, a rover driven toward the CommNet
ground station of Kourou, a static of Real Solar System, its first CommNet hop read on either side of the distance at
which this mod takes the station out of its sphere. And, on kk-career-stock and kk-career-fix, the installs of kk-stock
and kk-fix in a career game of their own, statics-kk-career: a ground station of Kerbal Konstructs beside a pod on the
launchpad, opened for funds in flight, the pod's first CommNet hop read before and after. And the campaigns of
BurstPQS: loading, driving, time warp in flight, facility levels and scene changes played again with BurstPQS installed,
on burstpqs-stock and burstpqs-fix (the mods of stock and fix, Kopernicus and BurstPQS) in the game statics,
burstpqs-kk-stock and burstpqs-kk-fix (the same and Kerbal Konstructs) in the same game, burstpqs-career-stock and
burstpqs-career-fix in statics-career.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import statics
    from statics import ksptest
"""
import gzip
import math
import os
import re
import shutil
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
CHECKING = os.path.join(os.path.dirname(AUTOMATION), "checking")
# The mods of each install, stock first.
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt",
            "kk-stock": "mods-kk-stock.txt", "kk-fix": "mods-kk-fix.txt",
            "rss-stock": "mods-rss-stock.txt", "rss-fix": "mods-rss-fix.txt",
            "career-stock": "mods-career-stock.txt", "career-fix": "mods-career-fix.txt",
            "rss-career-stock": "mods-rss-career-stock.txt", "rss-career-fix": "mods-rss-career-fix.txt",
            "opm-stock": "mods-opm-stock.txt", "opm-fix": "mods-opm-fix.txt",
            "kk-career-stock": "mods-kk-career-stock.txt", "kk-career-fix": "mods-kk-career-fix.txt",
            "burstpqs-stock": "mods-burstpqs-stock.txt", "burstpqs-fix": "mods-burstpqs-fix.txt",
            "burstpqs-kk-stock": "mods-burstpqs-kk-stock.txt", "burstpqs-kk-fix": "mods-burstpqs-kk-fix.txt",
            "burstpqs-career-stock": "mods-burstpqs-career-stock.txt",
            "burstpqs-career-fix": "mods-burstpqs-career-fix.txt"}
GAME = "statics"
# Real Solar System has a game of its own: its saves are of Earth, and no install without it loads them.
RSS_GAME = "statics-rss"
# The pages that need a career (a building brought down and repaired for funds, a facility upgraded) have a game of
# their own too, on installs of their own with the mods of stock and fix: ksptest.Group makes sandbox games alone, and
# this module makes that one (put_career_game).
CAREER_GAME = "statics-career"
# The career on Earth, for the page of scene changes: the same career, in a game of its own on installs of their own
# with the mods of rss-stock and rss-fix.
RSS_CAREER_GAME = "statics-rss-career"
# Outer Planets Mod has a game of its own too, for the page of a static turning with its body: a sandbox of Kerbin, on
# installs of their own with the mods of stock and fix, Outer Planets Mod and Kopernicus.
OPM_GAME = "statics-opm"
# Kerbal Konstructs in a career, for the page of a ground station opened in flight: a station of Kerbal Konstructs opens
# for funds in a career alone (in a sandbox, every station is open from the start). A game of its own, on installs of
# their own with the mods of kk-stock and kk-fix, made by this module from the save of that page (put_kk_career_game).
KK_CAREER_GAME = "statics-kk-career"


def game_of(install):
    """The game an install plays in: a career on the career installs, the game of Real Solar System on its installs."""
    if install.startswith("kk-career"):
        return KK_CAREER_GAME
    if "career" in install:
        return RSS_CAREER_GAME if install.startswith("rss") else CAREER_GAME
    if install.startswith("opm"):
        return OPM_GAME
    return RSS_GAME if install.startswith("rss") else GAME


GAMES = {install: game_of(install) for install in INSTALLS}
NON_REGRESSION = os.path.join(os.path.dirname(AUTOMATION), "non-regression")


def checking(page, name):
    return os.path.join(CHECKING, page, name)


def non_regression(mod, page, name):
    return os.path.join(NON_REGRESSION, mod, page, name)


# The series of the loading page, by the body its save ends with: the body as the page names it, and the two craft,
# the one the save opens on first.
LOADING = {"kerbin": ("Kerbin", "on the grass", "on the runway"),
           "mun": ("the Mun", "on the ground", "on the Kerbal Konstructs runway")}
# The two craft of a save, in the order the protocol reads them.
CRAFTS = ("ground", "runway")


def saved_again(save):
    """The name of a save once saved again with this mod: statics-loading-kerbin → statics-loading-save-again-kerbin."""
    head, _, body = save.rpartition("-")
    return "%s-save-again-%s" % (head, body)


# The saves of the loading page, made by hand without this mod: their craft lie inside this mod's ground and would
# be thrown at every load. Steps 2 and 3 of _setup/setup.py load each with this mod, wait until both craft lie still,
# and save the game again (saved_again); the page loads the saves made again, on every install.
LOADING_STARTS = {"kerbin": "statics-loading-kerbin", "mun": "statics-loading-mun"}
# The two files of the runway Kerbal Konstructs places on the Mun: not in the save, merged into GameData.
KK_RUNWAY = os.path.join(checking("loading", "statics-loading-mun"), "GameData")

# The game the driving page launches its rover into: the sandbox save of Kerbin with no craft in it. Another landed
# craft within reach would keep KSP from moving the floating origin at all (Krakensbane.SafeToEngage).
DRIVING_GAME = "statics-driving-kerbin"
# The saves no script makes, by game; the first is a sandbox save, the persistent.sfs of the game is made from it.
# The game of Real Solar System, the same: its sandbox save of Earth with no craft in it, for the rover the page of
# the runway fix launches.
RUNWAY_FIX = "the-runway-fix"
RUNWAY_FIX_GAME = "statics-the-runway-fix-earth"
# The page of time warp, in flight, loads a save of a capsule landed on a launch pad Kerbal Konstructs places on the
# Mun, made by hand; the two files of that launch pad are not in the save either, merged into GameData.
TIME_WARP_IN_FLIGHT = "time-warp-in-flight"
TIME_WARP_SAVE = "statics-time-warp-mun"
KK_LAUNCH_PAD = os.path.join(non_regression("stock", "time-warp", TIME_WARP_SAVE), "GameData")
PROVIDED = {GAME: [checking("driving", DRIVING_GAME + ".sfs.zip")] +
            [checking("loading", s + ".sfs.zip") for s in LOADING_STARTS.values()] +
            [non_regression("stock", "time-warp", TIME_WARP_SAVE + ".sfs.zip")],
            RSS_GAME: [non_regression("real-solar-system", RUNWAY_FIX, RUNWAY_FIX_GAME + ".sfs.zip")],
            # The game of Outer Planets Mod: the same sandbox save of Kerbin as the game statics, no craft in it.
            OPM_GAME: [checking("driving", DRIVING_GAME + ".sfs.zip")]}
# The saves each page loads, by install: a page is played in these installs alone.
SAVES = {
    "loading": {"stock": [saved_again(LOADING_STARTS["kerbin"])], "fix": [saved_again(LOADING_STARTS["kerbin"])],
                "kk-stock": [saved_again(LOADING_STARTS["mun"])], "kk-fix": [saved_again(LOADING_STARTS["mun"])]},
}
# The driving page launches a rover onto the runway of the KSC rather than loading a save: it names no save, and is
# played on stock and fix.
SAVES["driving"] = {"stock": [], "fix": []}
# The page of the runway fix of Real Solar System launches the same rover onto the runway at Cape Canaveral, and saves
# the game itself before loading it again: no save of its own is provided.
SAVES[RUNWAY_FIX] = {"rss-stock": [], "rss-fix": []}
# The page of the launch pad launches a capsule from the Desert Launch Site of Making History, once in each of several
# sessions of KSP: no save either.
SAVES["launch-pad"] = {"stock": [], "fix": []}
# The page of time warp, on the ground, launches the rover of the driving page onto the runway of the KSC: no save.
TIME_WARP = "time-warp-on-the-ground"
SAVES[TIME_WARP] = {"stock": [], "fix": []}
# The page of time warp, in flight, loads the save of the capsule on the launch pad of the Mun, on the installs of
# Kerbal Konstructs, and launches the same rover onto the runway of the KSC before putting it on an orbit of the Mun.
SAVES[TIME_WARP_IN_FLIGHT] = {"kk-stock": [TIME_WARP_SAVE], "kk-fix": [TIME_WARP_SAVE]}
LAUNCHED = {"driving": [checking("driving", "Diag2-Rover.craft")],
            "launch-pad": [checking("launch-pad", "Capsule.craft")],
            RUNWAY_FIX: [non_regression("real-solar-system", RUNWAY_FIX, "Diag2-Rover.craft")],
            TIME_WARP: [non_regression("stock", "time-warp", "Diag2-Rover.craft")],
            TIME_WARP_IN_FLIGHT: [non_regression("stock", "time-warp", "Diag2-Rover.craft")]}
# The runway of the loading page and the launch pad of time warp lie some 200 km apart on the Mun's equator, far
# beyond the reach of each other's craft.
GAMEDATA = {"kk-stock": [KK_RUNWAY, KK_LAUNCH_PAD], "kk-fix": [KK_RUNWAY, KK_LAUNCH_PAD]}
# The page of destroyed buildings plays in the career game, on career-stock and career-fix: no save, its craft put by
# this module into the game (CAREER_CRAFTS), not by ksptest.Group, which puts craft into its sandbox games alone.
DESTROYED_BUILDINGS = "destroyed-buildings"
SAVES[DESTROYED_BUILDINGS] = {"career-stock": [], "career-fix": []}
# The page of facility levels too: it upgrades the launchpad and the runway of that game, level by level.
FACILITY_LEVELS = "facility-levels"
SAVES[FACILITY_LEVELS] = {"career-stock": [], "career-fix": []}
# The page of scene changes too, on Kerbin and on Earth: in a sandbox, three buildings of the space centre only show
# a dialog saying they are closed in that mode.
SCENE_CHANGES = "scene-changes"
SAVES[SCENE_CHANGES] = {"career-stock": [], "career-fix": [], "rss-career-stock": [], "rss-career-fix": []}
# The page of a static turning with its body launches the rover of the driving page onto the runway, then moves it from
# orbit to orbit: on the stock system, in Real Solar System and with Outer Planets Mod, each without this mod and with
# it.
TURNING = "a-static-turning-with-its-body"
SAVES[TURNING] = {"stock": [], "fix": [], "rss-stock": [], "rss-fix": [], "opm-stock": [], "opm-fix": []}
LAUNCHED[TURNING] = [non_regression("stock", TURNING, "Diag2-Rover.craft")]
# The page of a CommNet ground station loads a save made by hand in the game of Real Solar System: a rover landed on
# Earth, 27.83 km due west of the ground station of Kourou, which Real Solar System adds as a static. No craft launched.
COMMNET_STATION = "a-commnet-ground-station"
COMMNET_SAVE = "statics-a-commnet-ground-station-earth"
PROVIDED[RSS_GAME].append(non_regression("real-solar-system", COMMNET_STATION, COMMNET_SAVE + ".sfs.zip"))
SAVES[COMMNET_STATION] = {"rss-stock": [COMMNET_SAVE], "rss-fix": [COMMNET_SAVE]}
# The page of a ground station opened in flight loads a save made by hand in the career of Kerbal Konstructs: a Mk1 pod
# on the launchpad of the KSC. The station is a water tower of Kerbal Konstructs 31 m east of it, a group of its own,
# closed until the player pays to open it: its two files, not in the save, merged into GameData of kk-career-stock and
# kk-career-fix alone. No craft launched.
GROUND_STATION_OPENED = "a-ground-station-opened-in-flight"
GROUND_STATION_SAVE = "statics-a-ground-station-opened-in-flight"
SAVES[GROUND_STATION_OPENED] = {"kk-career-stock": [GROUND_STATION_SAVE], "kk-career-fix": [GROUND_STATION_SAVE]}
# The folder of the station is short: its files lie deep enough to pass the 260 characters of a Windows path.
KK_GROUND_STATION = os.path.join(non_regression("kerbal-konstructs", GROUND_STATION_OPENED, "station"), "GameData")
GAMEDATA.update({"kk-career-stock": [KK_GROUND_STATION], "kk-career-fix": [KK_GROUND_STATION]})
# The non-regression test of BurstPQS, its campaigns: five protocols of the statics on the stock worlds, each its
# folder, BurstPQS installed, without this mod (burstpqs-...-stock) and with it (burstpqs-...-fix), each on its own
# copies of the saves and craft of its page, in the folder of the test. Loading the same save and driving, on
# burstpqs-stock and burstpqs-fix (the mods of stock, Kopernicus, BurstPQS and what it requires), in the game statics;
# loading the save of the Mun and time warp in flight, on burstpqs-kk-stock and burstpqs-kk-fix (the same, Kerbal
# Konstructs and its statics), in the same game; facility levels and scene changes, on burstpqs-career-stock and
# burstpqs-career-fix, in the career game statics-career. The saves of loading are copies of those the loading page
# loads as published, saved again with this mod by its _setup: the ground of BurstPQS lies within 0.04 mm of this
# mod's.
CAMPAIGNS = "the-campaigns"
CAMPAIGNS_LOADING, CAMPAIGNS_DRIVING, CAMPAIGNS_TIME_WARP, CAMPAIGNS_LEVELS, CAMPAIGNS_SCENES = (
    CAMPAIGNS + "-" + p for p in ("loading", "driving", TIME_WARP_IN_FLIGHT, FACILITY_LEVELS, SCENE_CHANGES))
# The page each of them plays the protocol of, its claims checked on their runs (page_validation).
CAMPAIGNS_OF = {CAMPAIGNS_LOADING: "loading", CAMPAIGNS_DRIVING: "driving", CAMPAIGNS_TIME_WARP: TIME_WARP_IN_FLIGHT,
                CAMPAIGNS_LEVELS: FACILITY_LEVELS, CAMPAIGNS_SCENES: SCENE_CHANGES}
# The thresholds a campaign checks in place of those of its page, as arguments of its validate. Driving: without this
# mod, a shift moved the deck by 4.5, 25.5 and 13.6 mm at most in three runs (BurstPQS 1.0.36, 2026-12-10), the tenth
# of a float step of the driving page (6.25 mm) crossed twice; the defect, a deck that moves at all, by more than 1 mm
# at one shift at least (Lionel). With this mod, 0.021 mm.
CAMPAIGNS_THRESHOLDS = {CAMPAIGNS_DRIVING: {"stock_mm": 1.0}}


def campaigns(name):
    return non_regression("burst-pqs", CAMPAIGNS, name)


CAMPAIGNS_SAVES = {"kerbin": "statics-%s-loading-kerbin" % CAMPAIGNS, "mun": "statics-%s-loading-mun" % CAMPAIGNS,
                   "time-warp": "statics-%s-time-warp-mun" % CAMPAIGNS}
CAMPAIGNS_ROVER = campaigns("Diag2-Rover.craft")
PROVIDED[GAME] += [campaigns(s + ".sfs.zip") for s in CAMPAIGNS_SAVES.values()]
SAVES[CAMPAIGNS_LOADING] = {"burstpqs-stock": [CAMPAIGNS_SAVES["kerbin"]], "burstpqs-fix": [CAMPAIGNS_SAVES["kerbin"]],
                            "burstpqs-kk-stock": [CAMPAIGNS_SAVES["mun"]], "burstpqs-kk-fix": [CAMPAIGNS_SAVES["mun"]]}
SAVES[CAMPAIGNS_DRIVING] = {"burstpqs-stock": [], "burstpqs-fix": []}
SAVES[CAMPAIGNS_TIME_WARP] = {i: [CAMPAIGNS_SAVES["time-warp"]] for i in ("burstpqs-kk-stock", "burstpqs-kk-fix")}
SAVES[CAMPAIGNS_LEVELS] = {"burstpqs-career-stock": [], "burstpqs-career-fix": []}
SAVES[CAMPAIGNS_SCENES] = {"burstpqs-career-stock": [], "burstpqs-career-fix": []}
LAUNCHED.update({CAMPAIGNS_DRIVING: [CAMPAIGNS_ROVER], CAMPAIGNS_TIME_WARP: [CAMPAIGNS_ROVER]})
GAMEDATA.update({"burstpqs-kk-stock": [KK_RUNWAY, KK_LAUNCH_PAD], "burstpqs-kk-fix": [KK_RUNWAY, KK_LAUNCH_PAD]})
# The page of the map view launches the rover of time warp onto the runway of the KSC, in the game statics: no save.
MAP_VIEW = "the-map-view"
SAVES[MAP_VIEW] = {"stock": [], "fix": []}
LAUNCHED[MAP_VIEW] = LAUNCHED[TIME_WARP]

GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, games=GAMES, gamedata=GAMEDATA, crafts=LAUNCHED)


# The installs with this mod, and its settings file there. A page that reads the lines the Statics fix writes at
# logLevel = Debug (each static taken out of its sphere or put back under it) sets that level in its setup.py, after
# its mods are put: every setup of a page puts this mod again, its settings at their defaults.
WITH_THIS_MOD = ("fix", "kk-fix", "rss-fix", "career-fix", "rss-career-fix", "opm-fix", "kk-career-fix",
                 "burstpqs-fix", "burstpqs-kk-fix", "burstpqs-career-fix")
THIS_MOD_SETTINGS = os.path.join("GameData", "KSPFixNoMoreWorkarounds", "PluginData", "settings.cfg")


def set_statics_log_level(ksp, level="Debug"):
    """Sets logLevel in the Statics node of this mod's settings.cfg in ksp, KSP closed, and leaves every other node and
    line as it is. Stops when the file, the node or its logLevel is not found."""
    path = os.path.join(ksp, THIS_MOD_SETTINGS)
    if not os.path.isfile(path):
        raise SystemExit("no %s: this mod is not installed" % path)
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.readlines()
    node = next((i for i, line in enumerate(lines) if line.strip() == "Statics"), None)
    if node is None or node + 1 >= len(lines) or lines[node + 1].strip() != "{":
        raise SystemExit("%s: no Statics node" % path)
    for i in range(node + 2, len(lines)):
        if lines[i].strip() == "}":
            break
        match = re.match(r"^(\s*logLevel\s*=\s*)(\S+)(\s*)$", lines[i])
        if match:
            lines[i] = match.group(1) + level + match.group(3)
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.writelines(lines)
            ksptest.say("%s: logLevel = %s in the Statics node (was %s)" % (THIS_MOD_SETTINGS.replace(os.sep, "/"),
                                                                              level, match.group(2)))
            return
    raise SystemExit("%s: no logLevel in the Statics node" % path)


def setup_page_with_statics_debug(description, page):
    """The setup of a page that reads the Debug lines of the Statics fix: GROUP.setup_page, then, on an install with
    this mod, logLevel = Debug in its Statics node. With --no-install too: the mods are those another page put, its
    settings maybe at their defaults, and the page needs Debug all the same."""
    GROUP.setup_page(description, page)
    if "--list-installs" in sys.argv[1:]:
        return
    import argparse
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--install")
    install = parser.parse_known_args()[0].install
    if install in WITH_THIS_MOD:
        set_statics_log_level(ksptest.ksp_folder())


def series_of(save):
    """The series a save plays: statics-loading-save-again-kerbin → kerbin."""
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


def record(colliders):
    """Waits for the digits of both instruments to stop moving, records in both, and reads the list of KSP Diag -
    Colliders when it is installed (colliders)."""
    ksptest.entry("digits", {i: wait_for_digits(i) for i in INSTRUMENTS})
    for instrument in INSTRUMENTS:
        ksptest.read(instrument + "_record")
    if colliders:
        ksptest.read("colliders_read")


def play_loads(options, saves):
    """Loads each save again and again (--loads). For each load, as the protocol asks: waits until both craft lie
    still, records on the craft the save opens on, switches to the other craft as the switch vessel key does, waits
    until it lies still again (four seconds at least: the protocol gives it three to five), and records there. Two
    sections per load, "<series> load <n> ground" and "<series> load <n> runway". It never saves the game."""
    ksptest.begin(options)
    folder = GROUP.folder(options)
    colliders = "colliders_read" in ksptest.tools()
    ksptest.open_game(folder)
    for save in saves:
        for load in range(1, options.loads + 1):
            ksptest.section("%s load %d %s" % (series_of(save), load, CRAFTS[0]))
            ksptest.read("load_save", folder=folder, save=save)
            for instrument in INSTRUMENTS:
                ksptest.call(instrument + "_clear")
            ksptest.hide_diag_windows()
            ksptest.wait_for_rest(speed=0.005, least=5, most=120)
            record(colliders)

            others = [v for v in ksptest.call("list_vessels") if v["loaded"] and not v["active"]]
            if len(others) != 1:
                raise RuntimeError("expected one other craft within range, found %d" % len(others))
            ksptest.section("%s load %d %s" % (series_of(save), load, CRAFTS[1]))
            ksptest.read("switch_vessel", vessel=others[0]["id"])
            ksptest.wait_for_rest(speed=0.005, least=4, most=120)
            record(colliders)
    ksptest.finish(options)


# --- Saving again with this mod ----------------------------------------------------------------------------------

# What this mod writes into a save: a node per vessel for each of its vessel modules, and skipGroundPositioning set on
# a craft in PRELAUNCH (KSP then skips its pass that sets a craft back onto the ground, which the mod replaces).
THIS_MOD_NODES = ("PhysicsHold", "LandedShapeModule")


def skip_flags(text):
    """skipGroundPositioning of each vessel of a save, by its persistent id: {pid: "True" or "False"}."""
    flags, pid = {}, None
    for line in text.splitlines():
        match = re.match(r"^\t\t\t(pid|skipGroundPositioning) = (\S+)\s*$", line)
        if match and match.group(1) == "pid":
            pid = match.group(2)
        elif match and pid is not None:
            flags[pid] = match.group(2)
    return flags


def strip_this_mod(path, start):
    """Takes out of a save what this mod wrote into it: the nodes of its vessel modules, and skipGroundPositioning of
    each vessel set back to its value in the save it started from (start, a .sfs or .sfs.zip): without this mod, KSP
    loads it as it would that save. Returns how many nodes it took out."""
    flags = skip_flags(ksptest.read_save(start).decode("utf-8"))
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.read().splitlines(keepends=True)
    kept, removed, i, pid = [], 0, 0, None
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
        line = lines[i]
        match = re.match(r"^(\t\t\t)(pid|skipGroundPositioning) = (\S+)(\s*)$", line)
        if match and match.group(2) == "pid":
            pid = match.group(3)
        elif match and pid in flags:
            line = "%sskipGroundPositioning = %s%s" % (match.group(1), flags[pid], match.group(4))
        kept.append(line)
        i += 1
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("".join(kept))
    return removed


def this_mod_left(path):
    """How many nodes of this mod's vessel modules a save on the disk holds."""
    with open(path, encoding="utf-8") as f:
        return sum(1 for line in f if line.strip() in THIS_MOD_NODES)


# --- Extracting --------------------------------------------------------------------------------------------------

def mm3(value):
    """A length in millimetres to three decimals, sign and thousands separated: +30.145, 600,065,104.439."""
    return "none" if value is None else format(value, "+,.3f")


def mm(value):
    """A length in millimetres to three decimals, thousands separated, no sign."""
    return "none" if value is None else format(value, ",.3f")


def float_step_mm(distance_mm):
    """The step of a float at that distance from the centre of the body, in millimetres: 2^(e - 23) m, e the exponent
    of the distance in metres."""
    return 2.0 ** (math.floor(math.log2(distance_mm / 1000.0)) - 23) * 1000.0


def moves_by_load(log):
    """KSP's own pass that sets a landed craft back onto the ground at loading, load by load: [None, "up 0.128m"...],
    one item per "initializing flight mode" of KSP.log (one per load, in order), the moves it wrote, or None."""
    loads = []
    for line in ksptest.log_lines(log, r"initializing flight mode|ground contact! - error\. Moving Vessel"):
        if "initializing flight mode" in line:
            loads.append(None)
        elif loads:
            move = re.search(r"Moving Vessel\s+(.*)$", line).group(1).strip()
            loads[-1] = move if loads[-1] is None else loads[-1] + ", " + move
    return loads


def explosions_by_load(log):
    """The parts KSP.log says exploded, load by load: [[], ["fuelTankSmallFlat"]...], one item per "initializing
    flight mode"."""
    loads = []
    for line in ksptest.log_lines(log, r"initializing flight mode|\) Exploded!!"):
        if "initializing flight mode" in line:
            loads.append([])
        elif loads:
            loads[-1].append(re.search(r"\] (\S+) \(", line).group(1) if re.search(r"\] (\S+) \(", line) else "?")
    return loads


def readings(raw, log):
    """The readings of a raw log of play_loads, in order: dicts with series, load, craft, the two records (landed,
    ground: None when the instrument recorded nothing), the list of KSP Diag - Colliders (None when not read), the
    situation of the craft flown, the seconds it took to lie still, whether the craft flown is another than the one
    loaded or switched to (replaced: a part of it broke off, and what is left is a vessel of its own), and the move KSP
    wrote in KSP.log at that load (None) and the parts it says exploded. Returns them with the count of "initializing
    flight mode" in KSP.log."""
    found = []
    for title, entries in ksptest.parse_log(raw):
        match = re.match(r"^(\w+) load (\d+) (\w+)$", title or "")
        if not match:
            continue
        reading = {"series": match.group(1), "load": int(match.group(2)), "craft": match.group(3), "landed": None,
                   "ground": None, "colliders": None, "situation": None, "rest": None, "replaced": False}
        expected = None
        for e in entries:
            if e["source"] == "load_save":
                expected = (e["data"].get("vessel") or {}).get("id")
            elif e["source"] == "switch_vessel":
                expected = (e.get("args") or {}).get("vessel")
            elif e["source"] == "rest":
                reading["rest"] = None if e["data"].get("timeout") else e["data"]["seconds"]
                active = [v for v in e["data"].get("vessels", []) if v.get("active")]
                reading["situation"] = active[0].get("situation") if active else None
                reading["replaced"] = bool(active and expected and active[0].get("id") != expected)
            elif e["source"] == "landedvessel_record":
                reading["landed"] = e["data"]
            elif e["source"] == "terrainheight_record":
                reading["ground"] = e["data"]
            elif e["source"] == "colliders_read":
                reading["colliders"] = e["data"]
        found.append(reading)
    moves, exploded = moves_by_load(log), explosions_by_load(log)
    for r in found:
        r["moved by KSP"] = moves[r["load"] - 1] if r["load"] - 1 < len(moves) else None
        r["exploded"] = exploded[r["load"] - 1] if r["load"] - 1 < len(exploded) else []
    return found, len(moves)


def value(record, key):
    return None if record is None else record.get(key)


def spread(values):
    values = [v for v in values if v is not None]
    return max(values) - min(values) if values else None


def by_load(found, cell):
    """{load: {craft: cell of its reading}}."""
    rows = {}
    for r in found:
        rows.setdefault(r["load"], {})[r["craft"]] = cell(r)
    return rows


def step_of(cells):
    """The runway minus the ground, from {craft: value}; None when one is missing."""
    ground, runway = cells.get(CRAFTS[0]), cells.get(CRAFTS[1])
    return None if ground is None or runway is None else runway - ground


def heights_table(found, key, record, label, first_apart):
    """The table of one height by load: the craft on the ground, the craft on the runway, the step between them; then
    the spread of each over every load, and, with first_apart, over the loads from the second on. A reading of a craft
    replaced (a part of it exploded) is shown, marked, and left out of the spreads: it reads another craft."""
    shown = by_load(found, lambda r: value(r[record], key))
    rows_by_load = by_load(found, lambda r: None if r["replaced"] else value(r[record], key))
    replaced = by_load(found, lambda r: r["replaced"])
    loads = sorted(rows_by_load)
    rows = []
    for n in loads:
        cells = [mm(shown[n].get(c)) + (" *(exploded)*" if replaced[n].get(c) else "") for c in CRAFTS]
        step = mm3(step_of(shown[n])) + (" *(left out)*" if any(replaced[n].values()) else "")
        rows.append([n] + cells + [step])

    def spreads(chosen):
        columns = [[rows_by_load[n].get(c) for n in chosen] for c in CRAFTS]
        steps = [step_of(rows_by_load[n]) for n in chosen]
        return ["**%s mm**" % ("none" if s is None else "%.3f" % s) for s in
                (spread(columns[0]), spread(columns[1]), spread(steps))]

    rows.append(["**lowest to highest**"] + spreads(loads))
    if first_apart:
        rows.append(["**the same, from load 2**"] + spreads(loads[1:]))
    series = found[0]["series"] if found else "kerbin"
    _, ground, runway = LOADING.get(series, (series, CRAFTS[0], CRAFTS[1]))
    return ksptest.table(["load", "%s, %s" % (label, ground), "%s, %s" % (label, runway), "**step**"], rows)


def collider_names(listing):
    """The colliders of the statics a reading of KSP Diag - Colliders lists, those of the ground left out: {name: on}."""
    names = {}
    for c in (listing or {}).get("colliders", []):
        if "groundLevel" not in c:
            names[c["name"]] = c.get("on")
    return names


# What this mod writes in KSP.log: the statics fix once when installed, at the Info level.
STATICS_INSTALLED = r"\[NMW/Statics\] Statics fix installed"
# The assemblies of the mods the installs of Kerbal Konstructs add, as KSP.log names them.
KK_VERSIONS = ["KerbalKonstructs", "CustomPreLaunchChecks", "KSPDiagColliders"]


def extract_loads(raw, log, versions=()):
    """Prints the Markdown of the loads of a save, from the raw log of play_loads and the KSP.log of its session.
    First the tables the page shows: Settled by load, for both craft and the step between them, with their spread;
    the spread of On rails; Moved by load; the ground under each craft by load (Ground under craft, the collision
    surface the ray of KSP Diag - Terrain Height meets), with the step and their spread, and the spread of the height
    KSP computes there; on the Mun, the spreads again from the second load on, and the colliders of the statics KSP
    Diag - Colliders lists at some loads only. Then a section the page does not show, for validate.py: what KSP.log
    says, the versions of versions, and every reading."""
    found, inits = readings(raw, log)
    first_apart = any(r["series"] == "mun" for r in found)
    series = found[0]["series"] if found else "kerbin"
    body, ground, runway = LOADING.get(series, (series, CRAFTS[0], CRAFTS[1]))

    print("## Settled (mm)")
    print()
    print(heights_table(found, "SettledMm", "landed", "*Settled*", first_apart))
    print()
    print("## On rails")
    print()
    rows = []
    for craft, name in zip(CRAFTS, (ground, runway)):
        rails = [value(r["landed"], "OnRailsMm") for r in found if r["craft"] == craft and not r["replaced"]]
        known = [v for v in rails if v is not None]
        step = float_step_mm(known[0]) if known else None
        rows.append([name, mm(known[0]) if known else "none", "%.3g mm" % step if step else "none",
                     "%.3f mm" % spread(known) if known else "none"])
    print(ksptest.table(["craft", "*On rails*, first load", "float step there", "spread of *On rails*"], rows))
    print()
    print("## Moved (mm)")
    print()
    moved = by_load(found, lambda r: mm3(value(r["landed"], "MovedMm")) + (" *(exploded)*" if r["replaced"] else ""))
    print(ksptest.table(["load", ground, runway],
                        [[n, moved[n].get(CRAFTS[0], "none"), moved[n].get(CRAFTS[1], "none")] for n in sorted(moved)]))
    print()
    print("## Ground under craft (mm)")
    print()
    print(heights_table(found, "CollisionSurfaceMm", "ground", "*Ground under craft*", first_apart))
    print()
    computed = [spread([value(r["ground"], "ComputedTerrainMm") for r in found if r["craft"] == c]) for c in CRAFTS]
    print(ksptest.table(["the height KSP computes", ground, runway],
                        [["lowest to highest"] + ["%s mm" % ("none" if s is None else "%.3f" % s) for s in computed]]))
    print()
    listed = [r for r in found if r["colliders"] is not None]
    if listed:
        print("## Colliders of the statics")
        print()
        # The colliders on at every reading of the same craft: the list covers a radius around the craft flown.
        everywhere = {c: set.intersection(*[set(n for n, on in collider_names(r["colliders"]).items() if on)
                                            for r in listed if r["craft"] == c] or [set()]) for c in CRAFTS}
        rows = []
        for r in listed:
            names = collider_names(r["colliders"])
            apart = sorted("%s%s" % (n, "" if on else " (off)") for n, on in names.items()
                           if n not in everywhere[r["craft"]])
            rows.append([r["load"], runway if r["craft"] == CRAFTS[1] else ground,
                         sum(1 for on in names.values() if on), ", ".join(apart) or "—"])
        print(ksptest.table(["load", "craft flown", "colliders on", "not on at every reading"], rows))
        print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [
        ["Statics installed", len(ksptest.log_lines(log, STATICS_INSTALLED))],
        ["initializing flight mode", inits],
        ["Moving Vessel", len(ksptest.log_lines(log, r"ground contact! - error\. Moving Vessel"))],
        ["Exploded", len(ksptest.log_lines(log, r"\) Exploded!!"))]]))
    if versions:
        print()
        print("### Versions")
        print()
        print(ksptest.table(["assembly", "version"], [[name, version or "not loaded"] for name, version
                                                      in ksptest.log_versions(log, versions).items()]))
    print()
    print("### Readings")
    print()
    print(ksptest.table(["series", "load", "craft", "situation", "rest (s)", "colliders read", "replaced",
                         "exploded at that load", "moved by KSP"],
                        [[r["series"], r["load"], r["craft"], r["situation"] or "none",
                          "none" if r["rest"] is None else r["rest"], "yes" if r["colliders"] is not None else "no",
                          "yes" if r["replaced"] else "no", ", ".join(r["exploded"]) or "—",
                          r["moved by KSP"] or "—"] for r in found]))


# --- Driving along the runway ------------------------------------------------------------------------------------

# The radius of Kerbin, to turn the positions of the rover into metres between them.
KERBIN_RADIUS_M = 600000.0
# The runway of the KSC runs east from where a craft is launched onto it.
RUNWAY_HEADING = 90.0


def play_shifts(options, craft):
    """Plays the driving protocol: launches craft (a .craft of Ships/VAB) onto the runway of the KSC, turns on Infinite
    Electricity, brakes it, and never changes scene again. Then, for each shift of the floating origin (--shifts): line 1, it
    drives east along the deck until the rover is --before metres from the origin, the last 20 m at a walking pace,
    waits for the digits of KSP Diag - Terrain Height to stop moving, and records in both instruments, KSP Diag -
    Terrain Height and KSP Diag - Floating Origin; line 2, it creeps on until the origin shifts, drives back to the spot
    of line 1 (within --tolerance metres), waits for the digits, and records again. One section per line, "shift <n>
    line <k>", with the position and the situation of the rover. It never saves the game."""

    def record(shift, line):
        ksptest.section("shift %d line %d" % (shift, line))
        ksptest.entry("digits", {"terrainheight": wait_for_digits("terrainheight")})
        ksptest.read("terrainheight_record")
        ksptest.read("floatingorigin_record")
        vessel = ksptest.call("get_state")["vessel"]
        position = {"latitude": vessel["latitude"], "longitude": vessel["longitude"]}
        ksptest.entry("position", dict(position, situation=vessel.get("situation")))
        return position

    ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.section("launch")
    # From the space centre, whatever the scene: a craft is launched from there.
    ksptest.call("open_game", folder=folder)
    ksptest.read("launch_vessel", craft="VAB/" + os.path.basename(craft), site="Runway")
    ksptest.read("set_cheats", infinite_electricity=True)
    ksptest.hide_diag_windows()
    # The rover is launched with its brakes off, and rolls: a metre east, then the brakes, until it lies still.
    ksptest.read("drive", heading=RUNWAY_HEADING, speed=1, distance=1)
    others = [v["name"] for v in ksptest.call("list_vessels") if v["loaded"] and not v["active"]]
    if others:
        raise SystemExit("other craft within reach, which keep the origin from moving: %s" % ", ".join(others))
    ksptest.read("get_floating_origin")
    for instrument in ("terrainheight", "floatingorigin"):
        ksptest.call(instrument + "_clear")

    for shift in range(1, options.shifts + 1):
        # Line 1: east along the deck until the origin, behind the rover, is --before metres away. The last 20 m at a
        # walking pace: the rover does not stop within a metre from 15 m/s.
        distance = ksptest.call("get_floating_origin")["distance"]
        if distance < options.before - 20:
            ksptest.call("drive", heading=RUNWAY_HEADING, speed=15, distance=options.before - 20 - distance)
        distance = ksptest.call("get_floating_origin")["distance"]
        if distance < options.before:
            ksptest.call("drive", heading=RUNWAY_HEADING, speed=1, distance=options.before - distance)
        spot = record(shift, 1)

        # Line 2: on until the origin shifts, then back onto the spot of line 1.
        ksptest.section("shift %d drive" % shift)
        moved = ksptest.read("drive", heading=RUNWAY_HEADING, speed=1, distance=50, until_shift=True)
        if moved.get("stoppedBecause") != "shift":
            raise SystemExit("the origin of the world did not shift")
        ksptest.read("drive_to", latitude=spot["latitude"], longitude=spot["longitude"], speed=1,
                     tolerance=options.tolerance)
        record(shift, 2)
    ksptest.finish(options)


def shift_lines(raw):
    """The lines of the driving protocol in order: dicts with shift, line, the two records (ground, origin), the
    position and situation of the rover, and the seconds the digits took to stop moving."""
    found = []
    for title, entries in ksptest.parse_log(raw):
        match = re.match(r"^shift (\d+) line (\d+)$", title or "")
        if not match:
            continue
        line = {"shift": int(match.group(1)), "line": int(match.group(2)), "ground": None, "origin": None,
                "position": None, "digits": None}
        for e in entries:
            if e["source"] == "terrainheight_record":
                line["ground"] = e["data"]
            elif e["source"] == "floatingorigin_record":
                line["origin"] = e["data"]
            elif e["source"] == "position":
                line["position"] = e["data"]
            elif e["source"] == "digits":
                line["digits"] = e["data"].get("terrainheight")
        found.append(line)
    return found


def metres_between(a, b, radius=KERBIN_RADIUS_M):
    """The distance between two positions on the ground, in metres: short enough for a flat map."""
    if a is None or b is None:
        return None
    north = math.radians(b["latitude"] - a["latitude"]) * radius
    east = math.radians(b["longitude"] - a["longitude"]) * radius * math.cos(math.radians(a["latitude"]))
    return math.hypot(north, east)


def extract_shifts(raw, log):
    """Prints the Markdown of the shifts of play_shifts, from its raw log and the KSP.log of its session. First the
    tables the page shows: across each shift of the floating origin, on the same spot of the deck, how much the deck
    under the rover moved (the collision surface a ray hits), how much the height KSP computes for the ground there
    changed, and Difference (the first minus the second); then the figures over the series, against the step of a float
    there. Then a section the page does not show, for the non-regression tests only: what KSP.log says of this mod,
    and each line of the protocol as Diag FloatingOrigin read it."""
    found = shift_lines(raw)
    shifts = sorted({l["shift"] for l in found})

    def at(shift, line):
        return next((l for l in found if l["shift"] == shift and l["line"] == line), None)

    def collision(l):
        return value(l and l["ground"], "CollisionSurfaceMm")

    def computed(l):
        return value(l and l["ground"], "ComputedTerrainMm")

    def difference(l):
        a, b = collision(l), computed(l)
        return None if a is None or b is None else a - b

    def origin(l, key):
        return value(l and l["origin"], key)

    def across(read, s):
        """How much a reading changed across shift s, from line 1 to line 2, on the same spot."""
        before, after = read(at(s, 1)), read(at(s, 2))
        return None if before is None or after is None else after - before

    def apart(s):
        a, b = at(s, 1), at(s, 2)
        return metres_between(a and a["position"], b and b["position"])

    def most(read):
        values = [abs(across(read, s)) for s in shifts if across(read, s) is not None]
        return max(values) if values else None

    print("## Across each shift (mm)")
    print()
    print(ksptest.table(["shift", "the deck", "the height KSP computes", "*Difference*"],
                        [[s, "**%s**" % mm3(across(collision, s)), mm3(across(computed, s)),
                          mm3(across(difference, s))] for s in shifts]))
    print()

    print("## Over the series")
    print()
    decks = [abs(across(collision, s)) for s in shifts if across(collision, s) is not None]
    heights = [collision(l) for l in found if collision(l) is not None]
    distance = KERBIN_RADIUS_M * 1000.0 + heights[0] if heights else None
    gaps = [apart(s) for s in shifts if apart(s) is not None]

    def length(v):
        return "none" if v is None else "%.3f mm" % v

    print(ksptest.table(["what", "value"], [
        ["distance to the centre", "%s km" % format(distance / 1e6, ",.1f") if distance else "none"],
        ["float step there", "%.3g mm" % float_step_mm(distance) if distance else "none"],
        ["the deck, across a shift, at most", length(max(decks) if decks else None)],
        ["the deck, across a shift, at least", length(min(decks) if decks else None)],
        ["the height KSP computes, across a shift, at most", length(most(computed))],
        ["line 2 from the spot of line 1, at most", "%.3f m" % max(gaps) if gaps else "none"]]))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [
        ["Statics installed", len(ksptest.log_lines(log, STATICS_INSTALLED))],
        ["Exploded", len(ksptest.log_lines(log, r"\) Exploded!!"))]]))
    print()
    print("### Lines")
    print()
    print(ksptest.table(["shift", "line", "situation", "*Difference* (mm)", "origin distance (m)", "shifts",
                         "last shift (m)", "from line 1 (m)", "digits (s)"], [
        [l["shift"], l["line"], (l["position"] or {}).get("situation") or "none", mm3(difference(l)),
         "none" if origin(l, "OriginDistance") is None else "%.1f" % origin(l, "OriginDistance"),
         "none" if origin(l, "Shifts") is None else origin(l, "Shifts"),
         "none" if origin(l, "LastShift") is None else "%.1f" % origin(l, "LastShift"),
         "%.3f" % apart(l["shift"]) if l["line"] == 2 and apart(l["shift"]) is not None else "—",
         "none" if l["digits"] is None else l["digits"]] for l in found]))


# --- The runway fix of Real Solar System -------------------------------------------------------------------------

EARTH_RADIUS_M = 6371000.0
# The runway at Cape Canaveral runs east along this latitude from its 09 end, where a craft launched onto it appears.
# Read with KSP Diag - Colliders under Real Solar System 20.1.3: with the rover's centre at EDGE_LONGITUDE, its wheels
# stand on both End09, the end of the runway, and Section4, its fourth section.
RSS_RUNWAY_LATITUDE = 28.612855
RSS_EDGE_LONGITUDE = -80.615353
# Where the rover reads the deck, in metres east of the edge: before it, all its wheels on End09; past it, all on
# Section4. The rover is about 4 m long.
BEFORE_EDGE_M, PAST_EDGE_M = -8.0, 10.0
# The save the run makes once the rover stands before the edge, and loads again.
RUNWAY_FIX_SAVE = "statics-the-runway-fix-before-the-edge"
# The collider of the whole runway, which Real Solar System's runway fix leaves alone to hold a craft; it turns off
# those of the sections.
WHOLE_RUNWAY = "runway_collider"


def longitude_past_edge(metres):
    """The longitude of the point of the runway at Cape Canaveral <metres> east of the edge between End09 and
    Section4."""
    return RSS_EDGE_LONGITUDE + math.degrees(metres / (EARTH_RADIUS_M * math.cos(math.radians(RSS_RUNWAY_LATITUDE))))


def rest_or_note():
    """Waits until the rover lies still, two minutes at most. Without this mod, on the runway as released, the rover
    may still creep by a few millimetres a second after two minutes: the protocol goes on all the same, as a player
    would, and the raw log says it was not at rest (the entry "rest" with "timeout")."""
    try:
        ksptest.wait_for_rest(speed=0.005, least=5, most=120)
    except RuntimeError as e:
        ksptest.note("not at rest: %s" % e)


def play_runway_fix(options, craft):
    """Plays the protocol of the runway fix of Real Solar System: launches craft (a .craft of Ships/VAB) onto the
    runway at Cape Canaveral, turns on Infinite Electricity, brakes it, drives it to 8 m before the edge between End09
    and Section4, and saves the game there (RUNWAY_FIX_SAVE). Then, for each load (--loads): loads that save, waits
    until the rover lies still, records the deck under it and reads the colliders of the runway ("load <n> before"),
    drives 18 m east across the edge, and records again ("load <n> past"); a rover still moving after two minutes is
    read all the same, the raw log saying so. Then, from the last load, the moves of the
    world, as play_shifts plays them (--shifts): east along the deck to --before metres from the origin, line 1; on
    until the origin moves, back onto the spot, line 2. With Real Solar System's runway fix running, the origin does
    not move on the runway: the rover then creeps 50 m on, comes back and records line 2 all the same, and the next
    line 1 lies 500 m further from the origin. It never saves the game but once."""
    radius = EARTH_RADIUS_M

    def wait_and_record(colliders=False):
        ksptest.entry("digits", {"terrainheight": wait_for_digits("terrainheight")})
        ksptest.read("terrainheight_record")
        ksptest.read("floatingorigin_record")
        if colliders:
            ksptest.read("colliders_read")
        vessel = ksptest.call("get_state")["vessel"]
        position = {"latitude": vessel["latitude"], "longitude": vessel["longitude"]}
        ksptest.entry("position", dict(position, situation=vessel.get("situation")))
        return position

    ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.section("launch")
    ksptest.call("open_game", folder=folder)
    ksptest.read("launch_vessel", craft="VAB/" + os.path.basename(craft), site="Runway")
    ksptest.read("set_cheats", infinite_electricity=True)
    ksptest.hide_diag_windows()
    # The rover is launched with its brakes off, and rolls: a metre east, then the brakes, until it lies still.
    ksptest.read("drive", heading=RUNWAY_HEADING, speed=1, distance=1)
    others = [v["name"] for v in ksptest.call("list_vessels") if v["loaded"] and not v["active"]]
    if others:
        raise SystemExit("other craft within reach, which keep the origin from moving: %s" % ", ".join(others))
    ksptest.read("drive_to", latitude=RSS_RUNWAY_LATITUDE, longitude=longitude_past_edge(BEFORE_EDGE_M), speed=2)
    rest_or_note()
    ksptest.save_game(folder, RUNWAY_FIX_SAVE)

    for load in range(1, options.loads + 1):
        ksptest.section("load %d before" % load)
        ksptest.read("load_save", folder=folder, save=RUNWAY_FIX_SAVE)
        for instrument in ("terrainheight", "floatingorigin"):
            ksptest.call(instrument + "_clear")
        ksptest.hide_diag_windows()
        rest_or_note()
        wait_and_record(colliders=True)
        ksptest.section("load %d past" % load)
        ksptest.read("drive", heading=RUNWAY_HEADING, speed=2, distance=PAST_EDGE_M - BEFORE_EDGE_M)
        wait_and_record()

    missed = 0
    for shift in range(1, options.shifts + 1):
        target = options.before + SHIFT_M * missed
        distance = ksptest.call("get_floating_origin")["distance"]
        if distance < target - 20:
            ksptest.call("drive", heading=RUNWAY_HEADING, speed=15, distance=target - 20 - distance)
        distance = ksptest.call("get_floating_origin")["distance"]
        if distance < target:
            ksptest.call("drive", heading=RUNWAY_HEADING, speed=1, distance=target - distance)
        ksptest.section("shift %d line 1" % shift)
        spot = wait_and_record()
        ksptest.section("shift %d drive" % shift)
        moved = ksptest.read("drive", heading=RUNWAY_HEADING, speed=1, distance=50, until_shift=True)
        if moved.get("stoppedBecause") != "shift":
            missed += 1
        ksptest.read("drive_to", latitude=spot["latitude"], longitude=spot["longitude"], speed=1,
                     tolerance=options.tolerance)
        ksptest.section("shift %d line 2" % shift)
        wait_and_record()
    ksptest.finish(options)


# KSP moves the floating origin back onto the craft flown once it is 500 m away (FloatingOrigin.threshold).
SHIFT_M = 500.0
RSS_RUNWAY_FIX_OFF = r"\[NMW/RealSolarSystemCompat\] Real Solar System: its runway fix turned off"
RSS_VERSIONS = ["RealSolarSystem", "Kopernicus", "ModularFlightIntegrator", "KSPTextureLoader", "KSPDiagColliders"]


def runway_lines(raw):
    """The lines of the protocol of the runway fix, in order: dicts with section (the title), the two records (ground,
    origin), the colliders read, the position and situation of the rover, the seconds the digits took to stop moving,
    and the stoppedBecause of the drive of the section before (shifts)."""
    found, stopped = [], {}
    for title, entries in ksptest.parse_log(raw):
        if title is None:
            continue
        match = re.match(r"^shift (\d+) drive$", title)
        if match:
            for e in entries:
                if e["source"] == "drive":
                    stopped[int(match.group(1))] = (e["data"] or {}).get("stoppedBecause")
            continue
        if not re.match(r"^(load \d+ (before|past)|shift \d+ line \d+)$", title):
            continue
        line = {"section": title, "ground": None, "origin": None, "colliders": None, "position": None,
                "digits": None, "rest": None}
        for e in entries:
            if e["source"] == "rest":
                line["rest"] = "not at rest" if e["data"].get("timeout") else e["data"].get("seconds")
            elif e["source"] == "terrainheight_record":
                line["ground"] = e["data"]
            elif e["source"] == "floatingorigin_record":
                line["origin"] = e["data"]
            elif e["source"] == "colliders_read":
                line["colliders"] = e["data"]
            elif e["source"] == "position":
                line["position"] = e["data"]
            elif e["source"] == "digits":
                line["digits"] = e["data"].get("terrainheight")
        found.append(line)
    return found, stopped


def runway_colliders(listing):
    """The colliders of the runway in a listing of KSP Diag - Colliders: {name: on}, the whole runway's and those of
    its sections and ends, by the name of the object that holds each (Section4/Section4_Mesh → Section4_Mesh)."""
    names = {}
    for c in (listing or {}).get("colliders", []):
        name = (c.get("name") or "").rsplit("/", 1)[-1]
        if name == WHOLE_RUNWAY or re.match(r"^(Section|End)\w*_Mesh$", name):
            names[name] = bool(c.get("on"))
    return names


def extract_runway_fix(raw, log):
    """Prints the Markdown of the protocol of the runway fix, from the raw log of play_runway_fix and the KSP.log of
    its session. First the tables the page shows: by load, the deck before the edge and past it (Difference, in
    millimetres), the step between them, and the colliders of the runway that were on; the spread over the loads;
    then, across each move of the world, how much the deck under the rover moved, and whether the world moved. Then a
    section the page does not show, for the non-regression tests only: what KSP.log says of this mod and of Real Solar
    System, the versions, and each line of the protocol."""
    found, stopped = runway_lines(raw)

    def collision(l):
        return value(l and l["ground"], "CollisionSurfaceMm")

    def computed(l):
        return value(l and l["ground"], "ComputedTerrainMm")

    def difference(l):
        a, b = collision(l), computed(l)
        return None if a is None or b is None else a - b

    def origin(l, key):
        return value(l and l["origin"], key)

    def at(title):
        return next((l for l in found if l["section"] == title), None)

    loads = sorted({int(l["section"].split()[1]) for l in found if l["section"].startswith("load ")})
    shifts = sorted({int(l["section"].split()[1]) for l in found if l["section"].startswith("shift ")})

    print("## The deck at each load (mm)")
    print()
    rows, befores, pasts, steps = [], [], [], []
    for n in loads:
        before, past = at("load %d before" % n), at("load %d past" % n)
        b, p = difference(before), difference(past)
        step = None if b is None or p is None else p - b
        befores += [b] if b is not None else []
        pasts += [p] if p is not None else []
        steps += [step] if step is not None else []
        names = runway_colliders(before and before["colliders"])
        on = sorted(n2 for n2, o in names.items() if o)
        rows.append([n, mm3(b), mm3(p), mm3(step), ", ".join(on) or "none"])
    print(ksptest.table(["load", "8 m before the edge", "10 m past it", "the step, past − before",
                         "colliders of the runway on"], rows))
    print()

    print("## Over the loads (mm)")
    print()
    print(ksptest.table(["what", "lowest", "highest", "spread"], [
        [w, mm3(min(v)) if v else "none", mm3(max(v)) if v else "none", mm(spread(v)) if v else "none"]
        for w, v in (("8 m before the edge", befores), ("10 m past it", pasts), ("the step", steps))]))
    print()

    print("## Across each move of the world (mm)")
    print()
    rows = []
    for n in shifts:
        a, b = at("shift %d line 1" % n), at("shift %d line 2" % n)
        moved = stopped.get(n) == "shift"
        deck = None if collision(a) is None or collision(b) is None else collision(b) - collision(a)
        rows.append([n, "yes" if moved else "no", "**%s**" % mm3(deck),
                     "none" if origin(a, "OriginDistance") is None else "%.1f m" % origin(a, "OriginDistance")])
    print(ksptest.table(["move", "the world moved", "the deck", "line 1 from the origin"], rows))
    print()

    heights = [collision(l) for l in found if collision(l) is not None]
    distance = EARTH_RADIUS_M * 1000.0 + heights[0] if heights else None
    print(ksptest.table(["what", "value"], [
        ["distance to the centre", "%s km" % format(distance / 1e6, ",.1f") if distance else "none"],
        ["float step there", "%.3g mm" % float_step_mm(distance) if distance else "none"]]))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [
        ["Statics installed", len(ksptest.log_lines(log, STATICS_INSTALLED))],
        ["runway fix turned off", len(ksptest.log_lines(log, RSS_RUNWAY_FIX_OFF))],
        ["Exploded", len(ksptest.log_lines(log, r"\) Exploded!!"))]]))
    print()
    print("### Versions")
    print()
    print(ksptest.table(["assembly", "version"], [[name, version or "not loaded"] for name, version
                                                  in ksptest.log_versions(log, RSS_VERSIONS).items()]))
    print()
    print("### Lines")
    print()
    edge = {"latitude": RSS_RUNWAY_LATITUDE, "longitude": RSS_EDGE_LONGITUDE}

    def east_of_edge(l):
        p = l["position"]
        if p is None:
            return None
        d = metres_between(edge, dict(p, latitude=RSS_RUNWAY_LATITUDE), EARTH_RADIUS_M)
        return d if p["longitude"] >= RSS_EDGE_LONGITUDE else -d

    def spot_gap(l):
        match = re.match(r"^shift (\d+) line 2$", l["section"])
        if not match:
            return "—"
        a = at("shift %s line 1" % match.group(1))
        d = metres_between(a and a["position"], l["position"], EARTH_RADIUS_M)
        return "none" if d is None else "%.3f" % d

    print(ksptest.table(["section", "situation", "rest (s)", "*Difference* (mm)", "east of the edge (m)",
                         "origin distance (m)", "shifts", "from line 1 (m)", "colliders read", "digits (s)"], [
        [l["section"], (l["position"] or {}).get("situation") or "none", "—" if l["rest"] is None else l["rest"],
         mm3(difference(l)),
         "none" if east_of_edge(l) is None else "%.1f" % east_of_edge(l),
         "none" if origin(l, "OriginDistance") is None else "%.1f" % origin(l, "OriginDistance"),
         "none" if origin(l, "Shifts") is None else origin(l, "Shifts"), spot_gap(l),
         "yes" if l["colliders"] is not None else "no",
         "none" if l["digits"] is None else l["digits"]] for l in found]))


# --- A launch pad of Making History ------------------------------------------------------------------------------

LAUNCH_PAD_SITE = "Desert_Launch_Site"
# What KSP.log says when a launch pad of Making History lifts itself so that its legs are above the ground, as it sets
# itself on the ground at the first launch from it in a session.
PAD_LIFTED = r"\[PositionMobileLaunchPad\] Moving City (\S+) Up ([-\d.eE]+) so legs are above ground"
# The line the run writes into the KSP.log it keeps between two sessions.
SESSION_MARK = "===== KSP session %d ====="


def play_launch_pad(options, craft):
    """Plays the launch pad protocol: --sessions times, starts KSP from KSPDIR, opens the game of the install at the
    space centre, sets the time (--ut, then --step seconds later at each session), launches craft (a .craft of
    Ships/VAB) from the Desert Launch Site, waits three seconds and for the digits of KSP Diag - Terrain Height to stop
    moving, records the deck under the craft, recovers the craft (so that the game holds no craft at the next session)
    and quits KSP. One section per session, "session <n>". The KSP.log of every session is kept, one after the other,
    each after the line SESSION_MARK, in the file --log names: the launch pad sets itself on the ground once in a
    session, and says so in it."""
    logs = []
    folder = GROUP.folder(options)

    def keep_log(ksp):
        with open(os.path.join(ksp, "KSP.log"), encoding="utf-8", errors="replace") as f:
            logs.append(f.read())

    def write_logs():
        if options.log and logs:
            import gzip
            opener = gzip.open if options.log.endswith(".gz") else open
            with opener(options.log, "wt", encoding="utf-8", newline="") as out:
                for n, text in enumerate(logs, 1):
                    out.write(SESSION_MARK % n + "\n")
                    out.write(text)

    ksp = None
    try:
        for session in range(1, options.sessions + 1):
            ksp = ksptest.begin(options)
            ksptest.section("session %d" % session)
            ksptest.call("open_game", folder=folder)
            ksptest.read("set_time", ut=options.ut + (session - 1) * options.step)
            ksptest.read("launch_vessel", craft="VAB/" + os.path.basename(craft), site=LAUNCH_PAD_SITE)
            ksptest.hide_diag_windows()
            ksptest.call("terrainheight_clear")
            ksptest.wait(3)
            ksptest.entry("digits", {"terrainheight": wait_for_digits("terrainheight")})
            ksptest.read("terrainheight_record")
            vessel = ksptest.call("get_state")["vessel"]
            ksptest.entry("vessel", {"name": vessel.get("name"), "situation": vessel.get("situation"),
                                     "latitude": vessel.get("latitude"), "longitude": vessel.get("longitude")})
            ksptest.read("recover_vessel")
            if session < options.sessions or not options.keep_running:
                ksptest.quit_ksp()
            keep_log(ksp)
    except BaseException:
        # The sessions played so far keep their log, the one that stopped included, KSP quit.
        ksptest._unfinished = None
        try:
            if ksptest.ksp_running() and not options.keep_running:
                ksptest.quit_ksp()
            if ksp and len(logs) < options.sessions:
                keep_log(ksp)
        finally:
            write_logs()
        raise
    # Every session ended, its log kept: nothing left for the exit to quit or copy.
    ksptest._unfinished = None
    write_logs()
    ksptest.section("end")


def session_logs(log):
    """The KSP.log of each session, from the file play_launch_pad wrote: {session: [lines]}."""
    import gzip
    opener = gzip.open if log.endswith(".gz") else open
    sessions, current = {}, None
    with opener(log, "rt", encoding="utf-8", errors="replace") as f:
        for line in f:
            match = re.match(r"^===== KSP session (\d+) =====$", line.strip())
            if match:
                current = int(match.group(1))
                sessions[current] = []
            elif current is not None:
                sessions[current].append(line)
    return sessions


def extract_launch_pad(raw, log):
    """Prints the Markdown of the launch pad protocol, from the raw log of play_launch_pad and the KSP.log of its
    sessions. First the tables the page shows: by launch, the deck under the craft (Difference, the collision surface
    minus the height KSP computes, in millimetres) and how far the launch pad lifted itself, as KSP.log says; then the
    spread over the launches. Then a section the page does not show, for the non-regression tests only: what each
    session's KSP.log says, and each launch as it was read."""
    found = []
    for title, entries in ksptest.parse_log(raw):
        match = re.match(r"^session (\d+)$", title or "")
        if not match:
            continue
        line = {"session": int(match.group(1)), "ground": None, "vessel": None, "digits": None}
        for e in entries:
            if e["source"] == "terrainheight_record":
                line["ground"] = e["data"]
            elif e["source"] == "vessel":
                line["vessel"] = e["data"]
            elif e["source"] == "digits":
                line["digits"] = e["data"].get("terrainheight")
        found.append(line)
    logs = session_logs(log)

    def difference(l):
        a, b = value(l["ground"], "CollisionSurfaceMm"), value(l["ground"], "ComputedTerrainMm")
        return None if a is None or b is None else a - b

    def lifted(session):
        ups = [m.group(2) for m in (re.search(PAD_LIFTED, x) for x in logs.get(session, []))
               if m and m.group(1) == LAUNCH_PAD_SITE]
        return ups

    print("## The deck, launch by launch (mm)")
    print()
    rows = []
    for l in found:
        ups = lifted(l["session"])
        rows.append([l["session"], mm3(difference(l)), ", ".join("%s m" % u for u in ups) or "—"])
    print(ksptest.table(["launch", "*Difference*", "the launch pad lifted itself"], rows))
    print()

    print("## Over the launches")
    print()
    values = [difference(l) for l in found if difference(l) is not None]
    computed = sorted({value(l["ground"], "ComputedTerrainMm") for l in found if l["ground"]})
    distance = KERBIN_RADIUS_M * 1000.0 + computed[0] if computed else None
    print(ksptest.table(["what", "value"], [
        ["*Difference*, lowest", mm3(min(values)) if values else "none"],
        ["*Difference*, highest", mm3(max(values)) if values else "none"],
        ["*Difference*, spread", "%.3f mm" % spread(values) if values else "none"],
        ["the height KSP computes", ", ".join("%s mm" % mm(c) for c in computed) or "none"],
        ["distance to the centre", "%s km" % format(distance / 1e6, ",.1f") if distance else "none"],
        ["float step there", "%.3g mm" % float_step_mm(distance) if distance else "none"],
        ["launches the launch pad lifted itself", sum(1 for l in found if lifted(l["session"]))]]))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["session", "Statics installed", "launch pad lifted", "Exploded"], [
        [n, sum(1 for x in lines if re.search(STATICS_INSTALLED, x)),
         sum(1 for x in lines if re.search(PAD_LIFTED, x)),
         sum(1 for x in lines if re.search(r"\) Exploded!!", x))] for n, lines in sorted(logs.items())]))
    print()
    print("### Launches")
    print()
    print(ksptest.table(["session", "craft", "situation", "*Difference* (mm)", "digits (s)"], [
        [l["session"], (l["vessel"] or {}).get("name") or "none", (l["vessel"] or {}).get("situation") or "none",
         mm3(difference(l)), "none" if l["digits"] is None else l["digits"]] for l in found]))


# --- Time warp, on the ground ------------------------------------------------------------------------------------

# The highest rate of time warp on rails, as an index into KSP's rates (100,000x).
HIGHEST_RATE = 7
# The local times at the KSC the protocol warps to, as fractions of its solar day, noon being half: the day and night
# switches of the KSC (DayNightGameObjectSwitch) turn its lights on before 0.25 and after 0.7, and read the time every
# ten seconds.
NIGHT, NOON = 0.9, 0.5
SWITCH_PERIOD_S = 10.0
# The readings of the protocol, by the title of their section in the raw log, in order, and as the page names them.
TIME_WARP_READINGS = [("launched", "launched onto the runway"), ("after the warp", "after the days at the highest rate"),
                      ("at night", "*Warp To* the night"), ("at noon", "*Warp To* noon")]
# Where the camera stands for the screenshots of the lights: 30 m behind the rover, looking east along the runway,
# aimed 12 degrees to its right, between the rover and the VAB, which lies 1 km away at a heading of 119 degrees.
LIGHTS_CAMERA = {"distance": 30.0, "heading": 95.0, "pitch": 5.0, "aim_heading": 12.0, "aim_pitch": 0.0}
LIGHTS_QUALITY = 85
# The folder of images of the page of the lights of the KSC, and the same seen from that page.
LIGHTS_IMAGES = os.path.join(AUTOMATION, "..", "..", "..", "..", "docs", "ground", "statics", "imgs", "non-regression",
                             "stock", "the-lights-of-the-ksc")
LIGHTS_FROM_THE_PAGE = "../../imgs/non-regression/stock/the-lights-of-the-ksc/"
# What KSP.log says when this mod takes the first static of a body out of its sphere, once a session at defaults: its
# lines for each static taken out or put back are written at logLevel = Debug only.
KERBIN_PLACED = r"\[NMW/Statics\] Kerbin: statics placed in double precision \(first one, 'KSC'"
STATICS_WARNING = r"\[WRN [^]]*\] \[NMW/Statics\]"
# What the Statics fix writes at logLevel = Debug (StaticsFix.TakeOut and PutBack) when it takes the KSC out of its
# sphere and puts it back under it; and what KSP-Util-MCPServer writes as the run quits KSP, the end of the flight.
KSC_OUT = r"\[NMW/Statics\] \[DEBUG\] Kerbin static 'KSC': out of its sphere"
KSC_BACK = r"\[NMW/Statics\] \[DEBUG\] Kerbin static 'KSC': back under its sphere"
QUITTING = r"\[KSPUtilMCPServer\] Quitting KSP, as asked"
WARPING_TO = r"Warping to UT:"
REAL_TIME = r"Real-time resumed\."


def play_time_warp(options, craft):
    """Plays the time warp protocol, on the ground: opens the game of the install at the space centre, sets the time
    (--ut, daylight at the KSC), launches craft (a .craft of Ships/VAB) onto the runway and puts its brakes on at once,
    as the B key does; reads it ("launched"). Warps on rails at the highest rate, as the . key does, for --days solar
    days of Kerbin, then back to normal time, as the , key does; reads it ("after the warp"). Warps to the night at the
    KSC, as Warp To does, waits for its lights to switch, reads it and shoots the lights ("at night"); the same to the
    next noon ("at noon").

    A reading: once the rover lies still (two minutes at most, read all the same after that, the raw log saying so)
    and the digits of KSP Diag - Terrain Height have stopped moving, it records the deck under the rover, then the
    time and the rover's situation (the entry "vessel"). A screenshot: the camera along the runway towards the VAB,
    the game's interface hidden, into the Screenshots folder of KSP, its name alone in the raw log."""
    def reading(shot=None):
        rest_or_note()
        ksptest.entry("digits", {"terrainheight": wait_for_digits("terrainheight")})
        ksptest.read("terrainheight_record")
        state = ksptest.call("get_state")
        vessel = state["vessel"]
        ksptest.entry("vessel", {"ut": state["ut"], "name": vessel.get("name"), "situation": vessel.get("situation"),
                                 "localTime": vessel.get("localTime"), "solarDay": vessel.get("solarDay"),
                                 "latitude": vessel.get("latitude"), "longitude": vessel.get("longitude")})
        if shot:
            ksptest.call("set_camera", **LIGHTS_CAMERA)
            ksptest.call("set_ui", visible=False)
            ksptest.wait(1)
            name = "time-warp-%s-%s.jpg" % (options.install, shot)
            # Only the name goes to the raw log: the folder is that of the KSP the run played in.
            ksptest.call("screenshot", path=os.path.join("Screenshots", name), quality=LIGHTS_QUALITY,
                         return_image=False)
            ksptest.entry("screenshot", {"kind": shot, "file": name})
            ksptest.call("set_ui", visible=True)
        return state

    ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.entry("protocol", {"install": options.install, "days": options.days, "ut": options.ut})
    ksptest.section("launched")
    ksptest.call("open_game", folder=folder)
    ksptest.read("set_time", ut=options.ut)
    ksptest.read("launch_vessel", craft="VAB/" + os.path.basename(craft), site="Runway")
    ksptest.read("set_controls", brakes=True)
    ksptest.hide_diag_windows()
    others = [v["name"] for v in ksptest.call("list_vessels") if v["loaded"] and not v["active"]]
    if others:
        raise SystemExit("other craft within reach: %s" % ", ".join(others))
    ksptest.call("terrainheight_clear")
    state = reading()

    ksptest.section("after the warp")
    start, day = state["ut"], state["vessel"]["solarDay"]
    ksptest.read("set_warp", rate_index=HIGHEST_RATE)
    while ksptest.call("get_state")["ut"] < start + options.days * day:
        time.sleep(0.1)
    ksptest.read("set_warp", rate_index=0)
    end = ksptest.call("get_state")["ut"]
    ksptest.entry("warped", {"from": start, "to": end, "days": (end - start) / day})
    reading()

    for title, target, shot in (("at night", NIGHT, "night"), ("at noon", NOON, "noon")):
        ksptest.section(title)
        vessel = ksptest.call("get_state")["vessel"]
        seconds = ((target - vessel["localTime"]) % 1.0) * vessel["solarDay"]
        ksptest.read("warp_to", seconds=seconds)
        ksptest.wait(SWITCH_PERIOD_S + 2)
        reading(shot)
    ksptest.finish(options)


def time_warp_lines(raw):
    """The readings of the time warp protocol, in order: dicts with section, ground (the record), vessel, digits, rest
    (seconds, or "not at rest"), screenshot (kind, file), rate (the rate set_warp reached, the highest), warped (from,
    to, days) and warp_to (the seconds asked, and the local time it stopped at)."""
    found = []
    for title, entries in ksptest.parse_log(raw):
        if title not in dict(TIME_WARP_READINGS):
            continue
        line = {"section": title, "ground": None, "vessel": None, "digits": None, "rest": None, "screenshot": None,
                "rate": None, "warped": None, "warp_to": None}
        for e in entries:
            data = e["data"] or {}
            if e["source"] == "terrainheight_record":
                line["ground"] = data
            elif e["source"] == "vessel":
                line["vessel"] = data
            elif e["source"] == "digits":
                line["digits"] = data.get("terrainheight")
            elif e["source"] == "rest":
                line["rest"] = "not at rest" if data.get("timeout") else data.get("seconds")
            elif e["source"] == "screenshot":
                line["screenshot"] = data
            elif e["source"] == "set_warp" and (e["args"] or {}).get("rate_index"):
                line["rate"] = data.get("rate")
            elif e["source"] == "warped":
                line["warped"] = data
            elif e["source"] == "warp_to":
                line["warp_to"] = {"seconds": (e["args"] or {}).get("seconds"),
                                   "localTime": (data.get("vessel") or {}).get("localTime")}
        found.append(line)
    return found


def extract_time_warp(raw, log, images=None):
    """Prints the Markdown of the time warp protocol, on the ground, from the raw log of play_time_warp and the KSP.log
    of its session. First the tables the page of time warp shows: the deck under the rover at each reading (Difference,
    the collision surface minus the height KSP computes, in millimetres) with the time, the spread over the readings,
    and the time warp itself; then the screenshots the page of the lights of the KSC shows, copied from images (the
    Screenshots folder of the KSP the run played in) into its folder of images when given. Then a section the pages do
    not show, for the non-regression tests only: what KSP.log says, and each reading as it was read."""
    found = time_warp_lines(raw)
    names = dict(TIME_WARP_READINGS)
    protocol = next((e["data"] for _, entries in ksptest.parse_log(raw) for e in entries
                     if e["source"] == "protocol"), {})
    install = protocol.get("install", "")

    def difference(l):
        a, b = value(l["ground"], "CollisionSurfaceMm"), value(l["ground"], "ComputedTerrainMm")
        return None if a is None or b is None else a - b

    def at(title):
        return next((l for l in found if l["section"] == title), {})

    print("## The deck under the rover (mm)")
    print()
    print(ksptest.table(["reading", "universal time", "local time at the KSC", "*Difference*"], [
        [names[l["section"]], "%s s" % format(l["vessel"]["ut"], ",.0f") if l["vessel"] else "none",
         "%.3f" % l["vessel"]["localTime"] if l["vessel"] else "none", mm3(difference(l))] for l in found]))
    print()

    print("## Over the readings")
    print()
    values = [difference(l) for l in found if difference(l) is not None]
    computed = sorted({value(l["ground"], "ComputedTerrainMm") for l in found if l["ground"]})
    distance = KERBIN_RADIUS_M * 1000.0 + computed[0] if computed else None
    print(ksptest.table(["what", "value"], [
        ["*Difference*, lowest", mm3(min(values)) if values else "none"],
        ["*Difference*, highest", mm3(max(values)) if values else "none"],
        ["*Difference*, spread", "%.3f mm" % spread(values) if values else "none"],
        ["distance to the centre", "%s km" % format(distance / 1e6, ",.1f") if distance else "none"],
        ["float step there", "%.3g mm" % float_step_mm(distance) if distance else "none"]]))
    print()

    print("## The time warp")
    print()
    warp = at("after the warp")
    warped = warp.get("warped") or {}
    rows = [["the highest rate", "%s×" % format(warp["rate"], ",.0f") if warp.get("rate") else "none"],
            ["at that rate", "%.2f days of Kerbin, %s s" % (warped["days"], format(warped["to"] - warped["from"], ",.0f"))
             if warped else "none"]]
    for title, what in (("at night", "*Warp To* the night"), ("at noon", "*Warp To* noon")):
        l = at(title)
        to = l.get("warp_to") or {}
        rows.append([what, "%s s, to local time %.4f" % (format(to["seconds"], ",.0f"), to["localTime"])
                     if to.get("seconds") is not None and to.get("localTime") is not None else "none"])
    print(ksptest.table(["what", "value"], rows))
    print()

    print("## The lights of the KSC")
    print()
    shots = [l["screenshot"] for l in found if l["screenshot"]]
    if images:
        os.makedirs(LIGHTS_IMAGES, exist_ok=True)
        for s in shots:
            shutil.copy2(os.path.join(images, s["file"]), os.path.join(LIGHTS_IMAGES, s["file"]))
    fix = "without this fix" if install.endswith("stock") else "with this fix"
    lines = []
    for s in shots:
        what = {"night": "at night", "noon": "at noon"}.get(s["kind"], s["kind"])
        if os.path.isfile(os.path.join(LIGHTS_IMAGES, s["file"])):
            lines.append("![The KSC %s, from the runway, %s](%s%s)" % (what, fix, LIGHTS_FROM_THE_PAGE, s["file"]))
        else:
            lines.append("*%s: not in the folder of images of the page*" % s["file"])
    print("\n\n".join(lines) or "No screenshot.")
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    # The lines of the KSC, before and after the run quits KSP, in the order KSP wrote them.
    order = ksptest.log_lines(log, "|".join((KSC_OUT, KSC_BACK, QUITTING)))
    end = next((i for i, line in enumerate(order) if re.search(QUITTING, line)), len(order))
    # The errors and exceptions, and those KSP writes as it quits from the flight (its user interface torn down).
    faults = ksptest.log_lines(log, r"^\[(ERR|EXC) |" + QUITTING)
    quit_at = next((i for i, line in enumerate(faults) if re.search(QUITTING, line)), len(faults))
    faults = faults[:quit_at] + faults[quit_at + 1:]
    print(ksptest.table(["line", "count"], [
        ["Statics installed", len(ksptest.log_lines(log, STATICS_INSTALLED))],
        ["Kerbin: statics placed in double precision, first one 'KSC'", len(ksptest.log_lines(log, KERBIN_PLACED))],
        ["KSC out of its sphere (Debug)", sum(1 for line in order if re.search(KSC_OUT, line))],
        ["KSC back under its sphere (Debug), in flight", sum(1 for line in order[:end] if re.search(KSC_BACK, line))],
        ["KSC back under its sphere (Debug), as KSP quits", sum(1 for line in order[end:] if re.search(KSC_BACK, line))],
        ["the run quits KSP", sum(1 for line in order if re.search(QUITTING, line))],
        ["warnings of the Statics fix", len(ksptest.log_lines(log, STATICS_WARNING))],
        ["Warping to UT", len(ksptest.log_lines(log, WARPING_TO))],
        ["Real-time resumed", len(ksptest.log_lines(log, REAL_TIME))],
        ["Exploded", len(ksptest.log_lines(log, r"\) Exploded!!"))],
        ["errors, before the run quits KSP", sum(1 for line in faults[:quit_at] if line.startswith("[ERR "))],
        ["exceptions, before the run quits KSP", sum(1 for line in faults[:quit_at] if line.startswith("[EXC "))],
        ["errors and exceptions as KSP quits", len(faults[quit_at:])]]))
    print()
    print("### Readings")
    print()
    print(ksptest.table(["section", "situation", "rest (s)", "*Difference* (mm)", "local time", "digits (s)",
                         "screenshot"], [
        [l["section"], (l["vessel"] or {}).get("situation") or "none", "—" if l["rest"] is None else l["rest"],
         mm3(difference(l)), "%.4f" % l["vessel"]["localTime"] if l["vessel"] else "none",
         "none" if l["digits"] is None else l["digits"],
         l["screenshot"]["kind"] if l["screenshot"] else "—"] for l in found]))


# --- Time warp, in flight ----------------------------------------------------------------------------------------

# The radius of the Mun, for the orbit the rover is put on.
MUN_RADIUS_M = 200000.0
# How close to the craft flown this mod takes a static out of its sphere (StaticsFix.ReachRange: the largest unload
# range of a craft, 22.5 km, and 5 km for the extent of a static), and how far it lets it go before putting it back
# (PutBackRangeFactor, 1.1).
REACH_M = 27500.0
PUT_BACK_M = REACH_M * 1.1
# The rate of time warp on rails of the pass, as an index into KSP's rates (10x).
FLYOVER_RATE = 2
# The orbit of the pass, circular, its altitude above the Mun's radius: above the 8,300 m of its highest relief and
# the 250 m KSP asks for over it, it allows every rate on rails; where it starts, before the capsule, and how far past
# the capsule the time warp stops, both beyond PUT_BACK_M; the longest a pass may last, in seconds of real time.
FLYOVER_ALTITUDE_M = 9000.0
FLYOVER_LEAD_M = 60000.0
FLYOVER_AWAY_M = 40000.0
FLYOVER_TIMEOUT_S = 300.0
# The readings of the protocol, by the title of their section in the raw log, in order, and as the page names them.
IN_FLIGHT_READINGS = [("loaded", "the save loaded"), ("after the pass", "after the pass, *Switch To* the capsule")]
# What KSP.log says when the craft flown changes ("Switching To Vessel <name>"), and the lines of the Statics fix at
# logLevel = Debug for a static of the Mun.
SWITCHING_TO = r"\[FLIGHT GLOBALS\]: Switching To Vessel (.+?) -+\s*$"
MUN_STATIC = r"\[NMW/Statics\] \[DEBUG\] Mun static '([^']+)': (out of its sphere|back under its sphere)"


def play_time_warp_in_flight(options, craft, save=TIME_WARP_SAVE):
    """Plays the time warp protocol, in flight: opens the game of the install, loads save, the save of the capsule on
    the launch pad of the Mun, and reads it ("loaded"). Then ("the pass") the space centre, craft (a .craft of
    Ships/VAB) launched onto the runway of the KSC (not from the launchpad: KSP clears every launch pad before a
    launch, recovering whatever stands on one, the capsule on the launch pad of Kerbal Konstructs included), and put
    by Set Orbit on a circular orbit of the Mun, FLYOVER_ALTITUDE_M up, inclined by the capsule's latitude, its
    southernmost point over the capsule, FLYOVER_LEAD_M before it; time warp on rails at 10x, as the . key does, until the rover has passed the
    capsule and is FLYOVER_AWAY_M from it, then back to normal time, as the , key does. Then ("after the pass") Switch
    To the capsule, as from the map view, and reads it again.

    A reading: once the capsule lies still (two minutes at most, read all the same after that, the raw log saying so)
    and the digits of KSP Diag - Terrain Height have stopped moving, it records the launch pad under the capsule, then
    the time and the capsule's situation (the entry "vessel"). The pass: the distance from the rover to the capsule and
    the rate of time warp, read about seven times a second (the entry "pass")."""
    def reading():
        rest_or_note()
        ksptest.entry("digits", {"terrainheight": wait_for_digits("terrainheight")})
        ksptest.read("terrainheight_record")
        state = ksptest.call("get_state")
        vessel = state["vessel"]
        ksptest.entry("vessel", {"ut": state["ut"], "id": vessel.get("id"), "name": vessel.get("name"),
                                 "situation": vessel.get("situation"), "altitude": vessel.get("altitude"),
                                 "latitude": vessel.get("latitude"), "longitude": vessel.get("longitude")})
        return vessel

    def put_on_orbit(capsule):
        sma = MUN_RADIUS_M + FLYOVER_ALTITUDE_M
        inclination = abs(capsule["latitude"])
        # Where the northernmost point falls with the ascending node at 0; the southernmost one is opposite.
        north = ksptest.read("set_orbit", body="Mun", sma=sma, inclination=inclination, lan=0,
                             argument_of_periapsis=90, mean_anomaly=0)["vessel"]
        lan = (capsule["longitude"] - (north["longitude"] + 180.0) + 540.0) % 360.0 - 180.0
        ksptest.read("set_orbit", body="Mun", sma=sma, inclination=inclination, lan=lan, argument_of_periapsis=270,
                     mean_anomaly=-FLYOVER_LEAD_M / sma)

    ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.entry("protocol", {"install": options.install, "altitude": FLYOVER_ALTITUDE_M, "rate_index": FLYOVER_RATE,
                               "lead": FLYOVER_LEAD_M, "away": FLYOVER_AWAY_M})
    ksptest.section("loaded")
    ksptest.open_game(folder)
    ksptest.read("load_save", folder=folder, save=save)
    ksptest.call("terrainheight_clear")
    ksptest.hide_diag_windows()
    others = [v["name"] for v in ksptest.call("list_vessels") if v["loaded"] and not v["active"]]
    if others:
        raise SystemExit("other craft within reach: %s" % ", ".join(others))
    capsule = reading()

    ksptest.section("the pass")
    ksptest.call("go_to_scene", scene="SPACECENTER")
    ksptest.read("launch_vessel", craft="VAB/" + os.path.basename(craft), site="Runway")
    put_on_orbit(capsule)
    ksptest.read("set_warp", rate_index=FLYOVER_RATE)
    samples, closest, start = [], None, time.time()
    while time.time() - start < FLYOVER_TIMEOUT_S:
        distance = next(v["distance"] for v in ksptest.call("list_vessels") if v["id"] == capsule["id"])
        state = ksptest.call("get_state")
        samples.append([round(time.time() - start, 2), round(distance, 1), state["warpRate"]])
        if closest is None or distance < closest["distance"]:
            closest = {"distance": distance, "ut": state["ut"], "altitude": state["vessel"].get("altitude"),
                       "surfaceSpeed": state["vessel"].get("surfaceSpeed"), "warpRate": state["warpRate"]}
        if closest["distance"] < REACH_M and distance > FLYOVER_AWAY_M:
            break
        time.sleep(0.1)
    ksptest.read("set_warp", rate_index=0)
    ksptest.entry("pass", {"closest": closest, "samples": samples})
    if closest is None or closest["distance"] >= REACH_M:
        raise SystemExit("the rover never came within %.0f m of the capsule" % REACH_M)

    ksptest.section("after the pass")
    ksptest.read("switch_vessel", vessel=capsule["id"])
    ksptest.hide_diag_windows()
    reading()
    ksptest.finish(options)


def in_flight_lines(raw):
    """The readings of the time warp protocol in flight, in order: dicts with section, ground (the record), vessel,
    digits, rest (seconds, or "not at rest"); and the pass: closest (distance, ut, altitude, surfaceSpeed, warpRate of
    the rover there), samples ([seconds, distance, rate]) and rate (the rate set_warp reached)."""
    found, flown = [], {"closest": None, "samples": [], "rate": None}
    for title, entries in ksptest.parse_log(raw):
        line = {"section": title, "ground": None, "vessel": None, "digits": None, "rest": None}
        for e in entries:
            data = e["data"] or {}
            if e["source"] == "terrainheight_record":
                line["ground"] = data
            elif e["source"] == "vessel":
                line["vessel"] = data
            elif e["source"] == "digits":
                line["digits"] = data.get("terrainheight")
            elif e["source"] == "rest":
                line["rest"] = "not at rest" if data.get("timeout") else data.get("seconds")
            elif e["source"] == "set_warp" and (e["args"] or {}).get("rate_index"):
                flown["rate"] = data.get("rate")
            elif e["source"] == "pass":
                flown["closest"], flown["samples"] = data.get("closest"), data.get("samples") or []
        if title in dict(IN_FLIGHT_READINGS):
            found.append(line)
    return found, flown


def mun_static_phases(log, rover, capsule):
    """The lines of the Statics fix at Debug for the statics of the Mun, by phase of the run: before the rover is
    launched (KSP.log switching to it for the first time), the pass (up to switching to the capsule again), after it
    (up to the run quitting KSP), as KSP quits. {phase: [(static, "out" or "back")]}, in the order KSP wrote them."""
    phases = {"before": [], "pass": [], "after": [], "quitting": []}
    phase = "before"
    for line in ksptest.log_lines(log, "|".join((SWITCHING_TO, MUN_STATIC, QUITTING))):
        switched = re.search(SWITCHING_TO, line)
        if switched:
            name = switched.group(1).strip()
            if phase == "before" and name == rover:
                phase = "pass"
            elif phase == "pass" and name == capsule:
                phase = "after"
            continue
        if re.search(QUITTING, line):
            phase = "quitting"
            continue
        static = re.search(MUN_STATIC, line)
        phases[phase].append((static.group(1), "out" if static.group(2).startswith("out") else "back"))
    return phases


def fault_phases(log, rover):
    """The errors and exceptions of KSP.log, by phase: before the rover is launched, from then until the run quits
    KSP, as KSP quits. {phase: [line]}."""
    phases = {"before": [], "flight": [], "quitting": []}
    phase = "before"
    for line in ksptest.log_lines(log, r"^\[(ERR|EXC) |" + SWITCHING_TO + "|" + QUITTING):
        switched = re.search(SWITCHING_TO, line)
        if switched:
            if phase == "before" and switched.group(1).strip() == rover:
                phase = "flight"
            continue
        if re.search(QUITTING, line):
            phase = "quitting"
            continue
        phases[phase].append(line)
    return phases


def extract_time_warp_in_flight(raw, log, rover):
    """Prints the Markdown of the time warp protocol, in flight, from the raw log of play_time_warp_in_flight and the
    KSP.log of its session; rover is the name of the craft flown over the capsule. First the tables the page shows:
    the launch pad under the capsule at each reading (Difference, the collision surface minus the height KSP computes,
    in millimetres) and how far it moved between them; the pass. Then a section the page does not show, for the
    non-regression tests only: what KSP.log says, by phase of the run, the versions of the mods of Kerbal Konstructs,
    and each reading as it was read."""
    found, flown = in_flight_lines(raw)
    names = dict(IN_FLIGHT_READINGS)
    capsule = next((l["vessel"]["name"] for l in found if l["vessel"]), "")

    def difference(l):
        a, b = value(l["ground"], "CollisionSurfaceMm"), value(l["ground"], "ComputedTerrainMm")
        return None if a is None or b is None else a - b

    print("## The launch pad under the capsule (mm)")
    print()
    print(ksptest.table(["reading", "universal time", "*Difference*"], [
        [names[l["section"]], "%s s" % format(l["vessel"]["ut"], ",.0f") if l["vessel"] else "none",
         mm3(difference(l))] for l in found]))
    print()
    values = [difference(l) for l in found]
    moved = values[1] - values[0] if len(values) == 2 and None not in values else None
    computed = sorted({value(l["ground"], "ComputedTerrainMm") for l in found if l["ground"]})
    distance = MUN_RADIUS_M * 1000.0 + computed[0] if computed else None
    print(ksptest.table(["what", "value"], [
        ["*Difference*, after minus before", mm3(moved)],
        ["distance to the centre", "%s km" % format(distance / 1e6, ",.1f") if distance else "none"],
        ["float step there", "%.3g mm" % float_step_mm(distance) if distance else "none"]]))
    print()

    print("## The pass")
    print()
    closest = flown["closest"] or {}
    samples = flown["samples"]
    near = [s for s in samples if s[1] <= PUT_BACK_M]
    heights = [l["vessel"].get("altitude") for l in found if l["vessel"] and l["vessel"].get("altitude") is not None]
    print(ksptest.table(["what", "value"], [
        ["the rate", "%s×" % format(flown["rate"], ",.0f") if flown["rate"] else "none"],
        ["the rover's altitude at the closest", "%s m" % format(closest["altitude"], ",.0f")
         if closest.get("altitude") is not None else "none"],
        ["the capsule's altitude", "%s m" % format(heights[0], ",.0f") if heights else "none"],
        ["the rover's speed over the ground", "%s m/s" % format(closest["surfaceSpeed"], ",.0f")
         if closest.get("surfaceSpeed") is not None else "none"],
        ["the closest to the capsule", "%s m" % format(closest["distance"], ",.0f")
         if closest.get("distance") is not None else "none"],
        ["from the capsule as the time warp starts", "%s m" % format(samples[0][1], ",.0f") if samples else "none"],
        ["from the capsule as it stops", "%s m" % format(samples[-1][1], ",.0f") if samples else "none"],
        ["the time warp, in real time", "%.1f s" % samples[-1][0] if samples else "none"],
        ["within %s km of the capsule" % format(PUT_BACK_M / 1000.0, ".2f"),
         "%.1f s, %d readings" % (near[-1][0] - near[0][0], len(near)) if near else "none"],
        ["the lowest rate within %s km" % format(PUT_BACK_M / 1000.0, ".2f"),
         "%s×" % format(min(s[2] for s in near), ",.0f") if near else "none"]]))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    statics = mun_static_phases(log, rover, capsule)
    faults = fault_phases(log, rover)

    def sequence(phase):
        return ", ".join("%s %s" % (s, what) for s, what in statics[phase]) or "—"

    print(ksptest.table(["line", "count"], [
        ["Statics installed", len(ksptest.log_lines(log, STATICS_INSTALLED))],
        ["Mun: statics placed in double precision, first one",
         ", ".join(re.search(r"first one, '([^']+)'", l).group(1) for l in
                   ksptest.log_lines(log, r"\[NMW/Statics\] Mun: statics placed in double precision")) or "—"],
        ["statics of the Mun (Debug), before the rover", sequence("before")],
        ["statics of the Mun (Debug), the pass", sequence("pass")],
        ["statics of the Mun (Debug), after the pass", sequence("after")],
        ["statics of the Mun (Debug), as KSP quits", sequence("quitting")],
        ["the run quits KSP", len(ksptest.log_lines(log, QUITTING))],
        ["warnings of the Statics fix", len(ksptest.log_lines(log, STATICS_WARNING))],
        ["Exploded", len(ksptest.log_lines(log, r"\) Exploded!!"))],
        ["errors, before the rover", sum(1 for l in faults["before"] if l.startswith("[ERR "))],
        ["exceptions, before the rover", sum(1 for l in faults["before"] if l.startswith("[EXC "))],
        ["errors, from the rover until the run quits KSP", sum(1 for l in faults["flight"] if l.startswith("[ERR "))],
        ["exceptions, from the rover until the run quits KSP",
         sum(1 for l in faults["flight"] if l.startswith("[EXC "))],
        ["errors and exceptions as KSP quits", len(faults["quitting"])]]))
    print()
    print("### Errors before the rover")
    print()
    print(ksptest.table(["line"], [[re.sub(r"^\[(ERR|EXC) [\d:.]+\] ", r"[\1] ", l).replace("|", "\\|")]
                                   for l in faults["before"]]))
    print()
    print("### Versions")
    print()
    print(ksptest.table(["assembly", "version"], [[name, version or "not loaded"] for name, version
                                                  in ksptest.log_versions(log, KK_VERSIONS).items()]))
    print()
    print("### Readings")
    print()
    print(ksptest.table(["section", "craft", "situation", "rest (s)", "*Difference* (mm)", "digits (s)"], [
        [l["section"], (l["vessel"] or {}).get("name") or "none", (l["vessel"] or {}).get("situation") or "none",
         "—" if l["rest"] is None else l["rest"], mm3(difference(l)),
         "none" if l["digits"] is None else l["digits"]] for l in found]))


# --- BurstPQS: the campaigns -------------------------------------------------------------------------------------

def terrain_group():
    """The module of the group of the terrain (ground/terrain/automation/terrain.py), which reads what BurstPQS and
    this mod's Terrain fix write in KSP.log: the campaigns of the statics check the same."""
    path = os.path.normpath(os.path.join(AUTOMATION, "..", "..", "terrain", "automation"))
    if path not in sys.path:
        sys.path.append(path)
    import terrain
    return terrain


def campaigns_install(install):
    """The install of the page a campaign plays, whose claims its runs are checked against: burstpqs-kk-fix gives
    kk-fix."""
    return install[len("burstpqs-"):]


# The bodies whose terrain the extraction of a campaign reads in KSP.log.
CAMPAIGNS_BODIES = ["Kerbin", "Mun"]


def campaigns_bodies(page, install):
    """The bodies a campaign plays on, which BurstPQS must build: the Mun on the installs of Kerbal Konstructs (the
    loading of its runway, and the capsule of time warp, the rover launched from Kerbin), Kerbin everywhere else."""
    if not install.startswith("burstpqs-kk"):
        return ["Kerbin"]
    return ["Kerbin", "Mun"] if page == CAMPAIGNS_TIME_WARP else ["Mun"]


def extract_burstpqs(log, bodies):
    """Prints the tables of KSP.log a campaign of BurstPQS adds to the section the page does not show: what BurstPQS
    and this mod's Terrain fix say of the terrain of each body (terrain.burstpqs_log), the version of BurstPQS and of
    what it requires, and each error or exception before the run quits KSP, with whether this mod shows in its stack."""
    terrain = terrain_group()
    print()
    print("### BurstPQS: KSP.log")
    print()
    installed = len(ksptest.log_lines(log, terrain.TERRAIN_INSTALLED))
    print(ksptest.table(["line", "count"], [["Terrain installed", installed]] +
                        [[name, len(ksptest.log_lines(log, pattern))]
                         for name, pattern in terrain.burstpqs_log([(b, b) for b in bodies])]))
    print()
    print("### BurstPQS: versions")
    print()
    print(ksptest.table(["assembly", "version"], [[name, version or "not loaded"] for name, version
                                                  in ksptest.log_versions(log, terrain.BURSTPQS_VERSIONS).items()]))
    print()
    faults, quitting = faults_before_quitting(log)
    counted = {}
    for line, mine in faults:
        text = re.sub(r"^\[(ERR|EXC) [\d:.]+\] ", r"[\1] ", line)
        counted.setdefault(text, [0, False])
        counted[text][0] += 1
        counted[text][1] = counted[text][1] or mine
    print("### Errors and exceptions before the run quits KSP")
    print()
    print(ksptest.table(["line", "count", "this mod in its stack"],
                        [[t.replace("|", "\\|")[:200], n, "yes" if mine else "no"]
                         for t, (n, mine) in counted.items()] or [["none", 0, "no"]]))
    print()


def page_validation(page):
    """The validate.py of a page of this group, as a module: its validate(tables, install, checks)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("validate_" + page.replace("-", "_"),
                                                  os.path.join(AUTOMATION, page, "validate.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def validate_campaign(page, description):
    """The validation of a campaign of BurstPQS, from the Markdown of its extract.py alone: the claims of the page it
    plays the protocol of, on the install of that page (campaigns_install), then those of terrain.check_burstpqs on
    the tables extract_burstpqs added. One PASS or FAIL per claim, the exit code 0 when every claim passes."""
    import argparse
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("markdown", help="what extract.py wrote")
    parser.add_argument("--install", required=True, choices=sorted(SAVES[page], key=ksptest.install_order))
    options = parser.parse_args()
    with open(options.markdown, encoding="utf-8") as f:
        tables = ksptest.read_tables(f.read())
    checks = ksptest.Checks()
    page_validation(CAMPAIGNS_OF[page]).validate(tables, campaigns_install(options.install), checks,
                                                 **CAMPAIGNS_THRESHOLDS.get(page, {}))
    terrain_group().check_burstpqs(checks, {"KSP.log": tables.get("BurstPQS: KSP.log", [[]]),
                                            "Versions": tables.get("BurstPQS: versions", [[]])},
                                   campaigns_bodies(page, options.install), options.install.endswith("fix"))
    checks.exit()


# --- Destroyed buildings -----------------------------------------------------------------------------------------

# The career the page plays in: a new career at the Custom difficulty, the Research and Development at its last
# level and the nodes the craft need researched, every other facility at its first level. Its persistent.sfs is made
# from it by put_career_game, at _setup and again at each setup of the page: a run spends funds on the repairs of the
# VAB and leaves a quicksave behind.
CAREER_SAVE = non_regression("stock", DESTROYED_BUILDINGS, "career-with-the-parts.sfs.zip")
# The craft of the career game, by page, then by the folder of Ships they go into. Destroyed buildings: the fairing
# dropped onto the VAB and the rocket, built in the VAB, the rover in the SPH, which the page enters while the VAB is
# out of use. Facility levels: the same rocket and rover, its own copies, launched onto the launchpad and the runway.
# Scene changes: the same again, its own copies.
# Every page's craft go into the game, the copies of a craft over one another.
CAREER_CRAFTS = {DESTROYED_BUILDINGS: {"VAB": [non_regression("stock", DESTROYED_BUILDINGS, "VAB-Fairing.craft"),
                                               non_regression("stock", DESTROYED_BUILDINGS, "Diag3-Rocket.craft")],
                                       "SPH": [non_regression("stock", DESTROYED_BUILDINGS, "Diag3-Rover.craft")]},
                 FACILITY_LEVELS: {"VAB": [non_regression("stock", FACILITY_LEVELS, "Diag3-Rocket.craft")],
                                   "SPH": [non_regression("stock", FACILITY_LEVELS, "Diag3-Rover.craft")]},
                 SCENE_CHANGES: {"VAB": [non_regression("stock", SCENE_CHANGES, "Diag3-Rocket.craft")],
                                 "SPH": [non_regression("stock", SCENE_CHANGES, "Diag3-Rover.craft")]},
                 # The campaigns of BurstPQS, facility levels and scene changes: their copies, in the folder of the test.
                 CAMPAIGNS: {"VAB": [campaigns("Diag3-Rocket.craft")], "SPH": [campaigns("Diag3-Rover.craft")]}}


def put_career_game(ksp, folder=CAREER_GAME, again=False):
    """Creates the career game under saves/ of ksp, its persistent.sfs from CAREER_SAVE titled after the folder, and
    puts its craft into Ships/VAB and Ships/SPH. A game already there is kept, unless again: its persistent.sfs is
    then written anew, and its craft put again."""
    path = os.path.join(ksp, "saves", folder, "persistent.sfs")
    if os.path.exists(path) and not again:
        ksptest.say("game %s already there" % folder)
    else:
        text = ksptest.read_save(CAREER_SAVE).decode("utf-8")
        if not re.search(r"^\s*Mode = CAREER\s*$", text, re.M):
            raise SystemExit("%s is not a career save" % CAREER_SAVE)
        text = re.sub(r"^(\s*Title = ).*$", lambda m: m.group(1) + folder + " (CAREER)", text, count=1, flags=re.M)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        ksptest.say("game %s %s" % (folder, "written anew" if again else "created"))
    for page in CAREER_CRAFTS.values():
        for ships, crafts in page.items():
            target = os.path.join(ksp, "saves", folder, "Ships", ships)
            os.makedirs(target, exist_ok=True)
            for craft in crafts:
                shutil.copyfile(craft, os.path.join(target, os.path.basename(craft)))
                ksptest.say("craft %s put into %s/Ships/%s" % (os.path.basename(craft), folder, ships))


def setup_career_page(description, page):
    """The setup of a page played in the career game: setup_page_with_statics_debug (the mods of the install, the
    Statics fix at logLevel = Debug with this mod), then the persistent.sfs of the game written anew from CAREER_SAVE
    and its craft put again. Stops before anything when the game is not there: _setup/setup.py makes it."""
    if "--list-installs" not in sys.argv[1:]:
        import argparse
        parser = argparse.ArgumentParser(add_help=False)
        parser.add_argument("--install")
        parser.add_argument("--folder")
        known = parser.parse_known_args()[0]
        folder = known.folder or GAMES.get(known.install)
        if folder and not os.path.isfile(os.path.join(ksptest.ksp_folder(), "saves", folder, "persistent.sfs")):
            raise SystemExit("the game %s is not there: run _setup/setup.py first" % folder)
    setup_page_with_statics_debug(description, page)
    if "--list-installs" not in sys.argv[1:]:
        put_career_game(ksptest.ksp_folder(), folder, again=True)


# The craft dropped onto the VAB: VAB-Fairing, an empty clamshell fairing of 13 m on its AE-FF2 base, a probe on top,
# 3.06 t. Let go 350 m above the middle of the roof of the VAB, it hits it at some 74 m/s: the base explodes, and the
# three panels of the fairing, of 0.96 t each, are jettisoned onto the roof at full speed. A part that hits a building
# counts for its speed once the hit is solved (DestructibleBuilding.OnCollisionEnter), next to nothing when the roof
# stops it; a jettisoned panel has no part above it and counts for the square of its speed: the VAB comes down. A
# heavier craft of tanks does so a few times in ten.
DROP_CRAFT = "VAB-Fairing.craft"
DROP_LATITUDE, DROP_LONGITUDE, DROP_HEIGHT_M = -0.0964, -74.6237, 350.0
# The fairing brought the VAB down at every drop when it was found (5 out of 5, 2026-12-08); a drop that leaves it
# standing is followed by another, DROPS at most, as a safety net. How long a drop may take to bring the VAB down,
# from Set Position asked, and how long the protocol waits for the VAB to be in ruins once it collapses.
DROPS, FALL_S, DESTROYED_S = 3, 40.0, 120.0
# The attitude of the fairing as Set Position lets it go (pitch, heading, roll of its control point): as it stands on
# the launchpad, upright.
DROP_ATTITUDE = {}
# The facility of the VAB, as list_buildings of KSP-Util-MCPServer names it: at its first level, the VAB is one
# destructible building, .../VehicleAssemblyBuilding/Facility/VAB2.
VAB_FACILITY = "VehicleAssemblyBuilding"
QUICKSAVE = "statics-destroyed-buildings-quicksave"
# The sections of the raw log, in order: (title, where the craft stands when the section reads it, or None).
DESTROYED_SECTIONS = [("the space centre", None), ("the fairing launched", "launchpad"), ("the first drop", None),
                      ("reverted to launch", "launchpad"), ("the second drop", None),
                      ("back at the space centre", None), ("the rover launched", "runway"),
                      ("the quickload", "runway"), ("recovered and repaired", None),
                      ("the rocket launched", "launchpad")]


def vab_buildings():
    """The destructible buildings of the VAB, as list_buildings of KSP-Util-MCPServer reads them, in flight or at the
    space centre: [{id, facility, state}], the state as the player sees it (intact, collapsing, destroyed, repairing)."""
    answer = ksptest.call("list_buildings", facility=VAB_FACILITY)
    return answer.get("buildings", []) if isinstance(answer, dict) else answer


def vab_state():
    """Reads the buildings of the VAB and writes them to the raw log (the entry "vab")."""
    buildings = vab_buildings()
    ksptest.entry("vab", buildings)
    return buildings


def close_dialogs(dialogs_only=True):
    """Closes what is open over the scene, one thing at a time, until nothing is: the guide of a new career shows a
    dialog the first time the game enters an editor; with dialogs_only False, a building's menu and the recovery
    report too. Each thing closed goes to the raw log (the entry "closed")."""
    for _ in range(10):
        answer = ksptest.call("close_screen", dialogs_only=dialogs_only)
        if answer.get("closed") == "nothing":
            return
        ksptest.entry("closed", answer)
    raise RuntimeError("still something open over the scene after ten closings")


def set_position_and_let_go(latitude, longitude, altitude, **attitude):
    """Calls set_position of KSP-Util-MCPServer with its own timeout at one second: the tool waits that long for the
    craft to settle once let go, then answers. ksptest.call takes a timeout of its own, that of the HTTP request, and
    cannot pass the tool's: this sends the request itself, as ksptest.call does. attitude: pitch, heading, roll of the
    control point, as the tool takes them."""
    import json
    import urllib.request
    if ksptest._url is None:
        ksptest.connect()
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {
        "name": "set_position", "arguments": {"latitude": latitude, "longitude": longitude, "altitude": altitude,
                                              "timeout": 1, **attitude}}}).encode()
    request = urllib.request.Request(ksptest._url, body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=900) as response:
        result = json.loads(response.read())["result"]
    text = result["content"][0].get("text", "") if result["content"] else ""
    if result.get("isError"):
        raise RuntimeError("set_position: " + text)


def read_vab():
    """The state of the VAB, read once: see vab_word."""
    return vab_word(vab_buildings())


def wait_for_vab(until, most):
    """Reads the VAB four times a second until its state is one of until, most seconds at most. Returns the seconds it
    took, or None, and the state last read."""
    start, state = time.time(), None
    while time.time() - start < most:
        state = read_vab()
        if state in until:
            return round(time.time() - start, 1), state
        time.sleep(0.25)
    return None, state


def drops():
    """Drops the fairing onto the roof of the VAB until the VAB starts collapsing, DROPS times at most: each drop moves
    the active craft DROP_HEIGHT_M above the roof, as Set Position of Alt+F12 does (the tool first holds it until the
    ground under it is built), and waits FALL_S at most for the VAB to be no longer intact; a drop that leaves it
    standing is followed by Revert to Launch, and the next drop. Each drop goes to the raw log (the entry "fall": its
    number, the seconds from Set Position asked to the VAB no longer intact, or None, and the state read). Returns the
    state of the VAB after the last drop."""
    state = None
    for number in range(1, DROPS + 1):
        if number > 1:
            ksptest.read("revert_to_launch")
        start = time.time()
        try:
            set_position_and_let_go(DROP_LATITUDE, DROP_LONGITUDE, DROP_HEIGHT_M, **DROP_ATTITUDE)
        except RuntimeError as e:
            # Set Position lets the craft go at once; the tool waits for it to settle, which it does not do up there,
            # and the fairing breaks up on the roof within that wait.
            if "had not settled" not in str(e) and "was destroyed while it was put down" not in str(e):
                raise
        seconds, state = wait_for_vab(("collapsing", "destroyed"), FALL_S - (time.time() - start))
        ksptest.entry("fall", {"drop": number, "seconds": None if seconds is None else round(time.time() - start, 1),
                               "state": state})
        if seconds is not None:
            break
    return state


def play_destroyed_buildings(options):
    """Plays the protocol of destroyed buildings: opens the career game of the install at the space centre and reads the
    menu of the VAB ("the space centre"). Enters the VAB, launches VAB-Fairing onto the launchpad and reads it ("the
    fairing launched"); drops it onto the roof of the VAB until the VAB starts collapsing (drops), reads the VAB a
    second later ("the first drop"), and reverts to launch while it collapses ("reverted to launch"). Drops it again until the VAB collapses, and waits until it is in ruins ("the
    second drop"); goes to the space centre and reads the menu of the VAB ("back at the space centre"). Enters the
    SPH, launches Diag3-Rover onto the runway, brakes on at once ("the rover launched"); saves the game and loads it
    again, as F5 and F9 do ("the quickload"); recovers it, repairs the VAB from its menu when it has a Repair button,
    and reads that menu again ("recovered and repaired"). Enters the VAB, launches Diag3-Rocket onto the launchpad
    ("the rocket launched").

    A reading, at each arrival: once the craft lies still (two minutes at most, read all the same after that, the raw
    log saying so) and the digits of KSP Diag - Terrain Height have stopped moving, it records the launchpad or the
    runway under it, then its situation (the entry "vessel") and the VAB (the entry "vab")."""
    def reading():
        rest_or_note()
        ksptest.entry("digits", {"terrainheight": wait_for_digits("terrainheight")})
        ksptest.read("terrainheight_record")
        state = ksptest.call("get_state")
        vessel = state["vessel"]
        ksptest.entry("vessel", {"ut": state["ut"], "name": vessel.get("name"), "situation": vessel.get("situation"),
                                 "latitude": vessel.get("latitude"), "longitude": vessel.get("longitude")})
        vab_state()

    def launch(building, craft, site):
        ksptest.read("open_facility", facility=building)
        close_dialogs()
        ksptest.read("launch_vessel", craft=craft, site=site)
        ksptest.hide_diag_windows()

    def menu(facility, button=None):
        ksptest.read("facility_menu", facility=facility, **({"button": button} if button else {}))
        if not button:
            close_dialogs(dialogs_only=False)

    ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.entry("protocol", {"install": options.install, "drop": [DROP_LATITUDE, DROP_LONGITUDE, DROP_HEIGHT_M]})
    ksptest.section("the space centre")
    ksptest.call("open_game", folder=folder)
    close_dialogs()
    menu("VAB")

    ksptest.section("the fairing launched")
    launch("VAB", "VAB/" + DROP_CRAFT, "LaunchPad")
    ksptest.call("terrainheight_clear")
    reading()

    ksptest.section("the first drop")
    drops()
    ksptest.wait(1)
    vab_state()

    ksptest.section("reverted to launch")
    ksptest.read("revert_to_launch")
    reading()

    ksptest.section("the second drop")
    if drops() != "intact":
        seconds, state = wait_for_vab(("destroyed",), DESTROYED_S)
        ksptest.entry("ruins", {"seconds": seconds, "state": state})
    vab_state()

    ksptest.section("back at the space centre")
    ksptest.read("go_to_scene", scene="SPACECENTER")
    close_dialogs()
    menu("VAB")

    ksptest.section("the rover launched")
    launch("SPH", "SPH/Diag3-Rover.craft", "Runway")
    ksptest.read("set_controls", brakes=True)
    reading()

    ksptest.section("the quickload")
    ksptest.save_game(folder, QUICKSAVE)
    ksptest.read("load_save", folder=folder, save=QUICKSAVE)
    reading()

    ksptest.section("recovered and repaired")
    ksptest.read("recover_vessel")
    close_dialogs(dialogs_only=False)
    # A VAB the drops left standing has nothing to repair: its menu has no Repair button, and the run goes on.
    if "Repair" in ksptest.call("facility_menu", facility="VAB").get("buttons", []):
        close_dialogs(dialogs_only=False)
        menu("VAB", "Repair")
    else:
        close_dialogs(dialogs_only=False)
        ksptest.entry("repair", {"skipped": "no Repair button in the menu of the VAB"})
    menu("VAB")

    ksptest.section("the rocket launched")
    launch("VAB", "VAB/Diag3-Rocket.craft", "LaunchPad")
    reading()
    ksptest.finish(options)


def destroyed_lines(raw):
    """The sections of the destroyed buildings protocol, in order, and the flights the run entered. Each section: a
    dict with section, ground (the record), vessel, digits, rest (seconds, or "not at rest"), vab (the last reading of
    the pieces of the VAB in the section), menus ([(facility, button or None, answer)]), falls (the entries "fall":
    drop, seconds, state), ruins (seconds, state), repair (why it was skipped, or None) and recovered (the answer of
    recover_vessel). Each flight, in the order the run entered them (a launch, a revert, a quickload): a dict with
    name (its section, and for a revert before another drop, which drop) and drops (how many in that flight)."""
    found, flights = [], []
    for title, entries in ksptest.parse_log(raw):
        if title not in dict(DESTROYED_SECTIONS):
            continue
        line = {"section": title, "ground": None, "vessel": None, "digits": None, "rest": None, "vab": None,
                "menus": [], "falls": [], "ruins": None, "repair": None, "recovered": None}
        for e in entries:
            data = e["data"] if e["data"] is not None else {}
            if e["source"] in ("launch_vessel", "revert_to_launch", "load_save"):
                # In the sections of the drops, a revert comes before another drop only.
                name = "%s: reverted for drop %d" % (title, len(line["falls"]) + 1) if line["falls"] else title
                flights.append({"name": name, "drops": 0})
            elif e["source"] == "terrainheight_record":
                line["ground"] = data
            elif e["source"] == "vessel":
                line["vessel"] = data
            elif e["source"] == "digits":
                line["digits"] = data.get("terrainheight")
            elif e["source"] == "rest":
                line["rest"] = "not at rest" if data.get("timeout") else data.get("seconds")
            elif e["source"] == "vab":
                line["vab"] = data
            elif e["source"] == "facility_menu":
                args = e["args"] or {}
                line["menus"].append((args.get("facility"), args.get("button"), data))
            elif e["source"] == "fall":
                line["falls"].append(data)
                if flights:
                    flights[-1]["drops"] += 1
            elif e["source"] == "ruins":
                line["ruins"] = data
            elif e["source"] == "repair":
                line["repair"] = data.get("skipped")
            elif e["source"] == "recover_vessel":
                line["recovered"] = data
        found.append(line)
    return found, flights


def drops_cell(line):
    """What the raw log says of the drops of a step: how many it took to bring the VAB down, and when; then, for the
    second, when the VAB was in ruins."""
    falls = line.get("falls") or []
    if not falls:
        return "no drop"
    last = falls[-1]
    if last.get("seconds") is None:
        text = "still %s after %d drop(s)" % (last.get("state"), len(falls))
    else:
        text = "drop %d of at most %d: %s %s s after *Set Position*" % (
            last.get("drop", len(falls)), DROPS, last.get("state"), last["seconds"])
    ruins = line.get("ruins")
    if ruins and ruins.get("seconds") is not None:
        text += ", in ruins %s s later" % ruins["seconds"]
    elif ruins:
        text += ", still %s %g s later" % (ruins.get("state"), DESTROYED_S)
    return text


def vab_word(buildings):
    """The state of the VAB from its buildings as list_buildings reads them: the state they share, or each one's
    when they differ; "not read" when none was read."""
    if not buildings or not isinstance(buildings, list):
        return "not read"
    states = {b.get("id", "?").rsplit("/", 1)[-1]: b.get("state", "not read") for b in buildings}
    if len(set(states.values())) == 1:
        return next(iter(states.values()))
    return ", ".join("%s %s" % (name, state) for name, state in states.items())


def menu_cell(answer):
    """What the menu of a facility says: its level, its damage, the cost of its repairs, the funds."""
    if not isinstance(answer, dict) or "level" not in answer:
        return "not read"
    parts = ["level %d of %d" % (answer["level"], answer["levels"])]
    if "damage" in answer:
        parts.append("damage %s %%" % format(answer["damage"], ".0f"))
    if answer.get("repairCost"):
        parts.append("repairs %s funds" % format(answer["repairCost"], ",.1f"))
    if answer.get("funds") is not None:
        parts.append("%s funds left" % format(answer["funds"], ",.0f"))
    return ", ".join(parts)


# KSP.log enters each flight with "Scene Change : From <scene> to FLIGHT".
SCENE_CHANGE = r"\[HighLogic\]: =+ Scene Change : From (\w+) to (\w+)"
EXPLODED = r"\) Exploded!!| Exploded!! - blast awesomeness"


def destroyed_flights(log):
    """What KSP.log says in each flight of the protocol, from the scene change that enters it to the next one (or to
    the run quitting KSP): [{"out", "back", "exploded", "out before the first explosion"}], in order; the lines
    before the first flight and those after the run quits KSP are left out."""
    flights, current = [], None
    pattern = "|".join((SCENE_CHANGE, KSC_OUT, KSC_BACK, EXPLODED, QUITTING))
    for line in ksptest.log_lines(log, pattern):
        scene = re.search(SCENE_CHANGE, line)
        if scene:
            current = None
            if scene.group(2) == "FLIGHT":
                current = {"out": 0, "back": 0, "exploded": 0, "first out": None, "first explosion": None, "n": 0}
                flights.append(current)
            continue
        if re.search(QUITTING, line):
            current = None
            continue
        if current is None:
            continue
        current["n"] += 1
        if re.search(KSC_OUT, line):
            current["out"] += 1
            current["first out"] = current["first out"] or current["n"]
        elif re.search(KSC_BACK, line):
            current["back"] += 1
        else:
            current["exploded"] += 1
            current["first explosion"] = current["first explosion"] or current["n"]
    return flights


def faults_before_quitting(log, frames=False):
    """The errors and exceptions of KSP.log before the run quits KSP, each with whether this mod's code shows in the
    lines that follow it (its stack): [(line, this mod in its stack)], and with frames the first line of its stack
    that is not a wrapper of Harmony ([(line, this mod in its stack, frame)]); and how many come as KSP quits."""
    opener = gzip.open if log.endswith(".gz") else open
    faults, quitting, after, current = [], 0, False, None
    with opener(log, "rt", encoding="utf-8", errors="replace") as f:
        for raw_line in f:
            line = raw_line.rstrip("\r\n")
            if re.search(QUITTING, line):
                after, current = True, None
                continue
            if re.match(r"^\[(ERR|EXC) ", line):
                if after:
                    quitting += 1
                    current = None
                else:
                    current = [line, False, None]
                    faults.append(current)
                continue
            if re.match(r"^\[(LOG|WRN|ERR|EXC) ", line) or not line.strip():
                current = None
            elif current is not None:
                if re.search(r"NoMoreWorkarounds|NMW", line):
                    current[1] = True
                if current[2] is None and not line.strip().startswith("(wrapper"):
                    current[2] = re.sub(r" \(at <[0-9a-f]+>:0\)$", "", line.strip())
    return [tuple(f) if frames else tuple(f[:2]) for f in faults], quitting


def extract_destroyed_buildings(raw, log):
    """Prints the Markdown of the destroyed buildings protocol, from the raw log of play_destroyed_buildings and the
    KSP.log of its session. First the tables the page shows: the launchpad or the runway under the craft at each
    arrival (Difference, the collision surface minus the height KSP computes, in millimetres) and the VAB then; the
    spread on each; the VAB and its menu step by step. Then a section the page does not show, for the non-regression
    tests only: what KSP.log says, flight by flight, its errors, and each reading as it was read."""
    found, entered = destroyed_lines(raw)
    where = dict(DESTROYED_SECTIONS)

    def difference(l):
        a, b = value(l["ground"], "CollisionSurfaceMm"), value(l["ground"], "ComputedTerrainMm")
        return None if a is None or b is None else a - b

    def at(title):
        return next((l for l in found if l["section"] == title), {})

    arrivals = [l for l in found if where[l["section"]]]
    print("## The arrivals (mm)")
    print()
    print(ksptest.table(["arrival", "on", "*Difference*", "the VAB"], [
        [l["section"], where[l["section"]], mm3(difference(l)), vab_word(l["vab"])] for l in arrivals]))
    print()

    print("## Over the arrivals")
    print()
    rows = []
    for facility in ("launchpad", "runway"):
        values = [difference(l) for l in arrivals if where[l["section"]] == facility]
        values = [v for v in values if v is not None]
        rows.append([facility, len(values), mm3(min(values)) if values else "none",
                     mm3(max(values)) if values else "none", "%.3f mm" % spread(values) if values else "none"])
    print(ksptest.table(["on", "arrivals", "*Difference*, lowest", "*Difference*, highest", "spread"], rows))
    print()
    computed = sorted({value(l["ground"], "ComputedTerrainMm") for l in arrivals if l["ground"]})
    distance = KERBIN_RADIUS_M * 1000.0 + computed[0] if computed else None
    print(ksptest.table(["what", "value"], [
        ["distance to the centre", "%s km" % format(distance / 1e6, ",.1f") if distance else "none"],
        ["float step there", "%.3g mm" % float_step_mm(distance) if distance else "none"]]))
    print()

    print("## The VAB, step by step")
    print()

    def menu_of(title, facility, button=None):
        return next((menu_cell(a) for f, b, a in at(title).get("menus", []) if f == facility and b == button),
                    "not read")

    first, second = at("the first drop"), at("the second drop")
    print(ksptest.table(["step", "the VAB", "what it reads"], [
        ["its menu, at the start", "—", menu_of("the space centre", "VAB")],
        ["a second after the first drop brings it down", vab_word(first.get("vab")), drops_cell(first)],
        ["reverted to launch", vab_word(at("reverted to launch").get("vab")), "—"],
        ["once the second drop has brought it down", vab_word(second.get("vab")), drops_cell(second)],
        ["its menu, back at the space centre", "—", menu_of("back at the space centre", "VAB")],
        ["the rover launched", vab_word(at("the rover launched").get("vab")), "—"],
        ["the quickload", vab_word(at("the quickload").get("vab")), "—"],
        ["repaired from its menu", "—", "skipped: %s" % at("recovered and repaired")["repair"]
         if at("recovered and repaired").get("repair") else menu_of("recovered and repaired", "VAB", "Repair")],
        ["its menu, once repaired", "—", menu_of("recovered and repaired", "VAB")],
        ["the rocket launched", vab_word(at("the rocket launched").get("vab")), "—"]]))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    faults, quitting = faults_before_quitting(log)
    print(ksptest.table(["line", "count"], [
        ["Statics installed", len(ksptest.log_lines(log, STATICS_INSTALLED))],
        ["Kerbin: statics placed in double precision, first one 'KSC'", len(ksptest.log_lines(log, KERBIN_PLACED))],
        ["the run quits KSP", len(ksptest.log_lines(log, QUITTING))],
        ["flights the run entered (launches, reverts, quickload)", len(entered)],
        ["flights in KSP.log", len(destroyed_flights(log))],
        ["warnings of the Statics fix", len(ksptest.log_lines(log, STATICS_WARNING))],
        ["errors, before the run quits KSP", sum(1 for l, _ in faults if l.startswith("[ERR "))],
        ["exceptions, before the run quits KSP", sum(1 for l, _ in faults if l.startswith("[EXC "))],
        ["errors and exceptions with this mod in their stack", sum(1 for _, mine in faults if mine)],
        ["errors and exceptions as KSP quits", quitting]]))
    print()
    print("### The KSC, flight by flight")
    print()
    flights = destroyed_flights(log)
    rows = []
    # The flights of KSP.log, named after those the raw log entered, in the same order.
    for i, f in enumerate(flights):
        before = ("yes" if f["first out"] and f["first out"] < f["first explosion"] else "no") \
            if f["first explosion"] else "—"
        rows.append([entered[i]["name"] if i < len(entered) else "flight %d, not in the raw log" % (i + 1),
                     entered[i]["drops"] if i < len(entered) else "—", f["out"], f["back"], f["exploded"], before])
    print(ksptest.table(["flight", "drops", "KSC out of its sphere (Debug)", "KSC back under its sphere (Debug)",
                         "parts exploded", "KSC out before the first explosion"], rows))
    print()
    print("### Errors and exceptions before the run quits KSP")
    print()
    print(ksptest.table(["line", "this mod in its stack"], [
        [re.sub(r"^\[(ERR|EXC) [\d:.]+\] ", r"[\1] ", l).replace("|", "\\|")[:200], "yes" if mine else "no"]
        for l, mine in faults]))
    print()
    print("### Readings")
    print()
    print(ksptest.table(["section", "craft", "situation", "rest (s)", "*Difference* (mm)", "digits (s)", "the VAB"], [
        [l["section"], (l["vessel"] or {}).get("name") or "none", (l["vessel"] or {}).get("situation") or "none",
         "—" if l["rest"] is None else l["rest"], mm3(difference(l)), "none" if l["digits"] is None else l["digits"],
         vab_word(l["vab"])] for l in arrivals]))


# --- Facility levels ---------------------------------------------------------------------------------------------

# The facilities launched onto, in the order the protocol plays them at each level: the facility as facility_menu
# names it, as the page names it, the building the craft is built in, the craft, and its site for launch_vessel.
LEVEL_SITES = [("LaunchPad", "launchpad", "VAB", "the rocket", "VAB/Diag3-Rocket.craft"),
               ("Runway", "runway", "SPH", "the rover", "SPH/Diag3-Rover.craft")]
LEVELS = (1, 2, 3)
# The arrivals of each craft at each level, in order: launched from its building, reverted to launch twice, and loaded
# again from a quicksave.
LEVEL_ARRIVALS = ("launched", "reverted to launch (1)", "reverted to launch (2)", "quickloaded")
LEVELS_QUICKSAVE = "statics-facility-levels-quicksave"


def level_title(level, what):
    """The title of a section of the raw log: "level 2, the rover quickloaded"."""
    return "level %d, %s" % (level, what)


def level_sections():
    """The sections of the raw log, in order: (title, level, the facility the craft stands on as the page names it, or
    None, and the arrival, or None)."""
    found = []
    for level in LEVELS:
        found.append((level_title(level, "the menus"), level, None, None))
        for _, on, _, craft, _ in LEVEL_SITES:
            for arrival in LEVEL_ARRIVALS:
                found.append((level_title(level, "%s %s" % (craft, arrival)), level, on, arrival))
    return found


def play_facility_levels(options):
    """Plays the protocol of facility levels: opens the career game of the install at the space centre; then, at each
    level of the launchpad and the runway, from the first: from the second on, upgrades both from their menus, as
    their Upgrade button does, and reads the menus of both ("level n, the menus"); enters the VAB, launches
    Diag3-Rocket onto the launchpad ("level n, the rocket launched"), reverts to launch twice ("... reverted to launch
    (1)", "(2)"), saves the game and loads it again, as F5 and F9 do ("... quickloaded"), and recovers it; the same
    with Diag3-Rover from the SPH onto the runway, its brakes put on at once and after each revert.

    A reading, at each arrival: once the craft lies still (two minutes at most, read all the same after that, the raw
    log saying so) and the digits of KSP Diag - Terrain Height have stopped moving, it records the launchpad or the
    runway under it, then its situation (the entry "vessel")."""
    def reading():
        rest_or_note()
        ksptest.entry("digits", {"terrainheight": wait_for_digits("terrainheight")})
        ksptest.read("terrainheight_record")
        state = ksptest.call("get_state")
        vessel = state["vessel"]
        ksptest.entry("vessel", {"ut": state["ut"], "name": vessel.get("name"), "situation": vessel.get("situation"),
                                 "latitude": vessel.get("latitude"), "longitude": vessel.get("longitude")})

    ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.entry("protocol", {"install": options.install, "levels": list(LEVELS)})
    ksptest.call("open_game", folder=folder)
    close_dialogs()
    cleared = False
    for level in LEVELS:
        ksptest.section(level_title(level, "the menus"))
        if level > 1:
            for facility, _, _, _, _ in LEVEL_SITES:
                ksptest.read("facility_menu", facility=facility, button="Upgrade")
                close_dialogs(dialogs_only=False)
        for facility, _, _, _, _ in LEVEL_SITES:
            ksptest.read("facility_menu", facility=facility)
            close_dialogs(dialogs_only=False)
        for facility, _, building, craft, path in LEVEL_SITES:
            rover = facility == "Runway"
            for arrival in LEVEL_ARRIVALS:
                ksptest.section(level_title(level, "%s %s" % (craft, arrival)))
                if arrival == "launched":
                    ksptest.read("open_facility", facility=building)
                    close_dialogs()
                    ksptest.read("launch_vessel", craft=path, site=facility)
                    ksptest.hide_diag_windows()
                    if not cleared:
                        ksptest.call("terrainheight_clear")
                        cleared = True
                elif arrival == "quickloaded":
                    ksptest.save_game(folder, LEVELS_QUICKSAVE)
                    ksptest.read("load_save", folder=folder, save=LEVELS_QUICKSAVE)
                else:
                    ksptest.read("revert_to_launch")
                # The brakes of the rover, off as it is launched and after each revert; the quicksave keeps them on.
                if rover and arrival != "quickloaded":
                    ksptest.read("set_controls", brakes=True)
                reading()
            # Recovered before the next launch, or the upgrade: the Upgrade button asks first when a craft stands on
            # the facility.
            ksptest.read("recover_vessel")
            close_dialogs(dialogs_only=False)
    ksptest.finish(options)


def levels_lines(raw):
    """The sections of the facility levels protocol, in order, and the flights the run entered. Each section: a dict
    with section, level, on, arrival (see level_sections), ground (the record), vessel, digits, rest (seconds, or "not
    at rest"), menus ([(facility, button or None, answer)]) and recovered. Each flight, in the order the run entered
    them (a launch, a revert, a quickload): its section."""
    known = {title: (level, on, arrival) for title, level, on, arrival in level_sections()}
    found, flights = [], []
    for title, entries in ksptest.parse_log(raw):
        if title not in known:
            continue
        level, on, arrival = known[title]
        line = {"section": title, "level": level, "on": on, "arrival": arrival, "ground": None, "vessel": None,
                "digits": None, "rest": None, "menus": [], "recovered": None}
        for e in entries:
            data = e["data"] if e["data"] is not None else {}
            if e["source"] in ("launch_vessel", "revert_to_launch", "load_save"):
                flights.append(title)
            elif e["source"] == "terrainheight_record":
                line["ground"] = data
            elif e["source"] == "vessel":
                line["vessel"] = data
            elif e["source"] == "digits":
                line["digits"] = data.get("terrainheight")
            elif e["source"] == "rest":
                line["rest"] = "not at rest" if data.get("timeout") else data.get("seconds")
            elif e["source"] == "facility_menu":
                args = e["args"] or {}
                line["menus"].append((args.get("facility"), args.get("button"), data))
            elif e["source"] == "recover_vessel":
                line["recovered"] = data
        found.append(line)
    return found, flights


def level_menu_cell(answer):
    """What the menu of a facility says of its level: "level 2 of 3, upgrade 28,200 funds"."""
    if not isinstance(answer, dict) or "level" not in answer:
        return "not read"
    text = "level %d of %d" % (answer["level"], answer["levels"])
    if answer["level"] < answer["levels"] and answer.get("upgradeCost") is not None:
        text += ", upgrade %s funds" % format(answer["upgradeCost"], ",.0f")
    return text


def extract_facility_levels(raw, log):
    """Prints the Markdown of the facility levels protocol, from the raw log of play_facility_levels and the KSP.log
    of its session. First the tables the page shows: the menus of the launchpad and the runway at each level; the
    launchpad or the runway under the craft at each arrival (Difference, the collision surface minus the height KSP
    computes, in millimetres); the spread on each, level by level. Then a section the page does not show, for the
    non-regression tests only: what KSP.log says, flight by flight, its errors, and each reading as it was read."""
    found, entered = levels_lines(raw)

    def difference(l):
        a, b = value(l["ground"], "CollisionSurfaceMm"), value(l["ground"], "ComputedTerrainMm")
        return None if a is None or b is None else a - b

    print("## The menus")
    print()
    rows = []
    for level in LEVELS:
        menus = next((l["menus"] for l in found if l["level"] == level and l["on"] is None), [])
        upgrades = {f: a for f, b, a in menus if b == "Upgrade"}
        read = {f: a for f, b, a in menus if b is None}
        funds = (read.get("Runway") or {}).get("funds")
        rows.append([level, "upgraded" if upgrades else "—"] +
                    [level_menu_cell(read.get(facility)) for facility, _, _, _, _ in LEVEL_SITES] +
                    [format(funds, ",.0f") if funds is not None else "not read"])
    print(ksptest.table(["level", "from its menu", "the launchpad's menu", "the runway's menu", "funds left"], rows))
    print()

    arrivals = [l for l in found if l["on"]]
    print("## The arrivals (mm)")
    print()
    print(ksptest.table(["level", "on", "arrival", "*Difference*"], [
        [l["level"], l["on"], l["arrival"], mm3(difference(l))] for l in arrivals]))
    print()

    print("## Over the arrivals")
    print()
    rows = []
    for _, on, _, _, _ in LEVEL_SITES:
        for level in LEVELS:
            values = [difference(l) for l in arrivals if l["on"] == on and l["level"] == level]
            values = [v for v in values if v is not None]
            rows.append([on, level, len(values), mm3(min(values)) if values else "none",
                         mm3(max(values)) if values else "none", "%.3f mm" % spread(values) if values else "none"])
    print(ksptest.table(["on", "level", "arrivals", "*Difference*, lowest", "*Difference*, highest", "spread"], rows))
    print()
    computed = sorted({value(l["ground"], "ComputedTerrainMm") for l in arrivals if l["ground"]})
    distance = KERBIN_RADIUS_M * 1000.0 + computed[0] if computed else None
    print(ksptest.table(["what", "value"], [
        ["distance to the centre", "%s km" % format(distance / 1e6, ",.1f") if distance else "none"],
        ["float step there", "%.3g mm" % float_step_mm(distance) if distance else "none"]]))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    faults, quitting = faults_before_quitting(log)
    flights = destroyed_flights(log)
    print(ksptest.table(["line", "count"], [
        ["Statics installed", len(ksptest.log_lines(log, STATICS_INSTALLED))],
        ["Kerbin: statics placed in double precision, first one 'KSC'", len(ksptest.log_lines(log, KERBIN_PLACED))],
        ["the run quits KSP", len(ksptest.log_lines(log, QUITTING))],
        ["flights the run entered (launches, reverts, quickloads)", len(entered)],
        ["flights in KSP.log", len(flights)],
        ["warnings of the Statics fix", len(ksptest.log_lines(log, STATICS_WARNING))],
        ["errors, before the run quits KSP", sum(1 for l, _ in faults if l.startswith("[ERR "))],
        ["exceptions, before the run quits KSP", sum(1 for l, _ in faults if l.startswith("[EXC "))],
        ["errors and exceptions with this mod in their stack", sum(1 for _, mine in faults if mine)],
        ["errors and exceptions as KSP quits", quitting]]))
    print()
    print("### The KSC, flight by flight")
    print()
    # The flights of KSP.log, named after those the raw log entered, in the same order.
    print(ksptest.table(["flight", "KSC out of its sphere (Debug)", "KSC back under its sphere (Debug)",
                         "parts exploded"], [
        [entered[i] if i < len(entered) else "flight %d, not in the raw log" % (i + 1), f["out"], f["back"],
         f["exploded"]] for i, f in enumerate(flights)]))
    print()
    print("### Errors and exceptions before the run quits KSP")
    print()
    print(ksptest.table(["line", "this mod in its stack"], [
        [re.sub(r"^\[(ERR|EXC) [\d:.]+\] ", r"[\1] ", l).replace("|", "\\|")[:200], "yes" if mine else "no"]
        for l, mine in faults]))
    print()
    print("### The menus, as read")
    print()
    print(ksptest.table(["section", "facility", "button", "level", "levels", "upgrade cost", "funds"], [
        [l["section"], f, b or "—", (a or {}).get("level", "not read"), (a or {}).get("levels", "not read"),
         (a or {}).get("upgradeCost", "—"), (a or {}).get("funds", "not read")]
        for l in found if l["on"] is None for f, b, a in l["menus"]]))
    print()
    print("### Readings")
    print()
    print(ksptest.table(["section", "craft", "situation", "rest (s)", "*Difference* (mm)", "digits (s)"], [
        [l["section"], (l["vessel"] or {}).get("name") or "none", (l["vessel"] or {}).get("situation") or "none",
         "—" if l["rest"] is None else l["rest"], mm3(difference(l)), "none" if l["digits"] is None else l["digits"]]
        for l in arrivals]))


# --- Scene changes -----------------------------------------------------------------------------------------------

# The craft on the launchpad and the rover launched onto the runway, as launch_vessel takes them.
SCENE_ROCKET = "VAB/Diag3-Rocket.craft"
SCENE_ROVER = "SPH/Diag3-Rover.craft"
# The buildings that open a screen over the space centre, as KSP names them: in a sandbox, the three after the
# Astronaut Complex only show a dialog saying they are closed in that mode.
SCREENS = ["AstronautComplex", "RnD", "MissionControl", "Administration"]
# The body the rover is sent around, by install, and the altitude of its circular orbit: above its highest peak,
# within its sphere of influence; there, the KSC is out of the rover's reach.
OTHER_BODY = {"career-stock": "Mun", "career-fix": "Mun", "rss-career-stock": "Moon", "rss-career-fix": "Moon",
              "burstpqs-career-stock": "Mun", "burstpqs-career-fix": "Mun"}
OTHER_ALTITUDE_M = 100000.0
SCENE_QUICKSAVE = "statics-scene-changes-quicksave"
# The radius of each home body, for the float step at the launchpad.
HOME_RADIUS_M = {"Kerbin": KERBIN_RADIUS_M, "Earth": EARTH_RADIUS_M}
# The sections of the raw log, in order: (title, where the craft stands when the section reads it, or None).
SCENE_SECTIONS = [("launched from the space centre", "launchpad"), ("reverted to launch (1)", "launchpad"),
                  ("reverted to launch (2)", "launchpad"), ("quickloaded (1)", "launchpad"),
                  ("quickloaded (2)", "launchpad"), ("the buildings of the space centre", None),
                  ("flown from the tracking station", "launchpad"), ("launched from the VAB", "launchpad"),
                  ("launched after a revert to the VAB", "launchpad"), ("launched after a recovery", "launchpad"),
                  ("loaded after the main menu", "launchpad"), ("the rover launched from the SPH", "runway"),
                  ("switched back from the other body", "launchpad")]
# The home body's statics this fix takes out of their sphere or puts back, at logLevel = Debug, and the line KSP writes
# as a craft enters the sphere of influence of another body.
HOME_STATIC = r"\[NMW/Statics\] \[DEBUG\] (Kerbin|Earth) static '([^']+)': (out of its sphere|back under its sphere)"
HOME_PLACED = r"\[NMW/Statics\] (Kerbin|Earth): statics placed in double precision \(first one, 'KSC'"
NEW_DOMINANT_BODY = r"setting new dominant body: (\w+)"
# How far this fix moved the KSC as it took it out of its sphere, as the line at Debug writes it.
KSC_CORRECTED = r"static 'KSC': out of its sphere, corrected by ([-\d.]+) mm"


def play_scene_changes(options):
    """Plays the protocol of scene changes: opens the career game of the install at the space centre, launches
    Diag3-Rocket from there onto the launchpad ("launched from the space centre"); reverts to launch twice ("reverted to
    launch (1)", "(2)"); saves the game, as F5 does, and loads it again twice, as F9 does ("quickloaded (1)", "(2)");
    goes to the space centre and opens and closes each building of SCREENS, then enters the tracking station ("the
    buildings of the space centre") and flies the craft from there ("flown from the tracking station"); goes to the
    space centre, enters the VAB and launches it again ("launched from the VAB"); reverts to the VAB and launches it
    again ("launched after a revert to the VAB"); recovers it and launches it from the space centre ("launched after a
    recovery"); quits to the main menu, opens the game again and loads its persistent save into the flight ("loaded
    after the main menu"); goes to the space centre, enters the SPH and launches Diag3-Rover onto the runway, its
    brakes put on at once ("the rover launched from the SPH"); puts the rover on a circular orbit of the other body
    (OTHER_BODY), as Set Orbit of Alt+F12 does, and switches back to the craft on the launchpad, as Switch To of the
    map view does ("switched back from the other body").

    A reading, at each arrival: once the craft lies still (two minutes at most, read all the same after that, the raw
    log saying so) and the digits of KSP Diag - Terrain Height have stopped moving, it records the launchpad or the
    runway under it, then its situation (the entry "vessel"). Returns nothing."""
    rocket = {}

    def reading(on):
        rest_or_note()
        ksptest.entry("digits", {"terrainheight": wait_for_digits("terrainheight")})
        ksptest.read("terrainheight_record")
        state = ksptest.call("get_state")
        vessel = state["vessel"]
        ksptest.entry("vessel", {"ut": state["ut"], "id": vessel.get("id"), "name": vessel.get("name"),
                                 "body": vessel.get("body"), "situation": vessel.get("situation"),
                                 "latitude": vessel.get("latitude"), "longitude": vessel.get("longitude")})
        if on == "launchpad":
            rocket["id"] = vessel.get("id")

    def launch(craft, site, building=None):
        if building:
            ksptest.read("open_facility", facility=building)
            close_dialogs()
        ksptest.read("launch_vessel", craft=craft, site=site)
        ksptest.hide_diag_windows()

    ksptest.begin(options)
    folder = GROUP.folder(options)
    other = OTHER_BODY[options.install]
    ksptest.entry("protocol", {"install": options.install, "other body": other, "altitude": OTHER_ALTITUDE_M})
    ksptest.call("open_game", folder=folder)
    close_dialogs()

    ksptest.section("launched from the space centre")
    launch(SCENE_ROCKET, "LaunchPad")
    ksptest.call("terrainheight_clear")
    reading("launchpad")

    for n in (1, 2):
        ksptest.section("reverted to launch (%d)" % n)
        ksptest.read("revert_to_launch")
        reading("launchpad")

    ksptest.save_game(folder, SCENE_QUICKSAVE)
    for n in (1, 2):
        ksptest.section("quickloaded (%d)" % n)
        ksptest.read("load_save", folder=folder, save=SCENE_QUICKSAVE)
        reading("launchpad")

    ksptest.section("the buildings of the space centre")
    ksptest.read("go_to_scene", scene="SPACECENTER")
    close_dialogs()
    for facility in SCREENS:
        ksptest.read("open_facility", facility=facility)
        close_dialogs(dialogs_only=False)
    ksptest.read("open_facility", facility="TrackingStation")
    close_dialogs()

    ksptest.section("flown from the tracking station")
    ksptest.read("fly_vessel", vessel=rocket["id"])
    reading("launchpad")

    ksptest.section("launched from the VAB")
    ksptest.read("go_to_scene", scene="SPACECENTER")
    close_dialogs()
    launch(SCENE_ROCKET, "LaunchPad", "VAB")
    reading("launchpad")

    ksptest.section("launched after a revert to the VAB")
    ksptest.read("revert_to_editor", facility="VAB")
    close_dialogs()
    launch(SCENE_ROCKET, "LaunchPad")
    reading("launchpad")

    ksptest.section("launched after a recovery")
    ksptest.read("recover_vessel")
    close_dialogs(dialogs_only=False)
    launch(SCENE_ROCKET, "LaunchPad")
    reading("launchpad")

    ksptest.section("loaded after the main menu")
    ksptest.read("go_to_scene", scene="MAINMENU")
    ksptest.call("open_game", folder=folder)
    close_dialogs()
    ksptest.read("load_save", folder=folder, save="persistent")
    reading("launchpad")

    ksptest.section("the rover launched from the SPH")
    ksptest.read("go_to_scene", scene="SPACECENTER")
    close_dialogs()
    launch(SCENE_ROVER, "Runway", "SPH")
    ksptest.read("set_controls", brakes=True)
    reading("runway")

    ksptest.section("switched back from the other body")
    ksptest.read("set_orbit", body=other, altitude=OTHER_ALTITUDE_M)
    ksptest.read("switch_vessel", vessel=rocket["id"])
    reading("launchpad")
    ksptest.finish(options)


def scene_lines(raw):
    """The sections of the scene changes protocol, in order, and the flights the run entered. Each section: a dict with
    section, on (see SCENE_SECTIONS), ground (the record), vessel, digits, rest (seconds, or "not at rest"), opened
    ([(facility, [what close_screen closed after it, in order])]) and recovered (the answer of recover_vessel). Each
    flight, in the order the run entered them (a launch, a revert, a quickload, a load, a flight from the tracking
    station, a switch): its section."""
    where = dict(SCENE_SECTIONS)
    found, flights = [], []
    for title, entries in ksptest.parse_log(raw):
        if title not in where:
            continue
        line = {"section": title, "on": where[title], "ground": None, "vessel": None, "digits": None, "rest": None,
                "opened": [], "recovered": None}
        for e in entries:
            data = e["data"] if e["data"] is not None else {}
            if e["source"] in ("launch_vessel", "revert_to_launch", "load_save", "fly_vessel", "switch_vessel"):
                flights.append(title)
            elif e["source"] == "open_facility":
                line["opened"].append(((e["args"] or {}).get("facility"), []))
            elif e["source"] == "closed" and line["opened"]:
                line["opened"][-1][1].append(data.get("closed"))
            elif e["source"] == "terrainheight_record":
                line["ground"] = data
            elif e["source"] == "vessel":
                line["vessel"] = data
            elif e["source"] == "digits":
                line["digits"] = data.get("terrainheight")
            elif e["source"] == "rest":
                line["rest"] = "not at rest" if data.get("timeout") else data.get("seconds")
            elif e["source"] == "recover_vessel":
                line["recovered"] = data
        found.append(line)
    return found, flights


def scene_flights(log):
    """What KSP.log says in each flight of the protocol, from the scene change that enters it to the next one (or to
    the run quitting KSP): [{"out", "back", "back after the other body", "statics out": {name: count}, "corrections"}],
    in order; the lines before the first flight and those after the run quits KSP are left out. "back after the other
    body": the KSC put back under its sphere after a craft entered the sphere of influence of another body, before the
    flight ends. "corrections": how far the KSC was moved each time it was taken out, in millimetres, as written."""
    flights, current = [], None
    pattern = "|".join((SCENE_CHANGE, HOME_STATIC, NEW_DOMINANT_BODY, QUITTING))
    for line in ksptest.log_lines(log, pattern):
        scene = re.search(SCENE_CHANGE, line)
        if scene:
            current = None
            if scene.group(2) == "FLIGHT":
                current = {"out": 0, "back": 0, "back after the other body": 0, "statics out": {}, "away": False,
                           "corrections": []}
                flights.append(current)
            continue
        if re.search(QUITTING, line):
            current = None
            continue
        if current is None:
            continue
        dominant = re.search(NEW_DOMINANT_BODY, line)
        if dominant:
            current["away"] = dominant.group(1) not in HOME_RADIUS_M
            continue
        static = re.search(HOME_STATIC, line)
        if static.group(3) == "out of its sphere":
            current["statics out"][static.group(2)] = current["statics out"].get(static.group(2), 0) + 1
        if static.group(2) != "KSC":
            continue
        if static.group(3) == "out of its sphere":
            current["out"] += 1
            corrected = re.search(KSC_CORRECTED, line)
            if corrected:
                current["corrections"].append(corrected.group(1))
        else:
            current["back"] += 1
            if current["away"]:
                current["back after the other body"] += 1
    return flights


def extract_scene_changes(raw, log):
    """Prints the Markdown of the scene changes protocol, from the raw log of play_scene_changes and the KSP.log of its
    session. First the tables the page shows: the launchpad or the runway under the craft at each arrival
    (Difference, the collision surface minus the height KSP computes, in millimetres); the spread on each; the
    buildings of the space centre, each opened and what closed it. Then a section the page does not show, for the
    non-regression tests only: what KSP.log says, flight by flight, how far the KSC was moved each time it was taken
    out, its errors, and each reading as it was read, where the craft lay included."""
    found, entered = scene_lines(raw)

    def difference(l):
        a, b = value(l["ground"], "CollisionSurfaceMm"), value(l["ground"], "ComputedTerrainMm")
        return None if a is None or b is None else a - b

    arrivals = [l for l in found if l["on"]]
    print("## The arrivals (mm)")
    print()
    rows, before = [], None
    for l in arrivals:
        d = difference(l)
        change = "—" if l["on"] != "launchpad" or before is None or d is None else mm3(d - before)
        rows.append([l["section"], l["on"], mm3(d), change])
        if l["on"] == "launchpad" and d is not None:
            before = d
    print(ksptest.table(["arrival", "on", "*Difference*", "since the arrival on the launchpad before"], rows))
    print()

    print("## Over the arrivals")
    print()
    rows = []
    for facility in ("launchpad", "runway"):
        values = [difference(l) for l in arrivals if l["on"] == facility]
        values = [v for v in values if v is not None]
        rows.append([facility, len(values), mm3(min(values)) if values else "none",
                     mm3(max(values)) if values else "none", "%.3f mm" % spread(values) if values else "none"])
    print(ksptest.table(["on", "arrivals", "*Difference*, lowest", "*Difference*, highest", "spread"], rows))
    print()
    home = next(((l["vessel"] or {}).get("body") for l in arrivals if l["vessel"]), None)
    computed = sorted({value(l["ground"], "ComputedTerrainMm") for l in arrivals if l["ground"]})
    distance = HOME_RADIUS_M[home] * 1000.0 + computed[0] if computed and home in HOME_RADIUS_M else None
    print(ksptest.table(["what", "value"], [
        ["home body", home or "not read"],
        ["distance to the centre", "%s km" % format(distance / 1e6, ",.1f") if distance else "none"],
        ["float step there", "%.3g mm" % float_step_mm(distance) if distance else "none"]]))
    print()

    print("## The buildings of the space centre")
    print()
    buildings = next((l["opened"] for l in found if l["section"] == "the buildings of the space centre"), [])
    recovered = next((l["recovered"] for l in found if l["section"] == "launched after a recovery"), None)
    recovery = (recovered or {}).get("recovery") or {}
    print(ksptest.table(["building", "closed after it"], [[f, ", ".join(c) or "nothing"] for f, c in buildings] +
                        [["the recovery report", "%s, %s" % (recovery.get("location", "not read"),
                                                             (recovery.get("factor") or "not read").strip())]]))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    faults, quitting = faults_before_quitting(log, frames=True)
    flights = scene_flights(log)
    placed = ksptest.log_lines(log, HOME_PLACED)
    print(ksptest.table(["line", "count"], [
        ["Statics installed", len(ksptest.log_lines(log, STATICS_INSTALLED))],
        ["home body: statics placed in double precision, first one 'KSC'", len(placed)],
        ["the run quits KSP", len(ksptest.log_lines(log, QUITTING))],
        ["flights the run entered (launches, reverts, loads, the tracking station, the switch)", len(entered)],
        ["flights in KSP.log", len(flights)],
        ["warnings of the Statics fix", len(ksptest.log_lines(log, STATICS_WARNING))],
        ["errors, before the run quits KSP", sum(1 for l, _, _ in faults if l.startswith("[ERR "))],
        ["exceptions, before the run quits KSP", sum(1 for l, _, _ in faults if l.startswith("[EXC "))],
        ["errors and exceptions with this mod in their stack", sum(1 for _, mine, _ in faults if mine)],
        ["errors and exceptions as KSP quits", quitting]]))
    print()
    if home == "Earth":
        print("### Versions")
        print()
        print(ksptest.table(["assembly", "version"], [[name, version or "not loaded"] for name, version
                                                      in ksptest.log_versions(log, RSS_VERSIONS).items()]))
        print()
    print("### The KSC, flight by flight")
    print()
    # The flights of KSP.log, named after those the raw log entered, in the same order.
    print(ksptest.table(["flight", "KSC out of its sphere (Debug)", "KSC back under its sphere (Debug)",
                         "KSC back, a craft at another body", "statics out of their sphere (Debug)"], [
        [entered[i] if i < len(entered) else "flight %d, not in the raw log" % (i + 1), f["out"], f["back"],
         f["back after the other body"],
         ", ".join("%s %d" % (n, c) for n, c in sorted(f["statics out"].items())) or "none"]
        for i, f in enumerate(flights)]))
    print()
    print("### The corrections of the KSC (Debug)")
    print()
    # How far this fix moved the KSC each time it took it out of its sphere, over the flights, as KSP.log writes it.
    corrections = sorted((c for f in flights for c in f["corrections"]), key=float)
    print(ksptest.table(["what", "value"], [
        ["KSC taken out of its sphere, with its correction", len(corrections)],
        ["correction, lowest", "%s mm" % corrections[0] if corrections else "none"],
        ["correction, highest", "%s mm" % corrections[-1] if corrections else "none"]]))
    print()
    print("### Errors and exceptions before the run quits KSP")
    print()
    # Each one once, with its count: the same exception comes back each time the pointer passes over a part.
    counted = {}
    for l, mine, frame in faults:
        key = (re.sub(r"^\[(ERR|EXC) [\d:.]+\] ", r"[\1] ", l).replace("|", "\\|")[:200],
               (frame or "none").replace("|", "\\|")[:160], "yes" if mine else "no")
        counted[key] = counted.get(key, 0) + 1
    print(ksptest.table(["line", "first frame of its stack", "this mod in its stack", "count"],
                        [list(k) + [c] for k, c in counted.items()]))
    print()
    print("### Readings")
    print()
    def degrees(l, key):
        v = (l["vessel"] or {}).get(key)
        return "none" if v is None else "%.6f" % v

    print(ksptest.table(["section", "craft", "body", "latitude", "longitude", "situation", "rest (s)",
                         "*Difference* (mm)", "digits (s)"], [
        [l["section"], (l["vessel"] or {}).get("name") or "none", (l["vessel"] or {}).get("body") or "none",
         degrees(l, "latitude"), degrees(l, "longitude"), (l["vessel"] or {}).get("situation") or "none",
         "—" if l["rest"] is None else l["rest"], mm3(difference(l)), "none" if l["digits"] is None else l["digits"]]
        for l in arrivals]))


# --- A static turning with its body: the altitude where KSP turns the body ----------------------------------------

# The bodies read on each system, the home body first: a craft launched onto its runway has the KSC out of its sphere
# (with this mod), which has to be back under it before KSP turns the body. The gas giants and the Sun, where nothing
# stands, are not read; with Outer Planets Mod, its own bodies alone (Eeloo moved around Sarnus), the stock ones read
# on stock.
TURNING_BODIES = {
    "stock": ["Kerbin", "Mun", "Minmus", "Moho", "Eve", "Gilly", "Duna", "Ike", "Dres", "Laythe", "Vall", "Tylo", "Bop",
              "Pol", "Eeloo"],
    "rss": ["Earth", "Moon", "Mercury", "Venus", "Mars", "Phobos", "Deimos", "Vesta", "Ceres", "Io", "Europa",
            "Ganymede", "Callisto", "Mimas", "Enceladus", "Tethys", "Dione", "Rhea", "Titan", "Iapetus", "Miranda",
            "Ariel", "Umbriel", "Titania", "Oberon", "Triton", "Pluto", "Charon"],
    "opm": ["Kerbin", "Hale", "Ovok", "Eeloo", "Slate", "Tekto", "Polta", "Priax", "Wal", "Tal", "Thatmo", "Nissee",
            "Plock", "Karen"]}
# The system each install reads, as the page names it.
TURNING_SYSTEMS = {"stock": "the stock system", "rss": "Real Solar System", "opm": "Outer Planets Mod"}
# The lowest altitude read on each body, in metres: above its relief, and 2 km above the top of its atmosphere if it
# has one (KSP never turns a body below that top: CelestialBody.SetupConstants). Any other starts at 40 km.
TURNING_START_M = {"Kerbin": 72000, "Eve": 92000, "Duna": 52000, "Laythe": 52000,
                   "Vesta": 60000, "Phobos": 30000, "Deimos": 30000, "Earth": 142000, "Venus": 147000, "Mars": 127000,
                   "Titan": 602000, "Triton": 112000, "Pluto": 112000,
                   "Hale": 15000, "Ovok": 30000, "Polta": 50000, "Priax": 50000, "Tekto": 97000, "Thatmo": 37000}
TURNING_DEFAULT_START_M = 40000
# The highest altitude read, kept under the body's sphere of influence where that is small: past it, the craft would be
# around another body.
TURNING_CAP_M = {"Gilly": 120000,
                 "Phobos": 38000, "Deimos": 38000, "Mimas": 190000, "Enceladus": 230000, "Miranda": 200000,
                 "Hale": 33000, "Ovok": 65000, "Priax": 360000, "Tal": 110000, "Karen": 800000}
TURNING_DEFAULT_CAP_M = 2000000
# How close the search brings the altitude where the frame changes, in metres.
TURNING_PRECISION_M = 500
# How long the craft flies on each orbit before the frame is read: KSP checks the altitude at every physics frame.
TURNING_WAIT_S = 2
TURNING_CRAFT = "VAB/Diag2-Rover.craft"


def system_of(install):
    """The system an install reads: rss-stock → rss, opm-fix → opm, stock and fix → stock."""
    family = install.rpartition("-")[0]
    return family if family in TURNING_BODIES else "stock"


def play_turning(options):
    """Plays the protocol of a static turning with its body: opens the game of the install at the space centre,
    launches Diag2-Rover onto the runway, puts its brakes on at once, and waits until it lies still ("launched"); turns
    on the cheats Ignore Max Temperature and No Crash Damage. Then, body by body (TURNING_BODIES, one section each),
    puts the rover on a circular equatorial orbit of the body, as Set Orbit of Alt+F12 does, lets it fly TURNING_WAIT_S
    and reads the Frame column of KSP Diag - Floating Origin: Rotating while KSP turns the world with the body,
    Inertial once it turns the body. It starts at TURNING_START_M, doubles the altitude until the frame is inertial,
    never past TURNING_CAP_M, then halves the interval down to TURNING_PRECISION_M. Stops when the rover is lost or
    leaves the body. Returns nothing."""
    ksptest.begin(options)
    folder = GROUP.folder(options)
    system = system_of(options.install)
    ksptest.entry("protocol", {"install": options.install, "system": system, "bodies": TURNING_BODIES[system],
                               "precision": TURNING_PRECISION_M, "wait": TURNING_WAIT_S})
    ksptest.section("launched")
    ksptest.call("open_game", folder=folder)
    close_dialogs()
    ksptest.read("launch_vessel", craft=TURNING_CRAFT, site="Runway")
    ksptest.read("set_controls", brakes=True)
    ksptest.hide_diag_windows()
    rest_or_note()
    craft = ksptest.read("get_state")["vessel"]["name"]
    ksptest.read("set_cheats", ignore_max_temperature=True, no_crash_damage=True)
    ksptest.call("floatingorigin_clear")

    def rotating(body, altitude):
        vessel = ksptest.read("set_orbit", body=body, altitude=altitude).get("vessel") or {}
        if vessel.get("name") != craft or vessel.get("destroyed"):
            raise SystemExit("the rover was lost around %s at %d m" % (body, altitude))
        if vessel.get("body") != body:
            raise SystemExit("the rover left %s for %s at %d m" % (body, vessel.get("body"), altitude))
        ksptest.wait(TURNING_WAIT_S)
        return ksptest.read("floatingorigin_read")["live"]["RotatingFrame"]

    for body in TURNING_BODIES[system]:
        ksptest.section(body)
        start = TURNING_START_M.get(body, TURNING_DEFAULT_START_M)
        cap = TURNING_CAP_M.get(body, TURNING_DEFAULT_CAP_M)
        if not rotating(body, start):
            continue
        low, high, altitude = start, None, start
        while altitude < cap:
            altitude = min(altitude * 2, cap)
            if rotating(body, altitude):
                low = altitude
            else:
                high = altitude
                break
        if high is None:
            continue
        while high - low > TURNING_PRECISION_M:
            middle = (low + high) // 2
            if rotating(body, middle):
                low = middle
            else:
                high = middle
    ksptest.finish(options)


def turning_lines(raw):
    """The readings of the protocol, body by body, in order: [(body, [reading])], each reading a dict with altitude
    (asked, in metres), vessel (as set_orbit answered: its name, body, altitude, situation) and rotating (the Frame
    column, True for Rotating; None when not read). And the protocol entry, and the rover as launched."""
    protocol, launched, bodies = {}, {}, []
    for title, entries in ksptest.parse_log(raw):
        if title is None:
            for e in entries:
                if e["source"] == "protocol":
                    protocol = e["data"]
            continue
        if title == "launched":
            for e in entries:
                if e["source"] == "get_state":
                    launched = (e["data"] or {}).get("vessel") or {}
            continue
        if title == "end":
            continue
        readings = []
        for e in entries:
            if e["source"] == "set_orbit":
                readings.append({"altitude": (e["args"] or {}).get("altitude"),
                                 "vessel": (e["data"] or {}).get("vessel") or {}, "rotating": None})
            elif e["source"] == "floatingorigin_read" and readings:
                readings[-1]["rotating"] = ((e["data"] or {}).get("live") or {}).get("RotatingFrame")
        bodies.append((title, readings))
    return protocol, launched, bodies


def km(metres):
    """An altitude as the page writes it: 99.92 km."""
    return "none" if metres is None else "%.2f km" % (metres / 1000.0)


def turning_summary(readings):
    """What a body's readings say: (highest altitude read Rotating, lowest read Inertial, the sentence of the page)."""
    rotating = [r["altitude"] for r in readings if r["rotating"] is True]
    inertial = [r["altitude"] for r in readings if r["rotating"] is False]
    high = max(rotating) if rotating else None
    low = min(inertial) if inertial else None
    if low is None:
        sentence = "never: still rotating at %s" % km(high) if high is not None else "not read"
    elif high is None:
        sentence = "at %s already, its lowest reading" % km(low)
    else:
        sentence = "between %s and %s" % (km(high), km(low))
    return high, low, sentence


# The lines of KSP.log the walk of the frame reads: the body KSP keeps still, the frame it turns, the statics of every
# body this mod takes out of their sphere or puts back (at logLevel = Debug).
REFERENCE_FRAME = r"Reference Frame: (Rotating|Inertial)"
ANY_STATIC = r"\[NMW/Statics\] \[DEBUG\] (\S+) static '([^']+)': (out of its sphere|back under its sphere)"
OPM_VERSIONS = ["Kopernicus", "ModularFlightIntegrator", "KSPTextureLoader"]


def turning_frames(log):
    """Walks KSP.log, its lines in order, up to the run quitting KSP, cut at each line "setting new dominant body": the
    flight beginning, then each Set Orbit of the run, which first sets every body Inertial and keeps the new orbit's
    body still (FlightGlobals.PrepForOrbitSet), then checks the frame at once (PostOrbitSet): Reference Frame: Rotating
    when the craft is below the altitude where KSP turns the body. Returns [segment], in order, each a dict: body (the
    body KSP keeps still), rotating (its frame at the end of the segment, when the next Set Orbit comes: what the
    reading of that orbit saw), out (the statics out of their sphere then, "<body> '<static>'"), turning (those of
    them whose body KSP turns: another body than the one kept still, or that one in an Inertial frame), taken out
    (the statics taken out in the segment) and taken while turning (each taken out while KSP turns its body)."""
    segments, out = [], set()
    current = None
    pattern = "|".join((NEW_DOMINANT_BODY, REFERENCE_FRAME, ANY_STATIC, QUITTING))

    def close():
        if current is not None:
            current["out"] = sorted(out)
            current["turning"] = [n for n in current["out"]
                                  if n.split(" ", 1)[0] != current["body"] or not current["rotating"]]

    for line in ksptest.log_lines(log, pattern):
        if re.search(QUITTING, line):
            break
        new = re.search(NEW_DOMINANT_BODY, line)
        frame = re.search(REFERENCE_FRAME, line)
        static = re.search(ANY_STATIC, line)
        if new:
            close()
            current = {"body": new.group(1), "rotating": False, "taken out": [], "taken while turning": []}
            segments.append(current)
        elif current is None:
            continue
        elif frame:
            current["rotating"] = frame.group(1) == "Rotating"
        elif static:
            name = "%s '%s'" % (static.group(1), static.group(2))
            if static.group(3) == "out of its sphere":
                out.add(name)
                current["taken out"].append(name)
                if static.group(1) != current["body"] or not current["rotating"]:
                    current["taken while turning"].append(name)
            else:
                out.discard(name)
    close()
    return segments


def extract_turning(raw, log):
    """Prints the Markdown of the protocol of a static turning with its body, from the raw log of play_turning and the
    KSP.log of its session. First the table the page shows: body by body, the highest altitude read where KSP still
    turns the world, the lowest where it turns the body, and what that says. Then a section the page does not show,
    for the non-regression tests only: the protocol, what KSP.log says (the statics of this mod as the flight begins
    and at each reading), its errors, the versions of the mods of the system, and each reading as it was read, with
    the frame and the statics out of their sphere KSP.log gives for it."""
    protocol, launched, bodies = turning_lines(raw)
    system = protocol.get("system")
    print("## The altitude where KSP turns the body: %s" % TURNING_SYSTEMS.get(system, "not read"))
    print()
    rows = []
    for body, readings in bodies:
        high, low, sentence = turning_summary(readings)
        rows.append([body, len(readings), km(high), km(low), sentence])
    print(ksptest.table(["body", "readings", "highest read *Rotating*", "lowest read *Inertial*",
                         "KSP turns the body from"], rows))
    print()

    print("## Non-regression only")
    print()
    print("### The protocol")
    print()
    lows = [turning_summary(r)[1] for _, r in bodies]
    lows = [l for l in lows if l is not None]
    readings = [(b, r) for b, rs in bodies for r in rs]
    print(ksptest.table(["what", "value"], [
        ["install", protocol.get("install", "not read")],
        ["bodies the protocol names", ", ".join(protocol.get("bodies", [])) or "none"],
        ["bodies read", ", ".join(b for b, _ in bodies) or "none"],
        ["the rover launched", "%s, %s on %s" % (launched.get("name", "not read"), launched.get("situation", "not read"),
                                                 launched.get("body", "not read"))],
        ["readings", len(readings)],
        ["readings lost (the rover not on its orbit, or the frame not read)",
         sum(1 for b, r in readings if r["rotating"] is None or r["vessel"].get("body") != b)],
        ["lowest altitude read *Inertial*, over the bodies", km(min(lows)) if lows else "none"]]))
    print()
    print("### KSP.log")
    print()
    faults, quitting = faults_before_quitting(log, frames=True)
    segments = turning_frames(log)
    # The first segment is the flight beginning, the rover on the runway; each next one, a Set Orbit of the run.
    start, orbits = (segments[0] if segments else {}), segments[1:]
    taken = sorted({n for s in segments for n in s["taken out"]})
    disagree = [i for i, (_, r) in enumerate(readings) if i >= len(orbits) or orbits[i]["rotating"] != r["rotating"]]
    print(ksptest.table(["line", "count"], [
        ["Statics installed", len(ksptest.log_lines(log, STATICS_INSTALLED))],
        ["the run quits KSP", len(ksptest.log_lines(log, QUITTING))],
        ["Set Orbit in KSP.log (setting new dominant body, the flight beginning left out)", len(orbits)],
        ["readings whose frame KSP.log does not give as KSP Diag - Floating Origin read it", len(disagree)],
        ["statics taken out of their sphere (Debug)", sum(len(s["taken out"]) for s in segments)],
        ["readings with a static out of its sphere while KSP turns its body", sum(1 for s in orbits if s["turning"])],
        ["readings with a static out of its sphere, KSP turning the body (Inertial)",
         sum(1 for s in orbits if s["out"] and not s["rotating"])],
        ["statics taken out while KSP turns their body", sum(len(s["taken while turning"]) for s in segments)],
        ["warnings of the Statics fix", len(ksptest.log_lines(log, STATICS_WARNING))],
        ["errors, before the run quits KSP", sum(1 for l, _, _ in faults if l.startswith("[ERR "))],
        ["exceptions, before the run quits KSP", sum(1 for l, _, _ in faults if l.startswith("[EXC "))],
        ["errors and exceptions with this mod in their stack", sum(1 for _, mine, _ in faults if mine)],
        ["errors and exceptions as KSP quits", quitting]]))
    print()
    print("### The statics of this mod")
    print()
    print(ksptest.table(["what", "statics"], [
        ["taken out as the flight begins, the rover on the runway", ", ".join(start.get("taken out", [])) or "none"],
        ["out as the rover leaves the runway", ", ".join(start.get("out", [])) or "none"],
        ["taken out over the run", ", ".join(taken) or "none"],
        ["out at a reading while KSP turns their body", "; ".join(
            "%s at %s m: %s" % (b, r["altitude"], ", ".join(orbits[i]["turning"]))
            for i, (b, r) in enumerate(readings) if i < len(orbits) and orbits[i]["turning"]) or "none"],
        ["taken out while KSP turns their body", ", ".join(n for s in segments for n in s["taken while turning"])
         or "none"],
        ["out as the run quits KSP", ", ".join(segments[-1]["out"]) if segments and segments[-1]["out"] else "none"]]))
    print()
    if system in ("rss", "opm"):
        print("### Versions")
        print()
        names = RSS_VERSIONS if system == "rss" else OPM_VERSIONS
        print(ksptest.table(["assembly", "version"], [[name, version or "not loaded"] for name, version
                                                      in ksptest.log_versions(log, names).items()]))
        print()
    print("### Errors and exceptions before the run quits KSP")
    print()
    counted = {}
    for l, mine, frame in faults:
        key = (re.sub(r"^\[(ERR|EXC) [\d:.]+\] ", r"[\1] ", l).replace("|", "\\|")[:200],
               (frame or "none").replace("|", "\\|")[:160], "yes" if mine else "no")
        counted[key] = counted.get(key, 0) + 1
    print(ksptest.table(["line", "first frame of its stack", "this mod in its stack", "count"],
                        [list(k) + [c] for k, c in counted.items()]))
    print()
    print("### Readings")
    print()
    frame_name = {True: "Rotating", False: "Inertial", None: "not read"}
    print(ksptest.table(["body", "altitude asked (m)", "around", "altitude (m)", "situation", "frame",
                         "frame in KSP.log", "statics out (Debug)"], [
        [body, r["altitude"], r["vessel"].get("body") or "none",
         "none" if r["vessel"].get("altitude") is None else "%.0f" % r["vessel"]["altitude"],
         r["vessel"].get("situation") or "none", frame_name[r["rotating"]],
         "%s, %s" % (orbits[i]["body"], frame_name[orbits[i]["rotating"]]) if i < len(orbits) else "not in KSP.log",
         ", ".join(orbits[i]["out"]) if i < len(orbits) and orbits[i]["out"] else "none"]
        for i, (body, r) in enumerate(readings)]))


# --- Real Solar System: a CommNet ground station -----------------------------------------------------------------

# The ground station of Kourou, as Real Solar System places it (RSS_CommNet_Stations.cfg): the static this mod takes out
# of its sphere when the rover of the save comes within REACH_M of it, under the name every ground station of Real Solar
# System has.
KOUROU = {"latitude": 5.23938, "longitude": -52.768487}
STATION_STATIC = "LaunchSiteTrackingStation"
# Where the rover stops, in metres due west of the station, on the latitude of the save: two stops either side of
# REACH_M, 100 m from it, then the end of the drive. The rover starts 27.83 km from the station, beyond REACH_M.
COMMNET_LEGS_M = (27600.0, 27400.0, 27300.0)
# How long the rover stands at the end before it is read again, in seconds of real time.
COMMNET_STANDING_S = 30
COMMNET_SPEED = 2
COMMNET_TOLERANCE_M = 2
# How many times the rover may be driven toward a stop when the ground throws it (drive_to_stop).
COMMNET_TRIES = 3
# The readings of the protocol, by the title of their section in the raw log, in order.
COMMNET_READINGS = (["the save loaded"] + ["driven to %.1f km" % (d / 1000.0) for d in COMMNET_LEGS_M] +
                    ["standing %d s" % COMMNET_STANDING_S])
COMMNET_LEFT = "the flight left"
# The lines of the Statics fix at logLevel = Debug for a static of Earth, with the time KSP wrote them.
EARTH_STATIC = (r"^\[LOG (\d\d):(\d\d):(\d\d\.\d+)\] \[NMW/Statics\] \[DEBUG\] Earth static '([^']+)': "
                r"(out of its sphere|back under its sphere)(?:, corrected by ([-\d.]+) mm)?")


def longitude_west_of_station(metres, latitude):
    """The longitude of the point <metres> due west of the station of Kourou, on latitude."""
    return KOUROU["longitude"] - math.degrees(metres / (EARTH_RADIUS_M * math.cos(math.radians(latitude))))


def wall_clock():
    """The time of day of this computer, as KSP.log writes it: 11:25:36.509. KSP.log stamps its lines with the same
    clock, which places each reading of the raw log among them."""
    now = time.time()
    return time.strftime("%H:%M:%S", time.localtime(now)) + ".%03d" % int(now % 1 * 1000)


def seconds_of_day(clock):
    """11:25:36.509 → 41136.509."""
    hours, minutes, seconds = clock.split(":")
    return int(hours) * 3600 + int(minutes) * 60 + float(seconds)


def drive_to_stop(latitude, longitude):
    """Drives the rover to a stop, as drive_to does. Without this mod, the ground under the rover may jump when the
    floating origin moves, some 500 m from where the save was loaded, and throw it: drive_to then stops, the rover
    "ran away". The protocol goes on, as a player would: the entry "ran away" (what drive_to said, and where the rover
    lies once still), then drive_to again, COMMNET_TRIES drives at most."""
    for _ in range(COMMNET_TRIES):
        try:
            return ksptest.read("drive_to", latitude=latitude, longitude=longitude, speed=COMMNET_SPEED,
                                tolerance=COMMNET_TOLERANCE_M)
        except RuntimeError as e:
            if "ran away" not in str(e):
                raise
            rest_or_note()
            vessel = ksptest.call("get_state")["vessel"]
            ksptest.entry("ran away", {"message": str(e).split(" {", 1)[0], "latitude": vessel.get("latitude"),
                                       "longitude": vessel.get("longitude")})
    raise SystemExit("the rover ran away at each of %d drives toward a stop" % COMMNET_TRIES)


def play_commnet_station(options):
    """Plays the protocol of a CommNet ground station: opens the game of the install, loads the save of the rover west
    of the ground station of Kourou and reads it ("the save loaded"). Then drives it due east, at COMMNET_SPEED, to
    each stop of COMMNET_LEGS_M, and reads it there ("driven to <km> km"), driven again when the ground throws it on
    the way (drive_to_stop); lets it stand COMMNET_STANDING_S seconds and reads it again ("standing <s> s"); and leaves the flight for the space centre (COMMNET_LEFT), where this mod
    puts back under its sphere a static it took out.

    A reading: once the rover lies still (two minutes at most, read all the same after that, the raw log saying so),
    the entry "reading": the time of day (wall_clock, to place it among the lines of KSP.log), the universal time, the
    rover's name, body, situation, latitude and longitude, whether CommNet links it, and the length of its first
    CommNet hop, the distance the part action window of its cabin shows."""
    def reading():
        rest_or_note()
        state = ksptest.call("get_state")
        vessel = state["vessel"]
        net = vessel.get("commNet") or {}
        hops = net.get("controlPath") or []
        ksptest.entry("reading", {"clock": wall_clock(), "ut": state["ut"], "name": vessel.get("name"),
                                  "body": vessel.get("body"), "situation": vessel.get("situation"),
                                  "latitude": vessel.get("latitude"), "longitude": vessel.get("longitude"),
                                  "connected": net.get("connected"),
                                  "firstHop": hops[0].get("distance") if hops else None})
        return vessel

    ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.entry("protocol", {"install": options.install, "station": KOUROU, "legs": list(COMMNET_LEGS_M),
                               "standing": COMMNET_STANDING_S, "speed": COMMNET_SPEED})
    ksptest.section(COMMNET_READINGS[0])
    ksptest.open_game(folder)
    ksptest.read("load_save", folder=folder, save=COMMNET_SAVE)
    ksptest.hide_diag_windows()
    others = [v["name"] for v in ksptest.call("list_vessels") if v["loaded"] and not v["active"]]
    if others:
        raise SystemExit("other craft within reach: %s" % ", ".join(others))
    latitude = reading()["latitude"]
    for title, metres in zip(COMMNET_READINGS[1:], COMMNET_LEGS_M):
        ksptest.section(title)
        drive_to_stop(latitude, longitude_west_of_station(metres, latitude))
        reading()
    ksptest.section(COMMNET_READINGS[-1])
    ksptest.wait(COMMNET_STANDING_S)
    reading()
    ksptest.section(COMMNET_LEFT)
    ksptest.read("go_to_scene", scene="SPACECENTER")
    ksptest.entry("clock", {"clock": wall_clock()})
    ksptest.finish(options)


def commnet_lines(raw):
    """The readings of the protocol, in order: dicts with section, reading (the entry, None when not read), rest
    (seconds, or "not at rest"), ran away (the entries of the drives to it the ground stopped) and drive (the answer
    of the last drive_to to it, None for none); the protocol entry; and the time of day the flight was left (None when it was not)."""
    found, protocol, left = [], {}, None
    for title, entries in ksptest.parse_log(raw):
        if title is None:
            for e in entries:
                if e["source"] == "protocol":
                    protocol = e["data"]
            continue
        if title == COMMNET_LEFT:
            for e in entries:
                if e["source"] == "clock":
                    left = e["data"].get("clock")
            continue
        if title not in COMMNET_READINGS:
            continue
        line = {"section": title, "reading": None, "rest": None, "ran away": [], "drive": None}
        for e in entries:
            if e["source"] == "reading":
                line["reading"] = e["data"]
            elif e["source"] == "drive_to":
                line["drive"] = e["data"]
            elif e["source"] == "ran away":
                line["ran away"].append(e["data"])
            elif e["source"] == "rest":
                line["rest"] = "not at rest" if e["data"].get("timeout") else e["data"].get("seconds")
        found.append(line)
    return found, protocol, left


def earth_statics(log):
    """The lines of the Statics fix at Debug for the statics of Earth, up to the run quitting KSP: [(seconds of the day,
    static, "out" or "back", correction in mm or None)], in order."""
    found = []
    for line in ksptest.log_lines(log, EARTH_STATIC + "|" + QUITTING):
        if re.search(QUITTING, line):
            break
        m = re.match(EARTH_STATIC, line)
        seconds = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
        found.append((seconds, m.group(4), "out" if m.group(5).startswith("out") else "back",
                      float(m.group(6)) if m.group(6) else None))
    return found


def drive_after_throw(drive):
    """What the drive_to after the ground threw the rover said, as the page writes it: "arrived", or "stalled 26.5 m
    short, upside down (roll -179.8°)"; the rover upside down when its roll is beyond 90°."""
    if not drive:
        return "not read"
    vessel = drive.get("vessel") or {}
    words = drive.get("stoppedBecause") or "not read"
    missed = (drive.get("missedBy") or {}).get("metres")
    if words != "arrived" and missed is not None:
        words += " %.1f m short" % missed
    roll = vessel.get("roll")
    if roll is not None:
        words += ", upside down (roll %.1f°)" % roll if abs(roll) > 90 else ", upright"
    return words


def extract_commnet_station(raw, log):
    """Prints the Markdown of the protocol of a CommNet ground station, from the raw log of play_commnet_station and the
    KSP.log of its session. First the tables the page shows: at each reading, how far the rover stands from the
    station, the length of its first CommNet hop, the first minus the second, and whether this mod has the station
    out of its sphere then (the last line of the Statics fix at Debug before the reading, by the time of day); then
    when the station was taken out and put back; whether the ground threw the rover on the way, where, and how the
    drive after it ended. Then a section the page does not show, for the non-regression tests
    only: the protocol, what KSP.log says, its errors, the versions of the mods of Real Solar System, and each reading
    as it was read."""
    found, protocol, left = commnet_lines(raw)
    statics = earth_statics(log)
    station = [s for s in statics if s[1] == STATION_STATIC]

    def at(seconds):
        last = [s for s in station if s[0] <= seconds]
        return "out of it" if last and last[-1][2] == "out" else "under its sphere"

    def where(r):
        return None if r is None or r.get("latitude") is None else {"latitude": r["latitude"],
                                                                     "longitude": r["longitude"]}

    def hop_minus(r):
        d = metres_between(where(r), KOUROU, EARTH_RADIUS_M)
        return None if d is None or r.get("firstHop") is None else r["firstHop"] - d

    clocks = [seconds_of_day(l["reading"]["clock"]) if l["reading"] else None for l in found]
    print("## The first hop at each reading")
    print()
    rows = []
    for l, seconds in zip(found, clocks):
        r = l["reading"]
        d = metres_between(where(r), KOUROU, EARTH_RADIUS_M)
        rows.append([l["section"], "none" if d is None else "%s m" % format(d, ",.1f"),
                     "none" if not r or r.get("firstHop") is None else "%s m" % format(r["firstHop"], ",.1f"),
                     "none" if hop_minus(r) is None else "%+.2f m" % hop_minus(r),
                     "not read" if seconds is None else at(seconds)])
    print(ksptest.table(["reading", "the rover from the station", "the first hop", "the first hop minus that",
                         "the station"], rows))
    print()

    def between(seconds):
        """The readings a time of day falls between, as the page says it."""
        before = [l["section"] for l, c in zip(found, clocks) if c is not None and c <= seconds]
        after = [l["section"] for l, c in zip(found, clocks) if c is not None and c > seconds]
        if not after:
            return "after %s" % (before[-1] if before else "none")
        return "between %s and %s" % (before[-1], after[0]) if before else "before %s" % after[0]

    outs = [s for s in station if s[2] == "out"]
    backs = [s for s in station if s[2] == "back"]
    left_s = seconds_of_day(left) if left else None
    print("## The station of this mod")
    print()
    print(ksptest.table(["what", "value"], [
        ["taken out of its sphere", "; ".join(between(s[0]) for s in outs) or "never"],
        ["corrected by", "; ".join("%.2f mm" % s[3] for s in outs if s[3] is not None) or "none"],
        ["put back under its sphere", "; ".join(
            "as the flight is left" if left_s is not None and clocks[-1] is not None and clocks[-1] < s[0] <= left_s
            + 1 else between(s[0]) for s in backs) or "never"]]))
    print()

    print("## The ground under the rover")
    print()
    print(ksptest.table(["what", "value"], [
        ["drives stopped, the rover thrown by the ground (ran away)", "; ".join(
            "%s, at %s m" % (l["section"], format(metres_between(r, KOUROU, EARTH_RADIUS_M), ",.1f"))
            for l in found for r in l["ran away"]) or "none"],
        ["the drive after the ground threw the rover", "; ".join(
            "%s: %s" % (l["section"], drive_after_throw(l["drive"])) for l in found if l["ran away"]) or "none"],
        ["stops reached after the ground threw the rover", ", ".join(
            l["section"] for l in found if l["ran away"]) or "none"]]))
    print()

    print("## Non-regression only")
    print()
    print("### The protocol")
    print()
    first = found[0]["reading"] if found and found[0]["reading"] else {}
    hops = [hop_minus(l["reading"]) for l in found if hop_minus(l["reading"]) is not None]
    legs = []
    for l, metres in zip(found[1:], protocol.get("legs", [])):
        d = metres_between(where(l["reading"]), KOUROU, EARTH_RADIUS_M)
        legs.append("none" if d is None else "%+.1f" % (d - metres))
    ends = [l["reading"] for l in found[-2:] if l["reading"]]
    print(ksptest.table(["what", "value"], [
        ["install", protocol.get("install", "not read")],
        ["the rover loaded", "%s, %s on %s" % (first.get("name", "not read"), first.get("situation", "not read"),
                                               first.get("body", "not read"))],
        ["readings", ", ".join(l["section"] for l in found if l["reading"]) or "none"],
        ["readings in the order of the clock", "yes" if None not in clocks and clocks == sorted(clocks) else "no"],
        ["readings not at rest", sum(1 for l in found if l["rest"] == "not at rest")],
        ["readings not linked by CommNet", sum(1 for l in found if not (l["reading"] or {}).get("connected"))],
        ["each stop from its distance to the station (m)", ", ".join(legs) or "none"],
        ["the first hop minus the distance to the station, spread over the readings",
         "%.2f m" % (max(hops) - min(hops)) if len(hops) == len(found) and hops else "not read"],
        ["the first hop while the rover stands", "%+.3f m" % (ends[1]["firstHop"] - ends[0]["firstHop"])
         if len(ends) == 2 and None not in (ends[0]["firstHop"], ends[1]["firstHop"]) else "not read"],
        ["the flight left", left or "not read"]]))
    print()
    print("### KSP.log")
    print()
    faults, quitting = faults_before_quitting(log, frames=True)
    others = sorted({s[1] for s in statics if s[1] != STATION_STATIC})
    print(ksptest.table(["line", "count"], [
        ["Statics installed", len(ksptest.log_lines(log, STATICS_INSTALLED))],
        ["the run quits KSP", len(ksptest.log_lines(log, QUITTING))],
        ["statics of Earth taken out of their sphere (Debug)", sum(1 for s in statics if s[2] == "out")],
        ["the station taken out of its sphere (Debug)", len(outs)],
        ["the station put back under its sphere (Debug)", len(backs)],
        ["the station put back as the flight is left", sum(
            1 for s in backs if left_s is not None and clocks[-1] is not None and clocks[-1] < s[0] <= left_s + 1)],
        ["other statics of Earth taken out", ", ".join(others) or "none"],
        ["warnings of the Statics fix", len(ksptest.log_lines(log, STATICS_WARNING))],
        ["errors, before the run quits KSP", sum(1 for l, _, _ in faults if l.startswith("[ERR "))],
        ["exceptions, before the run quits KSP", sum(1 for l, _, _ in faults if l.startswith("[EXC "))],
        ["errors and exceptions with this mod in their stack", sum(1 for _, mine, _ in faults if mine)],
        ["errors and exceptions as KSP quits", quitting]]))
    print()
    print("### Versions")
    print()
    print(ksptest.table(["assembly", "version"], [[name, version or "not loaded"] for name, version
                                                  in ksptest.log_versions(log, RSS_VERSIONS[:-1]).items()]))
    print()
    print("### Errors and exceptions before the run quits KSP")
    print()
    counted = {}
    for l, mine, frame in faults:
        key = (re.sub(r"^\[(ERR|EXC) [\d:.]+\] ", r"[\1] ", l).replace("|", "\\|")[:200],
               (frame or "none").replace("|", "\\|")[:160], "yes" if mine else "no")
        counted[key] = counted.get(key, 0) + 1
    print(ksptest.table(["line", "first frame of its stack", "this mod in its stack", "count"],
                        [list(k) + [c] for k, c in counted.items()]))
    print()
    print("### Readings")
    print()
    print(ksptest.table(["section", "time of day", "craft", "body", "situation", "rest (s)", "latitude", "longitude",
                         "linked", "first hop (m)"], [
        [l["section"], (l["reading"] or {}).get("clock") or "none", (l["reading"] or {}).get("name") or "none",
         (l["reading"] or {}).get("body") or "none", (l["reading"] or {}).get("situation") or "none",
         "—" if l["rest"] is None else l["rest"],
         "none" if not l["reading"] else "%.7f" % l["reading"]["latitude"],
         "none" if not l["reading"] else "%.7f" % l["reading"]["longitude"],
         "yes" if (l["reading"] or {}).get("connected") else "no",
         "none" if (l["reading"] or {}).get("firstHop") is None else "%.3f" % l["reading"]["firstHop"]]
        for l in found]))


# --- Kerbal Konstructs: a ground station opened in flight ---------------------------------------------------------

# The static of the station: the PQSCity Kerbal Konstructs makes for its group, named after the group, which this mod
# takes out of its sphere near a craft and the lines of the Statics fix name.
GROUND_STATION_STATIC = "PadGroundStation"
# The button "Open for 1000 funds" of the facility manager of Kerbal Konstructs, in pixels of the game's window from
# its top left corner: the manager is a window of Unity's immediate interface (OnGUI), which no tool reads, drawn at
# 150, 75 the first time it opens in a session of KSP (FacilityManager.facilityManagerRect), whatever the size of the
# game's window; the button lies 109 to 139 pixels below its top, 5 to 395 pixels right of its left edge (seen on a
# screenshot, 2026-12-09).
OPEN_BUTTON = {"x": 252, "y": 199}
# The camera turned round the pod until the station shows, clear of the interface: the headings tried, in degrees, at
# a pitch and a distance that show the water tower whole beyond the pod.
STATION_VIEW_HEADINGS = (None, 0, 90, 180, 270)
STATION_VIEW = {"pitch": 5, "distance": 12}
# How long the protocol lets the flight run once the save is loaded before it reads the pod, and once Open is clicked
# before it reads it again, in seconds of real time.
STATION_SETTLE_S = 5
STATION_OPENED_S = 3
# The sections of the raw log, in order.
STATION_SECTIONS = ("the save loaded", "the station clicked", "Open clicked", "the station open")
# What Kerbal Konstructs writes as it adds a ground station of CommNet (ConnectionManager.AddCommNetStation), and the
# lines of the Statics fix at logLevel = Debug for a static of Kerbin, with the time KSP wrote them.
ADDING_STATION = r"^\[LOG (\d\d):(\d\d):(\d\d\.\d+)\] KK: \[ConnectionManager\] AddCommNetStation: Adding Groundstation: (.*)$"
KERBIN_STATIC = (r"^\[LOG (\d\d):(\d\d):(\d\d\.\d+)\] \[NMW/Statics\] \[DEBUG\] Kerbin static '([^']+)': "
                 r"(out of its sphere|back under its sphere)(?:, corrected by ([-\d.]+) mm)?")


def put_kk_career_game(ksp, again=False):
    """Creates the career game of Kerbal Konstructs under saves/ of ksp, KK_CAREER_GAME: its persistent.sfs from the
    save of the page of a ground station opened in flight, titled after the folder (a career, with the options of
    Kerbal Konstructs the page needs), and that save itself. A game already there is kept, unless again: its
    persistent.sfs is then written anew, the save put again."""
    source = non_regression("kerbal-konstructs", GROUND_STATION_OPENED, GROUND_STATION_SAVE + ".sfs.zip")
    path = os.path.join(ksp, "saves", KK_CAREER_GAME, "persistent.sfs")
    if os.path.exists(path) and not again:
        ksptest.say("game %s already there" % KK_CAREER_GAME)
    else:
        text = ksptest.read_save(source).decode("utf-8")
        if not re.search(r"^\s*Mode = CAREER\s*$", text, re.M):
            raise SystemExit("%s is not a career save" % source)
        text = re.sub(r"^(\s*Title = ).*$", lambda m: m.group(1) + KK_CAREER_GAME + " (CAREER)", text, count=1,
                      flags=re.M)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        ksptest.say("game %s %s" % (KK_CAREER_GAME, "written anew" if again else "created"))
    ksptest.put_save(ksp, KK_CAREER_GAME, source)


def setup_kk_career_page(description, page):
    """The setup of a page played in the career of Kerbal Konstructs: setup_page_with_statics_debug (the mods of the
    install and the files of the station, the Statics fix at logLevel = Debug with this mod), then the game written
    anew from the save of the page: a run spends funds to open the station. Stops before anything when the game is not
    there: _setup/setup.py makes it."""
    if "--list-installs" not in sys.argv[1:]:
        if not os.path.isfile(os.path.join(ksptest.ksp_folder(), "saves", KK_CAREER_GAME, "persistent.sfs")):
            raise SystemExit("the game %s is not there: run _setup/setup.py first" % KK_CAREER_GAME)
    setup_page_with_statics_debug(description, page)
    if "--list-installs" not in sys.argv[1:]:
        put_kk_career_game(ksptest.ksp_folder(), again=True)


def station_reading():
    """Reads the pod: the entry "reading", with the time of day (wall_clock, to place it among the lines of KSP.log),
    the universal time, its name, body and situation, whether CommNet links it, and each hop of its control path (from,
    to, length), the first of which the part action window of its cabin shows."""
    state = ksptest.call("get_state")
    vessel = state["vessel"]
    net = vessel.get("commNet") or {}
    ksptest.entry("reading", {"clock": wall_clock(), "ut": state["ut"], "name": vessel.get("name"),
                              "body": vessel.get("body"), "situation": vessel.get("situation"),
                              "connected": net.get("connected"), "hops": net.get("controlPath") or []})


def station_on_screen():
    """Turns the camera round the pod until the station shows on screen clear of the interface (STATION_VIEW_HEADINGS,
    the camera left as it is first), each try read by locate_static of KSP-Util-MCPServer and written to the raw log.
    Returns the point where the game's mouse would be over the station."""
    for heading in STATION_VIEW_HEADINGS:
        if heading is not None:
            ksptest.read("set_camera", heading=heading, **STATION_VIEW)
            ksptest.wait(1)
        found = ksptest.read("locate_static", static=GROUND_STATION_STATIC)
        if found.get("point") and found.get("raysShowingStaticClearOfInterface", 0) > 0:
            return found["point"]
    raise SystemExit("the station %s shows nowhere round the pod" % GROUND_STATION_STATIC)


def play_ground_station_opened(options):
    """Plays the protocol of a ground station opened in flight: opens the career game of the install, loads the save of
    the pod on the launchpad and reads it ("the save loaded"); clicks the water tower of the station, which opens the
    facility manager of Kerbal Konstructs ("the station clicked"); clicks its button Open for 1000 funds ("Open
    clicked"), the time of day noted before and after; and reads the pod again ("the station open")."""
    ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.entry("protocol", {"install": options.install, "station": GROUND_STATION_STATIC, "open": OPEN_BUTTON})
    ksptest.section(STATION_SECTIONS[0])
    ksptest.open_game(folder)
    ksptest.read("load_save", folder=folder, save=GROUND_STATION_SAVE)
    ksptest.hide_diag_windows()
    ksptest.wait(STATION_SETTLE_S)
    station_reading()
    ksptest.section(STATION_SECTIONS[1])
    point = station_on_screen()
    ksptest.read("mouse_click", x=point["x"], y=point["y"])
    ksptest.wait(1)
    ksptest.section(STATION_SECTIONS[2])
    ksptest.entry("clock", {"clock": wall_clock()})
    ksptest.read("mouse_click", **OPEN_BUTTON)
    ksptest.entry("clock", {"clock": wall_clock()})
    ksptest.wait(STATION_OPENED_S)
    ksptest.section(STATION_SECTIONS[3])
    station_reading()
    ksptest.finish(options)


def station_lines(raw):
    """The steps of the protocol of a ground station opened in flight: {section: {"reading", "located" (the last
    locate_static), "clicked" (the last mouse_click), "clocks" (the entries "clock")}}, and the protocol entry."""
    found, protocol = {}, {}
    for title, entries in ksptest.parse_log(raw):
        if title is None:
            protocol = next((e["data"] for e in entries if e["source"] == "protocol"), protocol)
            continue
        if title not in STATION_SECTIONS:
            continue
        step = found.setdefault(title, {"reading": None, "located": None, "clicked": None, "clocks": []})
        for e in entries:
            if e["source"] == "reading":
                step["reading"] = e["data"]
            elif e["source"] == "locate_static":
                step["located"] = e["data"]
            elif e["source"] == "mouse_click":
                step["clicked"] = e["data"]
            elif e["source"] == "clock":
                step["clocks"].append(e["data"]["clock"])
    return found, protocol


def kerbin_statics(log):
    """The lines of the Statics fix at Debug for the statics of Kerbin, up to the run quitting KSP: [(seconds of the
    day, static, "out" or "back")], in order."""
    found = []
    for line in ksptest.log_lines(log, KERBIN_STATIC + "|" + QUITTING):
        if re.search(QUITTING, line):
            break
        m = re.match(KERBIN_STATIC, line)
        found.append((int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3)), m.group(4),
                      "out" if m.group(5).startswith("out") else "back"))
    return found


def first_hop(reading):
    """The first hop of a reading: (where it goes, its length in metres), (None, None) when there is none."""
    hops = (reading or {}).get("hops") or []
    return (hops[0].get("to"), hops[0].get("distance")) if hops else (None, None)


def extract_ground_station_opened(raw, log):
    """Prints the Markdown of the protocol of a ground station opened in flight, from the raw log of
    play_ground_station_opened and the KSP.log of its session. First the tables the page shows: the first CommNet hop
    of the pod before the station is opened and once it is; what Kerbal Konstructs and this mod did as the station
    opened. Then a section the page does not show, for the non-regression tests only: the protocol, what KSP.log says,
    its errors after the station was added, and the versions of Kerbal Konstructs."""
    found, protocol = station_lines(raw)
    before = (found.get(STATION_SECTIONS[0]) or {}).get("reading")
    after = (found.get(STATION_SECTIONS[3]) or {}).get("reading")
    located = (found.get(STATION_SECTIONS[1]) or {}).get("located") or {}
    clicks = (found.get(STATION_SECTIONS[2]) or {}).get("clocks") or []
    statics = kerbin_statics(log)
    station = [s for s in statics if s[1] == GROUND_STATION_STATIC]
    ksc = [s for s in statics if s[1] == "KSC"]
    added = []
    for line in ksptest.log_lines(log, ADDING_STATION):
        m = re.match(ADDING_STATION, line)
        added.append((int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3)), m.group(4).strip()))
    at = added[0][0] if added else None

    print("## The first hop")
    print()
    rows = []
    for title, r in ((STATION_SECTIONS[0], before), (STATION_SECTIONS[3], after)):
        to, length = first_hop(r)
        rows.append([title, to or "none", "none" if length is None else "%.1f m" % length])
    print(ksptest.table(["reading", "the first hop goes to", "its length"], rows))
    print()

    def state_at(seconds):
        """Whether the station's static was out of its sphere just before a time of day, by the last line before it."""
        last = [s for s in station if s[0] < seconds]
        return "out of its sphere" if last and last[-1][2] == "out" else "under its sphere"

    lend = [s for s in station if at is not None and at <= s[0] <= at + 1.0]
    print("## The station opened")
    print()
    print(ksptest.table(["what", "value"], [
        ["the station from the pod", "none" if located.get("distance") is None else "%.1f m" % located["distance"]],
        ["Kerbal Konstructs adds it to CommNet", "; ".join(
            ("between the clicks" if len(clicks) == 2 and seconds_of_day(clicks[0]) <= s <= seconds_of_day(clicks[1])
             else "not between the clicks") + ", as %s" % name for s, name in added) or "never"],
        ["its static, as it is added", "not read" if at is None else state_at(at)],
        ["its static, within a second after", ", then ".join(
            "%s (%+.0f ms)" % ("back under its sphere" if s[2] == "back" else "out of it", (s[0] - at) * 1000)
            for s in lend) or "no line"],
        ["the KSC, before the run quits KSP", ", then ".join(
            "out of its sphere" if s[2] == "out" else "back under it" for s in ksc) or "under its sphere"]]))
    print()

    print("## Non-regression only")
    print()
    print("### The protocol")
    print()
    clicked = (found.get(STATION_SECTIONS[1]) or {}).get("clicked") or {}
    print(ksptest.table(["what", "value"], [
        ["install", protocol.get("install", "not read")],
        ["the pod loaded", "not read" if not before else "%s on %s" % (before.get("situation"), before.get("body"))],
        ["steps", ", ".join(t for t in STATION_SECTIONS if t in found) or "none"],
        ["the pod linked by CommNet, before and after", "%s, %s" % ((before or {}).get("connected"),
                                                                  (after or {}).get("connected"))],
        ["the station located on screen, the mouse over", located.get("objectHitAtPoint") or "nothing"],
        ["its rays clear of the interface", located.get("raysShowingStaticClearOfInterface", "not read")],
        ["the station clicked at", "%s, %s" % (clicked.get("x"), clicked.get("y")) if clicked else "not clicked"],
        ["Open clicked between", " and ".join(clicks) or "not clicked"],
        ["the first hop minus the station from the pod", "not read" if first_hop(after)[1] is None
         or located.get("distance") is None else "%+.2f m" % (first_hop(after)[1] - located["distance"])]]))
    print()
    print("### KSP.log")
    print()
    faults, quitting = faults_before_quitting(log, frames=True)

    def time_of(line):
        m = re.match(r"^\[(?:ERR|EXC) (\d\d):(\d\d):(\d\d\.\d+)\]", line)
        return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3)) if m else None

    later = [f for f in faults if at is not None and time_of(f[0]) is not None and time_of(f[0]) >= at]
    print(ksptest.table(["line", "count"], [
        ["Statics installed", len(ksptest.log_lines(log, STATICS_INSTALLED))],
        ["the run quits KSP", len(ksptest.log_lines(log, QUITTING))],
        ["Kerbal Konstructs adds a ground station", len(added)],
        ["statics of Kerbin taken out of their sphere (Debug)", sum(1 for s in statics if s[2] == "out")],
        ["the station taken out of its sphere (Debug)", sum(1 for s in station if s[2] == "out")],
        ["the station put back under its sphere (Debug)", sum(1 for s in station if s[2] == "back")],
        ["the KSC taken out of its sphere (Debug)", sum(1 for s in ksc if s[2] == "out")],
        ["the KSC put back under its sphere (Debug)", sum(1 for s in ksc if s[2] == "back")],
        ["warnings of the Statics fix", len(ksptest.log_lines(log, STATICS_WARNING))],
        ["errors, from the station added until the run quits KSP", sum(1 for l, _, _ in later if l.startswith("[ERR "))],
        ["exceptions, from the station added until the run quits KSP",
         sum(1 for l, _, _ in later if l.startswith("[EXC "))],
        ["errors and exceptions with this mod in their stack", sum(1 for _, mine, _ in faults if mine)],
        ["errors and exceptions as KSP quits", quitting]]))
    print()
    print("### Errors from the station added until the run quits KSP")
    print()
    print(ksptest.table(["line", "first frame of its stack"], [
        [re.sub(r"^\[(ERR|EXC) [\d:.]+\] ", r"[\1] ", l).replace("|", "\\|")[:200],
         (frame or "none").replace("|", "\\|")[:160]] for l, _, frame in later]))
    print()
    print("### Versions")
    print()
    print(ksptest.table(["assembly", "version"], [[name, version or "not loaded"] for name, version
                                                  in ksptest.log_versions(log, KK_VERSIONS[:-1]).items()]))
    print()


# --- The map view ------------------------------------------------------------------------------------------------

# How many times the protocol opens the map, and for how long, in seconds of real time: the deck and the rover are
# read about once a second while it is open.
MAP_CYCLES = 3
MAP_OPEN_S = 10.0
# The lines of the Statics fix at logLevel = Debug for a static of Kerbin, with the time KSP wrote them.
# The exception KSP Community Fixes throws on purpose as KSP starts, to end the stock loader: not an error.
KSPCF_LOADER = r"Terminating stock loader coroutine, this is intended and not an error"
KERBIN_STATIC = (r"^\[LOG (\d\d):(\d\d):(\d\d\.\d+)\] \[NMW/Statics\] \[DEBUG\] Kerbin static '([^']+)': "
                 r"(out of its sphere|back under its sphere)(?:, corrected by ([-\d.]+) mm)?")


def play_map_view(options, craft):
    """Plays the protocol of the map view: opens the game of the install at the space centre, sets the time (--ut,
    daylight at the KSC), launches craft (a .craft of Ships/VAB) onto the runway and puts its brakes on at once, as
    the B key does; reads it ("launched"). Then, --cycles times: reads the deck and the rover once, opens the map, as
    the M key does, reads them about once a second for --seconds, and the state of the game once ("map open <n>");
    closes the map, as the M key does, and reads the rover once it lies still ("map closed <n>").

    A reading at rest: once the rover lies still (two minutes at most, read all the same after that, the raw log
    saying so) and the digits of KSP Diag - Terrain Height have stopped moving, it records the deck under the rover,
    then the time and the rover's situation (the entry "vessel"). A reading with the map open (the entry "live"): the
    live line of KSP Diag - Terrain Height, which measures at every frame, map or not, and where the rover lies in the
    frame of its body (list_vessels), with its speed. The entry "clock" gives the time of day of this computer as the
    map is opened and closed: KSP.log stamps its lines with the same clock."""
    def reading():
        rest_or_note()
        ksptest.entry("digits", {"terrainheight": wait_for_digits("terrainheight")})
        ksptest.read("terrainheight_record")
        state = ksptest.call("get_state")
        vessel = state["vessel"]
        ksptest.entry("vessel", {"ut": state["ut"], "name": vessel.get("name"), "situation": vessel.get("situation"),
                                 "latitude": vessel.get("latitude"), "longitude": vessel.get("longitude"),
                                 "altitude": vessel.get("altitude")})

    def live(before=False):
        line = ksptest.call("terrainheight_read")["live"]
        rover = next(v for v in ksptest.call("list_vessels") if v["active"])
        ksptest.entry("live", {"before": before, "clock": wall_clock(),
                               "collision": line.get("CollisionSurfaceMm"), "computed": line.get("ComputedTerrainMm"),
                               "position": rover.get("surfacePosition"), "srfSpeed": rover.get("srfSpeed"),
                               "situation": rover.get("situation")})

    ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.entry("protocol", {"install": options.install, "cycles": options.cycles, "seconds": options.seconds,
                               "ut": options.ut})
    ksptest.section("launched")
    ksptest.call("open_game", folder=folder)
    ksptest.read("set_time", ut=options.ut)
    ksptest.read("launch_vessel", craft="VAB/" + os.path.basename(craft), site="Runway")
    ksptest.read("set_controls", brakes=True)
    ksptest.hide_diag_windows()
    others = [v["name"] for v in ksptest.call("list_vessels") if v["loaded"] and not v["active"]]
    if others:
        raise SystemExit("other craft within reach: %s" % ", ".join(others))
    ksptest.call("terrainheight_clear")
    reading()

    for n in range(1, options.cycles + 1):
        ksptest.section("map open %d" % n)
        live(before=True)
        ksptest.entry("clock", {"map": "open", "at": wall_clock()})
        ksptest.read("map_view", enabled=True)
        start = time.time()
        while time.time() - start < options.seconds:
            ksptest.wait(1)
            live()
        state = ksptest.call("get_state")
        vessel = state["vessel"]
        ksptest.entry("vessel", {"ut": state["ut"], "scene": state.get("scene"), "name": vessel.get("name"),
                                 "situation": vessel.get("situation"), "altitude": vessel.get("altitude"),
                                 "heightFromTerrain": vessel.get("heightFromTerrain"),
                                 "srfSpeed": vessel.get("srfSpeed")})
        ksptest.section("map closed %d" % n)
        ksptest.entry("clock", {"map": "closed", "at": wall_clock()})
        ksptest.read("map_view", enabled=False)
        reading()
    ksptest.finish(options)


def map_view_lines(raw):
    """The sections of the map view protocol, in order: dicts with section, ground (the record), vessel, digits, rest
    (seconds, or "not at rest"), live (the readings with the map open, the one before it first), clock (the time of
    day as the map was opened or closed), map (what map_view answered, or None)."""
    found = []
    for title, entries in ksptest.parse_log(raw):
        if title is None or title == "end":
            continue
        line = {"section": title, "ground": None, "vessel": None, "digits": None, "rest": None, "live": [],
                "clock": None, "map": None}
        for e in entries:
            data = e["data"] or {}
            if e["source"] == "terrainheight_record":
                line["ground"] = data
            elif e["source"] == "vessel":
                line["vessel"] = data
            elif e["source"] == "digits":
                line["digits"] = data.get("terrainheight")
            elif e["source"] == "rest":
                line["rest"] = "not at rest" if data.get("timeout") else data.get("seconds")
            elif e["source"] == "live":
                line["live"].append(data)
            elif e["source"] == "clock":
                line["clock"] = data.get("at")
            elif e["source"] == "map_view":
                line["map"] = data
        found.append(line)
    return found


def extract_map_view(raw, log):
    """Prints the Markdown of the map view protocol, from the raw log of play_map_view and the KSP.log of its session.
    First the tables the page shows: the deck under the rover (Difference, the collision surface minus the height KSP
    computes, in millimetres) before each opening of the map, while it is open and after it is closed; how far the
    rover moved while it was open; the spread over the readings. Then a section the page does not show, for the
    non-regression tests only: what KSP.log says, the lines of the KSC at logLevel = Debug by opening of the map, and
    each reading as it was read."""
    found = map_view_lines(raw)
    launched = next((l for l in found if l["section"] == "launched"), None)
    opens = [l for l in found if l["section"].startswith("map open ")]
    closes = {l["section"].split()[-1]: l for l in found if l["section"].startswith("map closed ")}

    def difference(record):
        a, b = value(record, "CollisionSurfaceMm"), value(record, "ComputedTerrainMm")
        return None if a is None or b is None else a - b

    def live_difference(d):
        return None if d.get("collision") is None or d.get("computed") is None else d["collision"] - d["computed"]

    def moved_mm(a, b):
        if not a or not b:
            return None
        return math.dist([a[k] for k in "xyz"], [b[k] for k in "xyz"]) * 1000.0

    at_launch = difference(launched["ground"]) if launched else None
    cycles = []
    for o in opens:
        n = o["section"].split()[-1]
        before = next((d for d in o["live"] if d.get("before")), None)
        during = [d for d in o["live"] if not d.get("before")]
        base = live_difference(before) if before else None
        values = [live_difference(d) for d in during if live_difference(d) is not None]
        moves = [moved_mm(before.get("position"), d.get("position")) for d in during] if before else []
        moves = [m for m in moves if m is not None]
        speeds = [d["srfSpeed"] for d in during if d.get("srfSpeed") is not None]
        closed = closes.get(n, {})
        after = difference(closed.get("ground"))
        cycles.append({"n": n, "base": base, "values": values, "moves": moves, "speeds": speeds, "after": after,
                       "open": o, "closed": closed,
                       "deck": max((abs(v - base) for v in values), default=None) if base is not None else None})

    print("## The deck under the rover (mm)")
    print()
    print(ksptest.table(["map", "before opening", "map open, lowest", "map open, highest", "map open, farthest from "
                         "before", "after closing", "after closing, from the launch"], [
        [c["n"], mm3(c["base"]), mm3(min(c["values"])) if c["values"] else "none",
         mm3(max(c["values"])) if c["values"] else "none", mm(c["deck"]), mm3(c["after"]),
         mm3(c["after"] - at_launch) if c["after"] is not None and at_launch is not None else "none"]
        for c in cycles]))
    print()

    print("## The rover with the map open")
    print()
    print(ksptest.table(["map", "readings", "farthest from where it lay (mm)", "highest speed (m/s)"], [
        [c["n"], len(c["values"]), mm(max(c["moves"])) if c["moves"] else "none",
         "%.4f" % max(c["speeds"]) if c["speeds"] else "none"] for c in cycles]))
    print()

    print("## Over the readings")
    print()
    rests = [at_launch] + [c["after"] for c in cycles]
    rests = [v for v in rests if v is not None]
    decks = [c["deck"] for c in cycles if c["deck"] is not None]
    moves = [m for c in cycles for m in c["moves"]]
    statics = [m for m in (re.match(KERBIN_STATIC, l) for l in ksptest.log_lines(log, KERBIN_STATIC)) if m]
    corrections = ["%.2f mm" % float(m.group(6)) for m in statics if m.group(4) == "KSC" and m.group(6)]
    print(ksptest.table(["what", "value"], [
        ["*Difference* at the launch", mm3(at_launch)],
        ["*Difference* at rest, spread over the launch and each closing",
         "%.3f mm" % spread(rests) if rests else "none"],
        ["the deck with the map open, farthest from before opening",
         "%.3f mm" % max(decks) if decks else "none"],
        ["the rover with the map open, farthest from where it lay", "%.3f mm" % max(moves) if moves else "none"],
        ["the KSC taken out of its sphere, corrected by (Debug)", "; ".join(corrections) or "none"]]))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    quits = ksptest.log_lines(log, QUITTING)
    quit_at = seconds_of_day(re.match(r"^\[\w+ ([\d:.]+)\]", quits[0]).group(1)) if quits else None

    def at(m):
        return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))

    ksc = [(at(m), m.group(5)) for m in statics if m.group(4) == "KSC"]
    in_flight = [k for k in ksc if quit_at is None or k[0] < quit_at]
    faults, quitting = faults_before_quitting(log)
    print(ksptest.table(["line", "count"], [
        ["Statics installed", len(ksptest.log_lines(log, STATICS_INSTALLED))],
        ["Kerbin: statics placed in double precision, first one 'KSC'", len(ksptest.log_lines(log, KERBIN_PLACED))],
        ["KSC out of its sphere (Debug), before the run quits KSP",
         sum(1 for _, w in in_flight if w.startswith("out"))],
        ["KSC back under its sphere (Debug), before the run quits KSP",
         sum(1 for _, w in in_flight if w.startswith("back"))],
        ["the run quits KSP", len(quits)],
        ["warnings of the Statics fix", len(ksptest.log_lines(log, STATICS_WARNING))],
        ["Exploded", len(ksptest.log_lines(log, r"\) Exploded!!"))],
        ["errors, before the run quits KSP", sum(1 for f in faults if f[0].startswith("[ERR "))],
        ["exceptions, before the run quits KSP", sum(1 for f in faults if f[0].startswith("[EXC "))],
        ["exceptions, but KSP Community Fixes ending the stock loader as KSP starts",
         sum(1 for f in faults if f[0].startswith("[EXC ") and not re.search(KSPCF_LOADER, f[0]))],
        ["errors and exceptions as KSP quits", quitting]]))
    print()
    print("### The KSC at Debug, by opening of the map")
    print()
    # The windows of time: from the launch to the first opening, then each opening to its closing, and each closing to
    # the next opening (the last one to the run quitting KSP).
    marks = [("launched", None)]
    for c in cycles:
        marks.append(("map open %s" % c["n"], c["open"]["clock"]))
        marks.append(("map closed %s" % c["n"], c["closed"].get("clock")))
    rows = []
    for i, (name, start) in enumerate(marks):
        begin = seconds_of_day(start) if start else None
        end_mark = marks[i + 1][1] if i + 1 < len(marks) else None
        end = seconds_of_day(end_mark) if end_mark else quit_at
        inside = [w for t, w in in_flight if (begin is None or t >= begin) and (end is None or t < end)]
        rows.append([name, sum(1 for w in inside if w.startswith("out")), sum(1 for w in inside if w.startswith("back"))])
    print(ksptest.table(["from", "KSC out of its sphere", "KSC back under its sphere"], rows))
    print()
    print("### Readings")
    print()
    print(ksptest.table(["section", "situation", "rest (s)", "*Difference* (mm)", "digits (s)", "map", "readings"], [
        [l["section"], (l["vessel"] or {}).get("situation") or "none", "—" if l["rest"] is None else l["rest"],
         mm3(difference(l["ground"])) if l["ground"] else "—",
         "—" if not l["ground"] else "none" if l["digits"] is None else l["digits"],
         "—" if l["map"] is None else ("open" if l["section"].startswith("map open") else "closed"),
         len([d for d in l["live"] if not d.get("before")])] for l in found]))
    print()
