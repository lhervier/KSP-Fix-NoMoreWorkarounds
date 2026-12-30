"""What the scripts of the pages of Damper Bounce share, on top of ksptest.py: the installs, the game and its saves,
the scenes, the gestures of the pages, the vessel sampled at every other physics step, the tables and the claims.

Four installs, one game: stock (without this mod) and fix (with it, as installed), and parallax-stock and parallax-fix,
the same with Parallax Continued and KSP-Mod-Bulldozer, whose blade the bulldozer carries (Bulldozer requires
Parallax). All play the sandbox game damper-bounce. This mod is checked whole: no install turns one of its fixes off.
With this mod, the pages set logLevel = Debug in its DamperBounce node, for KSP.log to tell each damper it bounds.

Six pages; the three of light vessels are played by lightvessels.py:

    heavy-rover     checked: a rover of 14 t on six TR-2L wheels at the end of trusses, loaded on Eve (stock, fix);
                    the bulldozer, the same with a blade in place of one of its ore tanks (parallax-stock,
                    parallax-fix)
    hinge-rover     checked: a base of 5 t on six TR-2L wheels, held up by its hinges on Eve, lowered onto its wheels
                    by its KAL-1000 played backwards; on stock, the same with its springs set by hand, the way a
                    player found to keep it on its wheels
    landing-leg     non-regression: Bill Kerman takes an LT-1 landing leg off a lander on Kerbin with the Place tool
                    of EVA construction, and sets it down alone, foot down
    light-probe     checked: a probe of 100 kg on three LT-05 legs launched onto the runway
    light-rover     checked: a rover of a quarter of a ton on four RoveMax S2 wheels, loaded on Eve
    tank-graze      checked: a probe on the runway swings an LT-2 leg on an F-12 servo against the side of a fuel
                    tank, ten trials

The saves of the landing leg, of the light rover and of the tank are shared with Fixed Tuning: they lie in
../../common/ (wheels.py). Step 5 and step 7 of _setup make the first two again, as damper-bounce-landing-leg-save-again
and damper-bounce-light-rover-eve-save-again.

What the scripts read: the vessel at every other physics step (sample_members): its horizontal speed over the ground,
its altitude, whether it touches the ground, and its parts; KSP.log, for the wheels the game damages,
the parts that explode, and what this mod writes.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import damperbounce
    from damperbounce import ksptest
"""
import argparse
import json
import math
import os
import re
import sys
import types

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "construction"))
import construction  # noqa: E402
from construction import read_markdown, first  # noqa: E402,F401
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
import wheels  # noqa: E402

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
GROUP_FOLDER = os.path.dirname(AUTOMATION)
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt",
            "parallax-stock": "mods-parallax-stock.txt", "parallax-fix": "mods-parallax-fix.txt"}
WITH_THIS_MOD = {"fix", "parallax-fix"}
GAME = "damper-bounce"
NODE = "DamperBounce"

# The pages, and their scenes: one save each.
HEAVY, HINGE, LEG = "heavy-rover", "hinge-rover", "landing-leg"
LIGHT_PROBE, LIGHT_ROVER, TANK = "light-probe", "light-rover", "tank-graze"
HEAVY_ROVER, BULLDOZER = "heavy-rover", "bulldozer"
HINGE_ROVER, BY_HAND = "hinge-rover", "hinge-rover-springs-by-hand"
LEG_SCENE = "landing-leg"
# Each scene's save made without this mod (the starting point), and the save step 2, 3... of _setup/setup.py makes
# from it with this mod, which every install loads. Those of the landing leg and of the light rover start from the
# saves shared with Fixed Tuning (wheels.py), and are made again under names of this group.
START = {scene: "damper-bounce-" + scene for scene in (HEAVY_ROVER, BULLDOZER, HINGE_ROVER, BY_HAND)}
START[LEG_SCENE] = wheels.LEG_START
START[LIGHT_ROVER] = wheels.ROVER_START
SAVE_AGAIN = {scene: START[scene] + "-save-again" for scene in START}
SAVE_AGAIN[LEG_SCENE] = "damper-bounce-landing-leg-save-again"
SAVE_AGAIN[LIGHT_ROVER] = "damper-bounce-light-rover-eve-save-again"
SCENE_OF = {save: scene for scene, save in SAVE_AGAIN.items()}
SCENE_OF[wheels.TANK_START] = TANK
FOLDERS = {HEAVY_ROVER: os.path.join(GROUP_FOLDER, "checking", HEAVY),
           BULLDOZER: os.path.join(GROUP_FOLDER, "checking", HEAVY),
           HINGE_ROVER: os.path.join(GROUP_FOLDER, "checking", HINGE),
           BY_HAND: os.path.join(GROUP_FOLDER, "checking", HINGE),
           LEG_SCENE: os.path.join(wheels.HERE, wheels.LEG_FOLDER),
           LIGHT_ROVER: os.path.join(wheels.HERE, wheels.ROVER_FOLDER)}
