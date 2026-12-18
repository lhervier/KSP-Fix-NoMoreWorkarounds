"""What the scripts of the pages of Ground Anchor share, on top of ksptest.py: the installs, the game and its saves,
the scenes, and the gestures of the pages: a ground anchor deployed from a kerbal's inventory, a battery attached on
top of it, the anchor read by two KSP Diags, the game saved and loaded again.

Two installs, one game: stock (without this mod) and fix (with it, as installed), both playing the sandbox game
ground-anchor. This mod is checked whole: no install turns one of its fixes off. With this mod, the pages set
logLevel = Debug in its GroundAnchor node, for KSP.log to tell each anchor it freezes as it is unpacked.

Three pages:

    anchoring                     checked: on the desert of Kerbin, Bill Kerman deploys the anchor of his inventory,
                                  alone, then, from the save again, with a battery of the rover on top of it; each
                                  saved and loaded twice
    below-50-frames-per-second    checked: on the Desert Airfield, a base already deployed (an anchor and a battery)
                                  loaded ten times, KSP capped at 30 frames per second
    an-anchor-on-a-static         non-regression: on the runway of the KSC, then on that of the Desert Airfield, Bill
                                  takes the two anchors of the rover's cabin, deploys one alone and one under a
                                  battery, and the game is saved and loaded three times

The gestures are a player's: an anchor goes from the cabin to Bill's inventory through the construction panel, by
clicks on their slots; Bill walks away from the rover, the part action window of Bill opened, its deploy icon
clicked, and the anchor deployed as the jump key does (deploy_ground_part: never the Place tool, whose anchor is
never riveted); the battery taken off the rover and set on top of the anchor with the Place tool, by clicks.

What the scripts read, the anchor as target: KSP Diag - Landed Vessel (Settled: the distance from the centre of
Kerbin to the anchor's origin; On rails, where the load put it; Moved, the difference) and KSP Diag - Terrain Height
(Ground under craft: the collider of the ground or the static under the anchor, above sea level). The height of the
anchor above what it stands on: Settled, less the radius of Kerbin, less Ground under craft.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import groundanchor
    from groundanchor import ksptest
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import construction  # noqa: E402
from construction import (WITH_THIS_MOD, THIS_MOD_SETTINGS, terrain_module, close_panel,  # noqa: E402,F401
                          read_markdown, first)

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
GROUP_FOLDER = os.path.dirname(AUTOMATION)
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt"}
GAME = "ground-anchor"

# The pages, and the scenes of the non-regression page: one save each.
ANCHORING, BELOW_50, STATIC = "anchoring", "below-50-frames-per-second", "an-anchor-on-a-static"
RUNWAY, DESERT = "static-runway", "static-desert-airfield"
STATIC_SCENES = [RUNWAY, DESERT]
# Each scene's save made by hand on stock (the starting point), and the save step 2, 3... of _setup/setup.py makes
# from it with this mod, which both installs load.
START = {ANCHORING: "ground-anchor-anchoring", BELOW_50: "ground-anchor-below-50-frames-per-second",
         RUNWAY: "ground-anchor-static-runway", DESERT: "ground-anchor-static-desert-airfield"}
SAVE_AGAIN = {scene: START[scene] + "-save-again" for scene in START}
FOLDERS = {ANCHORING: os.path.join(GROUP_FOLDER, "checking", ANCHORING),
           BELOW_50: os.path.join(GROUP_FOLDER, "checking", BELOW_50),
           RUNWAY: os.path.join(GROUP_FOLDER, "non-regression", "stock", STATIC),
           DESERT: os.path.join(GROUP_FOLDER, "non-regression", "stock", STATIC)}
# The save each run writes, and loads again: in the game only.
EDITED = "ground-anchor-edited"

PROVIDED = {GAME: [os.path.join(FOLDERS[scene], START[scene] + ".sfs.zip") for scene in START]}
SAVES = {ANCHORING: {i: [SAVE_AGAIN[ANCHORING]] for i in INSTALLS},
         BELOW_50: {i: [SAVE_AGAIN[BELOW_50]] for i in INSTALLS},
         STATIC: {i: [SAVE_AGAIN[scene] for scene in STATIC_SCENES] for i in INSTALLS}}
# Below 50 frames per second: KSP capped at 30 (Frame Limit), vertical sync off, which Unity would follow instead.
SETTINGS = {BELOW_50: {"FRAMERATE_LIMIT": 30, "SYNC_VBL": 0}}

GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME, settings=SETTINGS)

# Every scene lies on Kerbin.
KERBIN_RADIUS_MM = 600000000.0

# The scenes where Bill deploys anchors, by persistent id (list_parts): Bill, the cabin of the rover that holds the
# anchors (none: Bill holds his), the battery of the rover the base takes, and the heading that leads Bill away from
# the rover (from the positions of the save): the anchor shows in front of him, and touching the rover, it would be
# refused.
SCENES = {
    ANCHORING: dict(kerbal=2189043380, cabin=None, battery=3798241833, away=293),
    RUNWAY: dict(kerbal=3936468250, cabin=4275937901, battery=3798241833, away=270),
    DESERT: dict(kerbal=1761510543, cabin=3625464916, battery=826305861, away=180),
}
# How far Bill walks before each anchor, from where he took it by the rover: away from the rover first, then aside,
# for the second anchor of a scene to stand clear of the first.
WALKS = [(0, 3), (-90, 3)]
# The base of below-50-frames-per-second, by vessel id (list_vessels): its anchor, with a battery on top.
BASE = "a532bd19-b0e5-4eaf-aec8-8e3918f38d89"

ANCHOR_NAME = "groundAnchor"
BATTERY_NAME = "ksp.r.largeBatteryPack"
# The camera once a save is loaded, around Bill: the rover's battery and the anchors in view.
CAMERA = dict(distance=7, heading=0, pitch=35)
# The top of an inventory slot of the construction panel lies under the mask of the time warp's "to sunrise" button,
# which takes the click: the slot is clicked this many pixels below its middle (lone-parts).
SLOT_BELOW_MIDDLE = 22
# The deploy icon of a slot of a part action window's inventory, from the middle of the slot.
DEPLOY_ICON = (25, 26)
# The battery is set down at this share of the anchor's height on screen, from its top: on its top face, from a
# camera high above it as from one low beside it (12 px below its top, the battery fell beside an anchor seen from
# above, 2026-12-18).
ANCHOR_TOP_SHARE = 0.4
# The cameras frame() tries, and how much of the battery and of the anchor must show.
FRAME_DISTANCES = (8, 11)
BATTERY_SHOWN, ANCHOR_SHOWN = 0.3, 0.5
# How many times the anchoring and the non-regression scenes are saved and loaded again; how many loads in all
# below 50 frames per second.
ANCHORING_LOADS, STATIC_LOADS, BELOW_50_LOADS = 2, 3, 10

# What this mod writes in KSP.log about this fix: once at startup, once when it lowers the anchor's collider, then
# at Debug, each anchor it freezes as it is unpacked.
LOG = [("Ground Anchor on", r"\[NMW/GroundAnchor\] enabled True"),
       ("model fix", r"\[NMW/GroundAnchor\] Ground anchor model fix: the anchor's collider lowered by"),
       ("frozen as it is unpacked", r"\[NMW/GroundAnchor\] \[DEBUG\] Ground anchor rivet fix: .* frozen as it is "
                                    r"unpacked"),
       ("Moving Vessel", r"ground contact! - error\. Moving Vessel"),
       ("initializing flight mode", r"initializing flight mode")]

# --- Setting up --------------------------------------------------------------------------------------------------


def setup_page(description, page):
    """The setup of a page: GROUP.setup_page, then, on an install with this mod, logLevel = Debug in its GroundAnchor
    node."""
    construction.setup_page(GROUP, description, page, "GroundAnchor")


# --- Playing -----------------------------------------------------------------------------------------------------

def rest(least, most):
    """Waits until every loaded craft but the rover lies still. On stock, the rover of anchoring may creep at a load,
    its wheels sliding at 8 mm/s for minutes (2026-12-18): it plays no part in what the pages measure."""
    ids = [v["id"] for v in ksptest.call("list_vessels", loaded=True) if not v["name"].startswith("Diag3-Rover")]
    ksptest.wait_for_rest(speed=0.005, least=least, most=most, ids=ids)


def load(folder, save):
    """Loads save, the tables of both Diags cleared and their windows hidden, waits until every craft but the rover
    lies still, and turns the camera around Bill."""
    ksptest.read("load_save", folder=folder, save=save)
    ksptest.call("landedvessel_clear")
    ksptest.call("terrainheight_clear")
    ksptest.hide_diag_windows()
    rest(10, 120)
    ksptest.call("set_camera", **CAMERA)


def read_anchor(vessel, label, reading):
    """Reads an anchor with both Diags, the anchor as target: one entry "anchor" in the raw log, with label (which
    anchor), reading (when) and both records."""
    ksptest.call("set_target", vessel=vessel)
    # Both instruments read their target once per frame.
    ksptest.wait(0.5)
    landed = ksptest.call("landedvessel_record")
    terrain = ksptest.call("terrainheight_record")
    ksptest.call("set_target")
    ksptest.entry("anchor", {"label": label, "reading": reading, "vessel": vessel, "landed": landed,
                             "terrain": terrain})


def inventory(where, part):
    """The inventory shown at where (constructionPanel or partMenu) whose owner is the part part, or None."""
    return next((i for i in ksptest.call("read_inventories").get("inventories", [])
                 if i.get("where") == where and (i.get("part") or {}).get("id") == part), None)


def held():
    """The name of the part the mouse holds, or None."""
    return (ksptest.call("read_inventories").get("held") or {}).get("part")


def take_anchor(scene):
    """Moves an anchor from the cabin's inventory to Bill's, in the construction panel, as a player does: a click on
    the slot of the cabin that holds one, then on an empty slot of Bill's; the panel closed again. The slots are
    found by the part their inventory belongs to: with this mod, the panel is lower, and lists its inventories in
    another order. One entry "take" in the raw log; stops when the anchor does not reach Bill's inventory."""
    kerbal, cabin = SCENES[scene]["kerbal"], SCENES[scene]["cabin"]
    ksptest.call("construction_tool", panel="open", tool="place")
    ksptest.wait(0.5)
    source = inventory("constructionPanel", cabin)
    slot = next((s for s in (source or {}).get("slots", []) if s.get("part") == ANCHOR_NAME), None)
    if slot is None:
        raise SystemExit("the construction panel shows no anchor in the cabin's inventory")
    ksptest.call("mouse_click", x=slot["x"], y=slot["y"] + SLOT_BELOW_MIDDLE)
    ksptest.wait(0.5)
    taken = held()
    target = inventory("constructionPanel", kerbal)
    empty = next((s for s in (target or {}).get("slots", []) if s.get("empty")), None)
    if taken != ANCHOR_NAME or empty is None:
        raise SystemExit("the mouse holds %s, Bill's inventory %s an empty slot"
                         % (taken, "shows" if empty else "does not show"))
    ksptest.call("mouse_click", x=empty["x"], y=empty["y"] + SLOT_BELOW_MIDDLE)
    ksptest.wait(0.5)
    stored = [s.get("part") for s in (inventory("constructionPanel", kerbal) or {}).get("slots", [])]
    ksptest.entry("take", {"from": slot["slot"], "to": empty["slot"], "held": taken, "kerbal": stored})
    close_panel()
    if ANCHOR_NAME not in stored:
        raise SystemExit("the anchor did not reach Bill's inventory: %s" % stored)