# The bulldozer's blade needs KSP-Mod-Bulldozer, which needs Parallax: its save is made again on parallax-fix, the
# others all on fix.
STEPS = [HEAVY_ROVER, HINGE_ROVER, BY_HAND, LEG_SCENE, BULLDOZER, LIGHT_ROVER]
SAVE_AGAIN_INSTALLS = {BULLDOZER: "parallax-fix"}
# The probe's craft, launched onto the runway.
PROBE_CRAFT = os.path.join(GROUP_FOLDER, "checking", LIGHT_PROBE, "damper-bounce-light-probe.craft")

PROVIDED = {GAME: [os.path.join(FOLDERS[scene], START[scene] + ".sfs.zip") for scene in STEPS]
            + [wheels.save_zip(wheels.TANK_FOLDER, wheels.TANK_START)]}
LIGHT = ("stock", "fix")
SAVES = {HEAVY: {"stock": [SAVE_AGAIN[HEAVY_ROVER]], "fix": [SAVE_AGAIN[HEAVY_ROVER]],
                 "parallax-stock": [SAVE_AGAIN[BULLDOZER]], "parallax-fix": [SAVE_AGAIN[BULLDOZER]]},
         # The springs set by hand only matter without this mod, which bounds the damper whatever the setting.
         HINGE: {"stock": [SAVE_AGAIN[HINGE_ROVER], SAVE_AGAIN[BY_HAND]], "fix": [SAVE_AGAIN[HINGE_ROVER]]},
         LEG: {"stock": [SAVE_AGAIN[LEG_SCENE]], "fix": [SAVE_AGAIN[LEG_SCENE]]},
         LIGHT_PROBE: {i: [] for i in LIGHT},
         LIGHT_ROVER: {i: [SAVE_AGAIN[LIGHT_ROVER]] for i in LIGHT},
         TANK: {i: [wheels.TANK_START] for i in LIGHT}}

GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME, crafts={LIGHT_PROBE: [PROBE_CRAFT]})

# The craft of each save, as the game names them, and their parts.
HEAVY_NAME, BULLDOZER_NAME = "SuspensionBounce Heavy Rover", "SuspensionBounce Bulldozer"
HINGE_NAME = "SuspensionBounce Hinge Rover"
LANDED = {HEAVY_ROVER: [(HEAVY_NAME, "26")], BULLDOZER: [(BULLDOZER_NAME, "26")],
          HINGE_ROVER: [(HINGE_NAME, "63")], BY_HAND: [(HINGE_NAME, "63")],
          LEG_SCENE: wheels.LEG_LANDED, LIGHT_ROVER: wheels.ROVER_LANDED}
# The KAL-1000 of the hinge rover, by persistent id (the same in both saves), and the indexes of its cycles: the
# second state of the direction plays backwards, the first of play/pause plays (their labels are in the language of
# the game).
CONTROLLER = 709423325
BACKWARDS, PLAYING = 1, 0
# The landing leg Bill takes off the lander and the camera then (wheels.py); the point of the window (1280 x 720, the
# settings of the tests) where he sets it down, on the ground in front of him.
LANDING_LEG = wheels.LANDING_LEG
LEG_CAMERA = wheels.LEG_CAMERA
GROUND_POINT = (530, 450)

# How long the vessel is sampled once it is let go: loaded (the rovers), lowered (the hinge rover), set down (the leg).
SECONDS = {HEAVY: 30, HINGE: 45, LEG: 60}
# The end of a run over which the vessel must lie still: the last seconds sampled.
LAST_SECONDS = {HEAVY: 10, HINGE: 15, LEG: 10}
# One sample every other physics step: 25 a second.
INTERVAL = 2
# The speed over the ground is horizontal: a rover settling into its suspensions as it loads, or lowered by its
# hinges, moves up or down at up to 0.9 m/s without going anywhere (2026-12-18).
# Not the height above the terrain: for a vessel other than the active one, heightFromTerrain reads its altitude above
# the sea once the game no longer sees it on the ground (the leg lying on its side, 2026-12-19); the rise is the
# altitude over that of the start.
SAMPLED = [("speed", "horizontalSrfSpeed"), ("altitude", "altitude"), ("landed", "Landed"), ("parts", "parts.Count")]
SAMPLES_FILE = "damper-bounce-samples.json"

# What KSP.log says: this mod once at startup, then at Debug each damper it bounds; the game, each wheel it damages
# and each part that explodes, and each load of a save.
LOG = [("Damper Bounce on", r"\[NMW/DamperBounce\] enabled True"),
       ("damper bounded", r"\[NMW/DamperBounce\] \[DEBUG\] Damper of .* limited to"),
       ("wheel damaged", r"and damaged wheel\."),
       ("exploded", r"Exploded!!"),
       ("initializing flight mode", r"initializing flight mode")]


# --- Setting up --------------------------------------------------------------------------------------------------

def setup_page(description, page):
    """The setup of a page: GROUP.setup_page, then, on an install with this mod, logLevel = Debug in its DamperBounce
    node. With --no-install too: the mods are those another page put."""
    GROUP.setup_page(description, page)
    if "--list-installs" in sys.argv[1:]:
        return
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--install")
    if parser.parse_known_args()[0].install in WITH_THIS_MOD:
        construction.set_log_level(ksptest.ksp_folder(), NODE)


# --- Playing -----------------------------------------------------------------------------------------------------

def load(folder, save, rest=True):
    """Loads save, the windows of the Diags hidden; with rest, waits until every craft lies still."""
    ksptest.read("load_save", folder=folder, save=save)
    ksptest.hide_diag_windows()
    if rest:
        ksptest.wait_for_rest(speed=0.005, least=10, most=120)


def sample(ksp, label, seconds, vessel=None):
    """Samples a vessel (the active one, or that of the id vessel) every other physics step for seconds: its
    horizontal speed over the ground, its altitude, whether it touches the ground, its parts. The table goes to the raw
    log under label; returns its rows."""
    if vessel is None:
        reads = [dict(type="FlightGlobals", member="ActiveVessel." + member, label=name) for name, member in SAMPLED]
    else:
        reads = [dict(type="Vessel", member=member, match="id=" + vessel, label=name) for name, member in SAMPLED]
    path = os.path.join(ksp, SAMPLES_FILE)
    ksptest.call("sample_members", reads=reads, every="physics", interval=INTERVAL, seconds=seconds, frames=5000,
                 path=path)
    with open(path, encoding="utf-8") as f:
        table = json.load(f)
    os.remove(path)
    ksptest.entry("samples", {"label": label, "columns": table["columns"], "rows": table["rows"]})
    return table["rows"]


def play_loaded(ksp, folder, save, scene):
    """A rover loaded, sampled from the moment physics runs."""
    load(folder, save, rest=False)
    sample(ksp, scene, SECONDS[HEAVY])
    ksptest.read("list_vessels", loaded=True)