def deploy(scene, walk):
    """Bill walks walk = (degrees from the heading away from the rover, metres), then deploys the anchor of his
    inventory, as a player does: his part action window opened, its inventory expanded when shown collapsed, the
    deploy icon of the anchor's slot clicked, then the jump key (deploy_ground_part, which waits until the anchor is
    riveted). Returns the id of the anchor's vessel and the persistent id of the anchor; entries "walk" and
    "deploy_ground_part" in the raw log."""
    kerbal = SCENES[scene]["kerbal"]
    turn, metres = walk
    ksptest.read("walk", heading=(SCENES[scene]["away"] + turn) % 360, distance=metres)
    ksptest.call("part_menu", action="open", part=kerbal)
    window = None
    for _ in range(2):
        window = inventory("partMenu", kerbal)
        if window is None or not window.get("collapsed"):
            break
        ksptest.call("mouse_click", x=window["expand"]["x"], y=window["expand"]["y"])
        ksptest.wait(0.3)
    slot = next((s for s in (window or {}).get("slots", []) if s.get("part") == ANCHOR_NAME), None)
    if slot is None or window.get("collapsed"):
        raise SystemExit("Bill's part action window shows no anchor to deploy")
    ksptest.call("mouse_click", x=slot["x"] + DEPLOY_ICON[0], y=slot["y"] + DEPLOY_ICON[1])
    # The anchor shows in front of Bill once fully created.
    ksptest.wait(2)
    deployed = ksptest.read("deploy_ground_part")
    ksptest.call("part_menu", action="close")
    rest(5, 60)
    part = ksptest.call("list_parts", vessel=deployed["id"], brief=True)[0]["id"]
    return deployed["id"], part