def cycle_to(part, field, value):
    """Clicks a cycle of the part's open window until it shows the state of index value."""
    for _ in range(4):
        items = ksptest.call("read_part_menus")
        shown = next((i for w in items if w["part"] == part for i in w["items"] if i.get("name") == field), None)
        if shown is None:
            raise SystemExit("the window of part %d shows no %s" % (part, field))
        if shown["value"] == value:
            return
        ksptest.call("click_part_menu_field", part=part, field=field)
    raise SystemExit("%s of part %d does not reach state %d" % (field, part, value))


def play_hinges(ksp, folder, save, scene):
    """The hinge rover loaded and left to come to rest on its hinges, then lowered onto its wheels as a player does,
    from the window of its KAL-1000: play speed 100 %, direction backwards, play; sampled from that click."""
    ksptest.read("load_save", folder=folder, save=save)
    ksptest.hide_diag_windows()
    ksptest.wait_for_rest(speed=0.02, least=5, most=60)
    ksptest.call("part_menu", action="open", part=CONTROLLER)
    ksptest.call("set_part_menu_value", part=CONTROLLER, field="sequencePlaySpeed", value=100)
    cycle_to(CONTROLLER, "sequenceDirectionIndex", BACKWARDS)
    cycle_to(CONTROLLER, "sequencePlayingIndex", PLAYING)
    ksptest.read("read_part_menus")
    sample(ksp, scene, SECONDS[HINGE])
    ksptest.call("part_menu", action="close")
    ksptest.read("list_vessels", loaded=True)


def play_leg(ksp, folder, save, scene):
    """Bill takes the leg off the lander with the Place tool, as a player does: the leg clicked where the game shows
    it, the pointer moved onto the ground in front of him, a click there. The leg, now a vessel of its own, sampled from
    that click; the craft listed before and after."""
    load(folder, save)
    ksptest.call("set_camera", **LEG_CAMERA)
    construction.open_tool("place")
    before = {v["id"] for v in ksptest.read("list_vessels", loaded=True)}
    construction.select(LANDING_LEG, aside=GROUND_POINT)
    ksptest.wait(1)
    ksptest.call("mouse_click", x=GROUND_POINT[0], y=GROUND_POINT[1])
    placed = [v for v in ksptest.read("list_vessels", loaded=True) if v["id"] not in before]
    if len(placed) != 1:
        raise SystemExit("the leg set down is not a vessel of its own: %d new vessel(s)" % len(placed))
    ksptest.entry("leg", {"id": placed[0]["id"], "name": placed[0]["name"],
                          "surfacePosition": placed[0].get("surfacePosition")})
    sample(ksp, scene, SECONDS[LEG], vessel=placed[0]["id"])
    ksptest.read("list_vessels", loaded=True)
    construction.close_panel()


PLAY = {HEAVY_ROVER: play_loaded, BULLDOZER: play_loaded, HINGE_ROVER: play_hinges, BY_HAND: play_hinges,
        LEG_SCENE: play_leg}


def run_main(description, page):
    """The main of a page's run.py: each save of the page for the install, in turn."""
    options = GROUP.run_arguments(description, page).parse_args()
    ksp = ksptest.begin(options)
    folder = GROUP.folder(options)
    ksptest.open_game(folder)
    for save in GROUP.saves[page][options.install]:
        scene = SCENE_OF[save]
        ksptest.section(scene)
        PLAY[scene](ksp, folder, save, scene)
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

def speed(value):
    """A speed in m/s, or in mm/s below 0.1 m/s."""
    if value is None:
        return "none"
    return "%.2f m/s" % value if value >= 0.1 else "%.2f mm/s" % (value * 1000)


def summary(data, last):
    """What a table of samples says: its rows, the top speed, the share of samples off the ground, the top speed over
    the last seconds, the highest the vessel rose over its altitude at the start, and the parts at the start and the
    end."""
    columns, rows = data["columns"], data["rows"]
    at = {name: columns.index(name) for name in columns}

    def values(name, kept=rows):
        return [r[at[name]] for r in kept if isinstance(r[at[name]], (int, float))]

    times = values("time")
    end = (times[-1] - last) if times else 0
    tail = [r for r in rows if isinstance(r[at["time"]], (int, float)) and r[at["time"]] >= end]
    landed = [r[at["landed"]] for r in rows if isinstance(r[at["landed"]], bool)]
    # The rise counts from 0.1 s on: the first samples of a vessel just made, one or two, may read it where the game
    # made it, before its first physics step.
    later = [r for r in rows if isinstance(r[at["time"]], (int, float)) and r[at["time"]] - times[0] >= 0.1]
    speeds, altitudes, parts = values("speed"), values("altitude", later), values("parts")
    return dict(samples=len(rows), seconds=times[-1] - times[0] if times else 0,
                top=max(speeds) if speeds else None,
                off=(100.0 * landed.count(False) / len(landed)) if landed else None,
                tail=max(values("speed", tail)) if tail else None,
                high=max(altitudes) - altitudes[0] if altitudes else None,
                parts=(parts[0], parts[-1]) if parts else None)


def samples(sections):
    """The tables of samples of a run: {label: data}."""
    return {e["data"]["label"]: e["data"] for _, es in sections for e in es if e["source"] == "samples"}


TITLES = {HEAVY_ROVER: "The heavy rover", BULLDOZER: "The bulldozer", HINGE_ROVER: "The hinge rover",
          BY_HAND: "The hinge rover, its springs set by hand", LEG_SCENE: "The landing leg"}


def print_runs(found, page):
    """The table the page shows: one row per scene played."""
    rows = []
    for scene, data in found.items():
        s = summary(data, LAST_SECONDS[page])
        parts = "none" if s["parts"] is None else "%d of %d" % (s["parts"][1], s["parts"][0])
        rows.append([TITLES[scene], speed(s["top"]), "none" if s["off"] is None else "%.0f %%" % s["off"],
                     speed(s["tail"]), "none" if s["high"] is None else "%.2f m" % s["high"], parts])
    print(ksptest.table(["", "top speed", "off the ground", "top speed, last %d s" % LAST_SECONDS[page],
                         "highest rise", "parts"], rows))


def leg_moved(sections):
    """How far the leg ended from where it was when it became a vessel of its own, in metres."""
    entries = [e for _, es in sections for e in es]
    leg = next((e["data"] for e in entries if e["source"] == "leg"), None)
    if not leg or not leg.get("surfacePosition"):
        return None
    lists = [e["data"] for e in entries if e["source"] == "list_vessels"]
    last = next((v for v in lists[-1] if v["id"] == leg["id"]), None) if lists else None
    if not last or not last.get("surfacePosition"):
        return None
    return math.dist([leg["surfacePosition"][k] for k in "xyz"], [last["surfacePosition"][k] for k in "xyz"])


def extract(raw, log, page):
    """The Markdown of a run of page: the table the page shows, then a section the page does not show, for the
    validation (validate.py reads every table)."""
    sections = ksptest.parse_log(raw)
    found = {scene: data for scene, data in samples(sections).items()}
    print("## %s" % ("The leg set down" if page == LEG else "The vessel, once let go"))
    print()
    print_runs(found, page)
    if page == LEG:
        moved = leg_moved(sections)
        print()
        print("## Where the leg ended")
        print()
        print(ksptest.table(["from where it was set down"], [["none" if moved is None else "%.2f m" % moved]]))
    print()
    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in LOG]))
    print()
    print("### Samples")
    print()
    print(ksptest.table(["scene", "samples", "seconds"], [
        [scene, s["samples"], "%.1f" % s["seconds"]] for scene, s in
        ((scene, summary(data, LAST_SECONDS[page])) for scene, data in found.items())]))
    entries = [e for _, es in sections for e in es]
    menus = [e["data"] for e in entries if e["source"] == "read_part_menus"]
    if menus:
        print()
        print("### The KAL-1000")
        print()
        rows = []
        for windows in menus:
            items = {i.get("name"): i for w in windows if w["part"] == CONTROLLER for i in w["items"]}
            rows.append([items.get(n, {}).get("value", "none") for n in
                         ("sequencePlaySpeed", "sequenceDirectionIndex", "sequencePlayingIndex")])
        print(ksptest.table(["play speed", "direction", "playing"], rows))