def frame(battery, anchor):
    """Turns the camera around Bill until both the battery and the anchor show: the battery on the rover's side
    facing the camera, which a single heading cannot promise for every scene. Tries every heading in steps of 30
    degrees, at each distance of FRAME_DISTANCES, and keeps the first where the battery shows for BATTERY_SHOWN and
    the anchor for ANCHOR_SHOWN at least. Returns where locate_part sees both; stops when no camera shows them."""
    for distance in FRAME_DISTANCES:
        for heading in range(0, 360, 30):
            ksptest.call("set_camera", distance=distance, heading=heading, pitch=CAMERA["pitch"])
            seen = ksptest.call("locate_part", part=battery)
            if seen["shown"] < BATTERY_SHOWN or not seen.get("point"):
                continue
            target = ksptest.call("locate_part", part=anchor)
            if target["shown"] >= ANCHOR_SHOWN and target.get("rect"):
                ksptest.entry("frame", {"distance": distance, "heading": heading, "battery": seen["shown"],
                                        "anchor": target["shown"]})
                return seen, target
    raise SystemExit("no camera around Bill shows both the battery and the anchor")


def attach_battery(scene, vessel, anchor):
    """Takes the battery off the rover and sets it on top of the anchor with the Place tool, as a player does: the
    camera turned until both show (frame), a click on the battery where locate_part says the game sees the pointer
    over it, the pointer moved to the top of the anchor in two steps (the part follows it once it moves), and a
    click there once the game has had a second to show where the battery would go: right after the move, the click
    let the battery go nowhere (2026-12-18); clicked again, a little aside, when it did not take. One entry "battery"
    in the raw log; stops when the anchor's vessel does not end with two parts."""
    battery = SCENES[scene]["battery"]
    ksptest.call("construction_tool", panel="open", tool="place")
    ksptest.wait(0.5)
    seen, target = frame(battery, anchor)
    start = (seen["point"]["x"], seen["point"]["y"])
    ksptest.call("mouse_click", x=start[0], y=start[1])
    ksptest.wait(0.5)
    selected = ksptest.call("construction_tool")["selectedPart"]
    if selected != battery:
        raise SystemExit("clicked the battery, selected %s" % selected)
    rect = target["rect"]
    spot = (rect["x"] + rect["width"] / 2, rect["y"] + rect["height"] * ANCHOR_TOP_SHARE)
    for share in (0.5, 1.0):
        ksptest.call("mouse_move", x=start[0] + (spot[0] - start[0]) * share, y=start[1] + (spot[1] - start[1]) * share)
        ksptest.wait(0.3)
    placed, tries = False, 0
    for tries, aside in enumerate((0, 3, -3), 1):
        point = (spot[0] + aside, spot[1])
        ksptest.call("mouse_move", x=point[0], y=point[1])
        ksptest.wait(1)
        ksptest.call("mouse_click", x=point[0], y=point[1])
        ksptest.wait(1)
        placed = ksptest.call("construction_tool")["selectedPart"] is None
        if placed:
            break
    close_panel()
    rest(5, 60)
    parts = [p["name"] for p in ksptest.call("list_parts", vessel=vessel, brief=True)]
    ksptest.entry("battery", {"battery": battery, "spot": spot, "placed": placed, "tries": tries, "parts": parts})
    if parts != [ANCHOR_NAME, BATTERY_NAME]:
        raise SystemExit("the battery is not on the anchor: its vessel holds %s" % parts)


def save_and_load(folder):
    """Saves the game as EDITED, then loads that save."""
    ksptest.save_game(folder, EDITED)
    load(folder, EDITED)


def frame_rate():
    """The frame rate measured over two seconds, written to the raw log (entry "frame rate")."""
    def now():
        return (ksptest.call("get_member", type="UnityEngine.Time", member="frameCount")["value"],
                ksptest.call("get_member", type="UnityEngine.Time", member="realtimeSinceStartup")["value"])
    frames, seconds = now()
    ksptest.wait(2)
    frames2, seconds2 = now()
    fps = (frames2 - frames) / (seconds2 - seconds)
    ksptest.entry("frame rate", {"fps": round(fps, 1)})


def play_anchoring(options):
    """Anchoring: for each case, the anchor alone then the anchor with a battery, the save loaded, the anchor
    deployed (and the battery set on it), read, then saved and loaded ANCHORING_LOADS times, read after each."""
    save, = SAVES[ANCHORING][options.install]
    folder = GROUP.folder(options)
    ksptest.begin(options)
    ksptest.open_game(folder)
    for case in ("alone", "with a battery"):
        ksptest.section("%s: deployed" % case)
        load(folder, save)
        vessel, anchor = deploy(ANCHORING, WALKS[0])
        if case != "alone":
            attach_battery(ANCHORING, vessel, anchor)
        read_anchor(vessel, case, "deployed")
        for n in range(1, ANCHORING_LOADS + 1):
            ksptest.section("%s: load %d" % (case, n))
            save_and_load(folder)
            read_anchor(vessel, case, "load %d" % n)
    ksptest.finish(options)