def extract_main(page):
    """The main of a page's extract.py: argv is <raw log> <KSP.log>."""
    extract(sys.argv[1], sys.argv[2], page)


# --- Validating --------------------------------------------------------------------------------------------------

def runs(tables, page):
    """The rows of the table the page shows, by title, their numbers read: top, off, tail, high, parts (kept, all)."""
    title = "The leg set down" if page == LEG else "The vessel, once let go"
    found = {}
    for row in tables.get(title, [[]])[0]:
        values = list(row.values())

        def metres(cell):
            number = first(cell)
            return None if number is None else number / 1000 if "mm/s" in cell else number

        parts = re.match(r"(\d+) of (\d+)", values[5] or "")
        found[values[0]] = dict(top=metres(values[1]), off=first(values[2]), tail=metres(values[3]),
                                high=first(values[4]), parts=(int(parts.group(1)), int(parts.group(2)))
                                if parts else None, cells=row)
    return found


def check_common(checks, tables, install, page, loads, bounded_min):
    """The claims of every page that do not depend on what this mod promises: every save loaded and sampled for as
    long as asked; and, with this mod, its lines in KSP.log: on, at least bounded_min dampers bounded."""
    fixed = install in WITH_THIS_MOD
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Damper Bounce on %s time(s)" % wanted, log.get("Damper Bounce on") == wanted,
                 fix=fixed, detail=log.get("Damper Bounce on", "not read"))
    checks.check("KSP.log: %d load(s) of a save" % loads, log.get("initializing flight mode") == str(loads),
                 detail=log.get("initializing flight mode", "not read"))
    sampled = tables.get("Samples", [[]])[0]
    short = [r["scene"] for r in sampled if (ksptest.number(r["seconds"]) or 0) < SECONDS[page] * 0.8
             or (ksptest.number(r["samples"]) or 0) < SECONDS[page] * 50 / INTERVAL * 0.6]
    checks.check("%d scene(s) sampled for %d s each" % (loads, SECONDS[page]), len(sampled) == loads and not short,
                 detail="; ".join("%s: %s samples over %s s" % (r["scene"], r["samples"], r["seconds"])
                                  for r in sampled))
    if fixed:
        bounded = ksptest.number(log.get("damper bounded"))
        checks.check("KSP.log: this mod bounded %d damper(s) at least" % bounded_min,
                     bounded is not None and bounded >= bounded_min, fix=True,
                     detail=log.get("damper bounded", "not read"))
    return log


def check_parts(checks, row, title):
    """Every part of the vessel kept to the end."""
    parts = row["parts"]
    checks.check("%s: every part kept" % title, parts is not None and parts[0] == parts[1],
                 detail=row["cells"].get("parts", "not read"))


# --- The save made again with this mod (_setup/, construction.py) -------------------------------------------------

SAVED_CLAIM = "the save holds the craft of the save it started from, landed"
TUNING = wheels.TUNING
strip_tuning = wheels.strip_tuning
terrain_module = wheels.terrain_module
read_scene = wheels.read_scene
extract_scene = wheels.extract_scene
in_save = wheels.in_save
read_files = wheels.read_files
extract_files = wheels.extract_files
check_files = wheels.check_files


def check_scene(checks, tables, page):
    """Every craft of the save loaded."""
    loaded = sorted(r["vessel"] for r in tables.get("Saved again with this mod", [[]])[0])
    checks.check("every craft of the save loaded", loaded == sorted(name for name, _ in LANDED[page]),
                 detail=", ".join(loaded))


def saved_wanted(page):
    """The landed craft of the save."""
    return LANDED[page]