def play_below_50(options):
    """Below 50 frames per second: the save loaded, the frame rate measured, the base read; then saved and loaded
    again, read after each load, BELOW_50_LOADS loads in all."""
    save, = SAVES[BELOW_50][options.install]
    folder = GROUP.folder(options)
    ksptest.begin(options)
    ksptest.open_game(folder)
    ksptest.section("load 1")
    load(folder, save)
    frame_rate()
    read_anchor(BASE, "base", "load 1")
    for n in range(2, BELOW_50_LOADS + 1):
        ksptest.section("load %d" % n)
        save_and_load(folder)
        read_anchor(BASE, "base", "load %d" % n)
    ksptest.finish(options)


def play_static(options):
    """The anchor on a static: for each runway, the save loaded, an anchor taken from the cabin and deployed alone,
    the second taken and deployed aside, the battery set on it, both read; then saved and loaded STATIC_LOADS times,
    both read after each."""
    folder = GROUP.folder(options)
    ksptest.begin(options)
    ksptest.open_game(folder)
    for scene, save in zip(STATIC_SCENES, SAVES[STATIC][options.install]):
        ksptest.section("%s: deployed" % scene)
        load(folder, save)
        anchors = []
        for walk in WALKS:
            take_anchor(scene)
            anchors.append(deploy(scene, walk))
            # Back by the rover: Bill's inventory holds one anchor (40 L of 40), and with this mod, the construction
            # panel showed the cabin no more 3 m away (2026-12-18).
            ksptest.read("walk", heading=(SCENES[scene]["away"] + walk[0] + 180) % 360, distance=walk[1])
        attach_battery(scene, *anchors[1])
        labels = ["alone", "with a battery"]
        for label, (vessel, _) in zip(labels, anchors):
            read_anchor(vessel, label, "deployed")
        for n in range(1, STATIC_LOADS + 1):
            ksptest.section("%s: load %d" % (scene, n))
            save_and_load(folder)
            for label, (vessel, _) in zip(labels, anchors):
                read_anchor(vessel, label, "load %d" % n)
    ksptest.finish(options)


PLAY = {ANCHORING: play_anchoring, BELOW_50: play_below_50, STATIC: play_static}


def run_main(description, page):
    """The main of a page's run.py."""
    options = GROUP.run_arguments(description, page).parse_args()
    PLAY[page](options)


# --- Extracting --------------------------------------------------------------------------------------------------

def mm(value, digits=1):
    """Millimetres with their sign, to digits decimals; a value that rounds to zero reads +0.0, not -0.0."""
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return "none"
    return format(0.0 if round(value, digits) == 0 else value, "+,.%df" % digits)


def anchors(sections, prefix=""):
    """The readings of the anchors in the sections whose title starts with prefix, in order: dicts with label,
    reading, moved, settled, ground (millimetres) and height (above what it stands on, millimetres)."""
    found = []
    for title, entries in sections:
        if title is None or not title.startswith(prefix):
            continue
        for e in entries:
            if e["source"] != "anchor":
                continue
            d = e["data"]
            landed, terrain = d.get("landed") or {}, d.get("terrain") or {}
            settled, ground = landed.get("SettledMm"), terrain.get("CollisionSurfaceMm")
            height = None if settled is None or ground is None else settled - KERBIN_RADIUS_MM - ground
            found.append(dict(label=d["label"], reading=d["reading"], moved=landed.get("MovedMm"), settled=settled,
                              ground=ground, height=height))
    return found


def print_heights(readings, digits=1):
    """The table of the heights of anchors above what they stand on, one row per reading, one column per anchor."""
    labels = list(dict.fromkeys(r["label"] for r in readings))
    order = list(dict.fromkeys(r["reading"] for r in readings))
    by = {(r["label"], r["reading"]): r for r in readings}
    print(ksptest.table([""] + labels, [[reading] + [mm((by.get((label, reading)) or {}).get("height"), digits)
                                                     for label in labels] for reading in order]))


def print_common(sections, log):
    """The section the page does not show: KSP.log, the waits, the walks, the deployments, the batteries."""
    entries = [e for _, es in sections for e in es]
    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in LOG]))
    print()
    print("### Rest")
    print()
    rows = []
    for title, es in sections:
        rest = [e["data"] for e in es if e["source"] == "rest"]
        if rest:
            rows.append([title, max("none" if r.get("timeout") else r["seconds"] for r in rest)])
    print(ksptest.table(["section", "seconds"], rows))
    print()
    print("### Deployed")
    print()
    print(ksptest.table(["anchor", "vessel"], [[n + 1, e["data"]["id"]] for n, e in
                                               enumerate(e for e in entries if e["source"] == "deploy_ground_part")]))
    print()
    print("### Taken from the cabin")
    print()
    print(ksptest.table(["held", "Bill's inventory"], [
        [e["data"]["held"], ", ".join(str(p) for p in e["data"]["kerbal"])] for e in entries if e["source"] == "take"]))
    print()
    print("### Battery")
    print()
    print(ksptest.table(["placed", "parts"], [["yes" if e["data"]["placed"] else "no", ", ".join(e["data"]["parts"])]
                                              for e in entries if e["source"] == "battery"]))
    frames = [e["data"]["fps"] for e in entries if e["source"] == "frame rate"]
    if frames:
        print()
        print("### Frame rate")
        print()
        print(ksptest.table(["frames per second"], [[f] for f in frames]))


def extract(raw, log, page):
    """The Markdown of a run of page: the tables the page shows, then a section the page does not show, for the
    non-regression tests only (validate.py reads every table)."""
    sections = ksptest.parse_log(raw)
    if page == ANCHORING:
        readings = anchors(sections)
        for case, title in (("alone", "The anchor alone"), ("with a battery", "The anchor with a battery")):
            print("## %s" % title)
            print()
            rows = [[r["reading"], mm(r["moved"], 2), mm(r["height"], 2)] for r in readings if r["label"] == case]
            print(ksptest.table(["", "*Moved*", "above the ground"], rows))
            print()
    elif page == BELOW_50:
        print("## The base, load after load")
        print()
        rows = [[r["reading"], mm(r["moved"], 3), mm(r["height"], 3)] for r in anchors(sections)]
        print(ksptest.table(["", "*Moved*", "above the ground"], rows))
        print()
    else:
        for scene, title in ((RUNWAY, "The runway of the KSC"), (DESERT, "The runway of the Desert Airfield")):
            readings = anchors(sections, scene + ":")
            print("## %s" % title)
            print()
            print("### %s: above the runway" % title)
            print()
            print_heights(readings, 2)
            print()
            # The runway under the anchor alone, from where it was when the anchor was deployed.
            print("### %s: the runway" % title)
            print()
            alone = [r for r in readings if r["label"] == "alone"]
            ground = alone[0]["ground"] if alone else None
            print(ksptest.table(["", "moved"], [[r["reading"], mm(None if ground is None or r["ground"] is None
                                                                  else r["ground"] - ground)] for r in alone]))
            print()
    print_common(sections, log)


def extract_main(page):
    """The main of a page's extract.py: argv is <raw log> <KSP.log>."""
    extract(sys.argv[1], sys.argv[2], page)


# --- Validating --------------------------------------------------------------------------------------------------

REST_MAX_S = 120


def check_common(checks, tables, install, loads, frozen_min, deployed):
    """The claims of every page that do not depend on what this mod promises: the protocol ran as written; and, with
    this mod, its lines in KSP.log: on, the model fix, at least frozen_min anchors frozen as they are unpacked."""
    fixed = install in WITH_THIS_MOD
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Ground Anchor on %s time(s)" % wanted, log.get("Ground Anchor on") == wanted,
                 fix=fixed, detail=log.get("Ground Anchor on", "not read"))
    checks.check("KSP.log: %d loads of a save" % loads, log.get("initializing flight mode") == str(loads),
                 detail=log.get("initializing flight mode", "not read"))
    rest = tables.get("Rest", [[]])[0]
    slow = [r["section"] for r in rest if (ksptest.number(r["seconds"]) or REST_MAX_S + 1) > REST_MAX_S]
    checks.check("every craft comes to rest at each wait", bool(rest) and not slow,
                 detail="not at rest: %s" % (", ".join(slow) or "none"))
    count = len(tables.get("Deployed", [[]])[0])
    checks.check("%d anchor(s) deployed and riveted" % deployed, count == deployed, detail=str(count))
    if fixed:
        checks.check("KSP.log: this mod lowered the anchor's collider", log.get("model fix") == "1", fix=True,
                     detail=log.get("model fix", "not read"))
        frozen = ksptest.number(log.get("frozen as it is unpacked"))
        checks.check("KSP.log: this mod froze an anchor as it was unpacked %d times at least" % frozen_min,
                     frozen is not None and frozen >= frozen_min, fix=True,
                     detail=log.get("frozen as it is unpacked", "not read"))
    return log


def check_batteries(checks, tables, count):
    """Every battery set on its anchor: count of them."""
    rows = tables.get("Battery", [[]])[0]
    checks.check("%d battery(ies) set on top of an anchor" % count, len(rows) == count
                 and all(r["placed"] == "yes" and r["parts"] == "%s, %s" % (ANCHOR_NAME, BATTERY_NAME) for r in rows),
                 detail=str(rows))


def column(rows, name):
    """The numbers of a column (None where none)."""
    return [first(r.get(name)) for r in rows]


# --- The save made again with this mod (_setup/, construction.py) -------------------------------------------------

STEPS = [ANCHORING, BELOW_50, RUNWAY, DESERT]
# The saves made by hand were made on stock, where the collider of the anchor stops 20.8 mm above its bottom; this
# mod keeps an anchored vessel at its saved altitude, and freezes it as it is unpacked: the base of
# below-50-frames-per-second comes back where the save put it. An anchor thrown, or lifted, would go beyond.
SAVE_MOVED_MAX_MM = 25
SAVE_MOVES_MAX = 1
SAVED_CLAIM = "the save holds the craft of the save it started from, landed"
# The landed craft of each save: {name: parts}. The anchors deployed by the game are named after their part, in the
# language of the game.
ROVER, KERBAL, ANCHOR_VESSEL = "Diag3-Rover-Two-Anchors", "Bill Kerman", "Point d'ancrage Coll-O-Tron"
LANDED = {ANCHORING: [("Diag3-Rover", "18"), (KERBAL, "1")],
          # Its rover has given one of its batteries to the base.
          BELOW_50: [(ROVER, "18"), (KERBAL, "1"), (ANCHOR_VESSEL, "1"), (ANCHOR_VESSEL, "2")],
          RUNWAY: [(ROVER, "19"), (KERBAL, "1")],
          DESERT: [(ROVER, "19"), (KERBAL, "1")]}


def read_scene(page):
    """The landed craft as loaded; the base of below-50-frames-per-second as Diag Landed Vessel saw it come to
    rest."""
    ksptest.read("list_vessels", loaded=True)
    if page == BELOW_50:
        read_anchor(BASE, "base", "saved again")


def extract_scene(loaded, page):
    """The landed craft loaded; for below-50-frames-per-second, how the base came to rest."""
    vessels = next((e["data"] for e in reversed(loaded) if e["source"] == "list_vessels"), [])
    print(ksptest.table(["vessel", "situation"], [[v["name"], v["situation"]] for v in vessels]))
    if page == BELOW_50:
        print()
        print("### The base")
        print()
        rows = [[mm(r["moved"], 3), mm(r["height"], 3)] for r in anchors([("load", loaded)])]
        print(ksptest.table(["*Moved*", "above the ground"], rows))


def in_save(vessel, page):
    """The landed craft."""
    return vessel.get("sit") in ("LANDED", "PRELAUNCH")


def check_log(checks, log, page):
    """KSP put a craft back on the ground once at most."""
    moves = ksptest.number(log.get("Moving Vessel"))
    checks.check("KSP put a craft back on the ground %d time at most" % SAVE_MOVES_MAX,
                 moves is not None and moves <= SAVE_MOVES_MAX, detail=log.get("Moving Vessel", "not read"))


def check_scene(checks, tables, page):
    """Every craft of the save loaded; the base of below-50-frames-per-second at rest where the save put it."""
    loaded = sorted(r["vessel"] for r in tables.get("Saved again with this mod", [[]])[0])
    checks.check("every craft of the save loaded", loaded == sorted(name for name, _ in LANDED[page]),
                 detail=", ".join(loaded))
    if page == BELOW_50:
        row = (tables.get("The base", [[]])[0] or [{}])[0]
        moved = first(row.get("*Moved*"))
        checks.check("the base comes to rest within %g mm of where the save put it" % SAVE_MOVED_MAX_MM,
                     moved is not None and abs(moved) <= SAVE_MOVED_MAX_MM, detail=row.get("*Moved*", "not read"))


def saved_wanted(page):
    """The landed craft of the save."""
    return LANDED[page]
