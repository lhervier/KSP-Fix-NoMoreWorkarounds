"""What the scripts of "Checking Construction Panel Hover" share, on top of ksptest.py: the installs, the game and its
saves, the rover and the kerbals next to it, and the protocol: a jetpack taken from Bill's part action window in EVA
construction mode with the Place tool, the mouse slid onto that window while the jetpack touches the frame of the
rover, then brought back over bare grass, where a click should place it.

Two installs, one game: stock (without this mod) and fix (with it, as installed), both playing the sandbox game
construction-panel-hover. This mod is checked whole: no install turns one of its fixes off. With this mod, the page
sets logLevel = Debug in its ConstructionPanelHover node, for KSP.log to tell each contact it forgets.

The scene, on Kerbin, north of the runway: Rover A, without wheels, its frame on the grass; Bill Kerman, an engineer,
on EVA beside it, the active vessel, a jetpack in his inventory; Jebediah Kerman on EVA nearby.

The gesture, played twice from the save loaded: the construction panel opens with the Place tool, the camera is
turned as CAMERA says; Bill's part action window is opened and dragged to PAW, right next to the frame on screen; its
inventory is expanded when the game shows it collapsed, and the jetpack clicked there: it follows the mouse. The
pointer then goes to the first spot of the gesture: FRAME, inside the frame, right next to the window, where the
jetpack touches the frame (touching-the-frame), or GRASS, bare grass (nothing-touched, the control); then to WINDOW,
over the window, which hides the jetpack; then back to GRASS, where it is clicked. The pointer jumps from one point to
the next: the jetpack never slides off the frame on its way to the window, as it could under a real mouse.

What the scripts read, at each step: the part held, whether it shows, whether the game would place it there, and the
colliders it is listed as touching (EVAConstructionModeEditor.isPlacementValid, selectedPart.cargoColliders, by
get_member); after the click, the part held, if any, and the loaded vessel the jetpack became.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import constructionpanelhover
    from constructionpanelhover import ksptest
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import construction  # noqa: E402
from construction import (WITH_THIS_MOD, THIS_MOD_SETTINGS, terrain_module, pick, open_tool,  # noqa: E402,F401
                          close_panel, read_markdown, first, load)

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
CHECKING = os.path.join(os.path.dirname(AUTOMATION), "checking")
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt"}
GAME = "construction-panel-hover"

# The page, its save made without this mod (the starting point), and the save step 2 of _setup/setup.py makes from
# it with this mod, which both installs load.
OVER_THE_WINDOW = "over-the-window"
START = {OVER_THE_WINDOW: "construction-panel-hover-over-the-window"}
SAVE_AGAIN = {page: START[page] + "-save-again" for page in START}

PROVIDED = {GAME: [os.path.join(CHECKING, page, START[page] + ".sfs.zip") for page in START]}
SAVES = {page: {i: [SAVE_AGAIN[page]] for i in INSTALLS} for page in START}

GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME)

# The craft loaded in every save, and their parts. The save holds asteroids and a comet too, never loaded: left out.
ROVER = "Rover A"
KERBAL = "Bill Kerman"
CRAFT = {ROVER: 15, KERBAL: 1, "Jebediah Kerman": 1}
# Bill, by persistent id (list_parts): kept by every save made from the one made without this mod.
BILL = 238666454
JETPACK_NAME = "evaJetpack"
# The collider of the frame the jetpack touches: the truss of Rover A (trussPiece3x), as cargoColliders names it.
FRAME_COLLIDER = "truss3x"

# The camera once loaded (set_camera), and the points of the gesture, in the pixels of a 1280 x 720 window
# (2026-12-17, by MCP: at FRAME the jetpack touches the truss, red; WINDOW is over Bill's part action window, dragged
# to PAW; at GRASS it is on bare grass, away from everything).
CAMERA = {"distance": 5, "heading": 300, "pitch": 15}
PAW = (752, 150)
FRAME = (740, 325)
WINDOW = (770, 325)
GRASS = (640, 560)
# How long the game runs after each move of the pointer, and after the click, in seconds of real time. The contacts
# come from the physics steps: the jetpack touched the truss at the first reading after the move (2026-12-17).
SETTLE_S = 0.5
AFTER_CLICK_S = 1

# The two gestures: its name, and the first spot the jetpack goes to, before the window.
GESTURES = [("touching-the-frame", "in the frame", FRAME),
            ("nothing-touched", "on the grass", GRASS)]
READINGS = ["first spot", "over the window", "back on the grass"]

# What this mod writes in KSP.log about this fix: once at startup, its patch installed, then at Debug, one line each
# time the held part is hidden or shown again with contacts listed; what the game writes at each load.
LOG = [("Construction Panel Hover on", r"\[NMW/ConstructionPanelHover\] enabled True"),
       ("fix installed", r"\[NMW/ConstructionPanelHover\] Hidden part contacts reset fix installed"),
       ("contacts forgotten", r"\[NMW/ConstructionPanelHover\] \[DEBUG\] Held part .* contact\(s\) forgotten"),
       ("frame forgotten", r"\[NMW/ConstructionPanelHover\] \[DEBUG\] Held part .* hidden, 1 contact\(s\) forgotten: "
                           + FRAME_COLLIDER + r"\s*$"),
       ("initializing flight mode", r"initializing flight mode")]

NODE = "ConstructionPanelHover"


# --- Setting up --------------------------------------------------------------------------------------------------

def setup_page(description, page):
    """The setup of a page: GROUP.setup_page; then, on an install with this mod, logLevel = Debug in its
    ConstructionPanelHover node."""
    construction.setup_page(GROUP, description, page, NODE)


# --- Playing -----------------------------------------------------------------------------------------------------

def read_parts():
    """Reads how many parts each craft holds; one entry per craft in the raw log."""
    for craft in CRAFT:
        ksptest.entry("craft", {"vessel": craft, "parts": len(ksptest.call("list_parts", vessel=craft, brief=True))})


def read_kerbal():
    """Reads Bill's state; one entry in the raw log."""
    eva = (ksptest.call("get_state").get("vessel") or {}).get("eva") or {}
    ksptest.entry("kerbal", {"state": eva.get("state"), "held": eva.get("held")})


HELD = ["selectedPart.partInfo.name", "selectedPart.gameObject.activeSelf", "isPlacementValid",
        "selectedPart.cargoColliders.Count"]


def read_held(step):
    """Reads the part held in the same frame: its name, whether it shows, whether the game would place it there, and
    the names of the colliders it is listed as touching (a destroyed one reads None). One entry in the raw log;
    nothing held reads a part None."""
    answer = ksptest.call("get_member", type="EVAConstructionModeEditor", members=HELD)
    values = answer.get("values", {})
    count = values.get("selectedPart.cargoColliders.Count") or 0
    names = []
    if count:
        paths = ["selectedPart.cargoColliders.%d.name" % i for i in range(count)]
        named = ksptest.call("get_member", type="EVAConstructionModeEditor", members=paths).get("values", {})
        names = [named.get(path) for path in paths]
    data = {"step": step, "part": values.get("selectedPart.partInfo.name"),
            "shown": values.get("selectedPart.gameObject.activeSelf"),
            "placeable": values.get("isPlacementValid"), "contacts": names}
    ksptest.entry("held", data)
    return data


def move(step, point):
    """Moves the pointer to point, lets the game run SETTLE_S, then reads the part held for step."""
    ksptest.call("mouse_move", x=point[0], y=point[1])
    ksptest.wait(SETTLE_S)
    return read_held(step)


def take_jetpack():
    """Opens Bill's part action window, as a right click on him does, drags it to PAW, expands its inventory when the
    game shows it collapsed, and clicks the slot of the jetpack, as a player does. Writes the window and the click to
    the raw log; stops when the window shows no jetpack, or when the jetpack is not held afterwards."""
    ksptest.call("part_menu", action="open", part=BILL)
    ksptest.call("part_menu", action="move", part=BILL, x=PAW[0], y=PAW[1])
    inventory = None
    expanded = False
    for _ in range(2):
        inventory = next((i for i in ksptest.call("read_inventories").get("inventories", [])
                          if i.get("where") == "partMenu" and (i.get("part") or {}).get("id") == BILL), None)
        if inventory is None or not inventory.get("collapsed"):
            break
        if not inventory.get("expand"):
            raise SystemExit("Bill's inventory is collapsed, and read_inventories gives no point to expand it: "
                             "KSP-Util-MCPServer too old")
        ksptest.call("mouse_click", x=inventory["expand"]["x"], y=inventory["expand"]["y"])
        expanded = True
        ksptest.wait(0.3)
    slot = next((s for s in (inventory or {}).get("slots", []) if s.get("part") == JETPACK_NAME), None)
    if slot is None or (inventory or {}).get("collapsed"):
        raise SystemExit("Bill's part action window shows no jetpack to click")
    ksptest.call("mouse_click", x=slot["x"], y=slot["y"])
    ksptest.wait(SETTLE_S)
    held = read_held("picked")
    ksptest.entry("take", {"point": [slot["x"], slot["y"]], "expanded": expanded, "held": held["part"]})
    if held["part"] != JETPACK_NAME:
        raise SystemExit("clicked the jetpack in Bill's window, holding %s" % held["part"])


def dropped():
    """The loaded vessels other than CRAFT, with the names of their parts: the jetpack, once placed, is a vessel of
    its own. One entry in the raw log."""
    vessels = [v["name"] for v in ksptest.call("list_vessels", loaded=True) if v["name"] not in CRAFT]
    found = [{"vessel": name, "parts": [p["name"] for p in ksptest.call("list_parts", vessel=name, brief=True)]}
             for name in vessels]
    ksptest.entry("dropped", {"vessels": found})


def gesture(folder, save, name, first_spot, point):
    """One gesture, from the save loaded: the craft and Bill read; the panel open with the Place tool, the jetpack
    taken from Bill's window; the pointer to point, the first spot, then over the window, then back on the grass,
    the part held read at each; a click there, the part held and the vessels read; the panel closed."""
    ksptest.section(name)
    load(folder, save, camera=CAMERA)
    read_parts()
    read_kerbal()
    open_tool("place")
    take_jetpack()
    move("first spot", point)
    move("over the window", WINDOW)
    move("back on the grass", GRASS)
    ksptest.call("mouse_click", x=GRASS[0], y=GRASS[1])
    ksptest.wait(AFTER_CLICK_S)
    read_held("clicked")
    dropped()
    ksptest.call("part_menu", action="close")
    close_panel()


def play(options, page):
    """Plays the protocol of the page on the save of its install: each gesture of GESTURES, the save loaded again
    before each."""
    save, = SAVES[page][options.install]
    folder = GROUP.folder(options)
    ksptest.begin(options)
    ksptest.open_game(folder)
    for name, first_spot, point in GESTURES:
        gesture(folder, save, name, first_spot, point)
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

def last(entries, source, vessel=None, step=None):
    """The data of the last entry of source in the entries of a section, of vessel or step when given; None when
    none."""
    found = [e["data"] for e in entries if e["source"] == source
             and (vessel is None or e["data"].get("vessel") == vessel)
             and (step is None or e["data"].get("step") == step)]
    return found[-1] if found else None


def log_counts(log):
    """{line: count} of LOG in the KSP.log of a session."""
    return {name: len(ksptest.log_lines(log, pattern)) for name, pattern in LOG}


def yes_no(value):
    """A boolean the game read, as a cell: yes, no, or none when unread."""
    return "none" if value is None else ("yes" if value else "no")


def contacts(held):
    """The colliders the part held is listed as touching, as a cell."""
    if held is None:
        return "not read"
    return ", ".join(str(c) for c in held.get("contacts", [])) or "none"


def extract(raw, log):
    """The Markdown of a run: for each gesture, the jetpack at each step, then the click on the grass; then a
    section the page does not show, for the non-regression tests only (validate.py reads every table)."""
    sections = dict(ksptest.parse_log(raw))
    counts = log_counts(log)
    print("## The jetpack at each step")
    print()
    rows = []
    for name, first_spot, _ in GESTURES:
        for step in READINGS:
            held = last(sections.get(name, []), "held", step=step)
            label = first_spot if step == "first spot" else step
            rows.append([name, label, yes_no((held or {}).get("shown")), yes_no((held or {}).get("placeable")),
                         contacts(held)])
    print(ksptest.table(["gesture", "step", "shows", "placeable", "touching"], rows))
    print()
    print("## The click on the grass")
    print()
    rows = []
    for name, _, _ in GESTURES:
        clicked = last(sections.get(name, []), "held", step="clicked") or {}
        found = last(sections.get(name, []), "dropped") or {}
        placed = [v["vessel"] for v in found.get("vessels", []) if JETPACK_NAME in v.get("parts", [])]
        rows.append([name, clicked.get("part") or "nothing", ", ".join(placed) or "none"])
    print(ksptest.table(["gesture", "held after the click", "jetpack on the ground"], rows))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, counts[name]] for name, _ in LOG]))
    print()
    print("### Craft")
    print()
    rows = []
    for name, _, _ in GESTURES:
        for craft in CRAFT:
            found = last(sections.get(name, []), "craft", craft)
            rows.append([name, craft, "none" if found is None else found["parts"]])
    print(ksptest.table(["gesture", "craft", "parts"], rows))
    print()
    print("### The jetpack taken")
    print()
    rows = []
    for name, _, _ in GESTURES:
        entries = sections.get(name, [])
        take = last(entries, "take") or {}
        kerbal = last(entries, "kerbal") or {}
        tools = [(e["data"].get("tool") or "").lower() for e in entries
                 if e["source"] == "construction_tool" and e.get("args", {}).get("tool")]
        rest = last(entries, "rest")
        rows.append([name, kerbal.get("state", "none"), " ".join(tools) or "none",
                     yes_no(take.get("expanded")), take.get("held", "none"),
                     "none" if rest is None or rest.get("timeout") else rest["seconds"]])
    print(ksptest.table(["gesture", "Bill", "tool", "window expanded", "held", "rest seconds"], rows))


# --- Validating --------------------------------------------------------------------------------------------------

REST_MAX_S = 120


def row(tables, title):
    """The only row of the table title; {} when there is none."""
    return (tables.get(title, [[]])[0] or [{}])[0]


def by_gesture(tables, title, *keys):
    """{(gesture, key...): row} of the table title."""
    return {tuple([r["gesture"]] + [r[k] for k in keys]): r for r in tables.get(title, [[]])[0]}


def check_common(checks, tables, install):
    """The claims that do not depend on what this mod promises: the protocol ran as written; and what this mod writes
    in KSP.log at startup."""
    fixed = install in WITH_THIS_MOD
    log = {r["line"]: r["count"] for r in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Construction Panel Hover on %s time(s)" % wanted,
                 log.get("Construction Panel Hover on") == wanted, fix=fixed,
                 detail=log.get("Construction Panel Hover on", "not read"))
    if fixed:
        checks.check("KSP.log: its patch installed", log.get("fix installed") == "1", fix=True,
                     detail=log.get("fix installed", "not read"))
    loads = str(len(GESTURES))
    checks.check("KSP.log: %s loads of a save, one per gesture" % loads, log.get("initializing flight mode") == loads,
                 detail=log.get("initializing flight mode", "not read"))
    parts = by_gesture(tables, "Craft", "craft")
    for craft, count in CRAFT.items():
        found = [parts.get((name, craft), {}).get("parts") for name, _, _ in GESTURES]
        checks.check("%s holds its %d part(s) at each load" % (craft, count), found == [str(count)] * len(GESTURES),
                     detail=", ".join(str(f) for f in found))
    taken = by_gesture(tables, "The jetpack taken")
    for name, _, _ in GESTURES:
        r = taken.get((name,), {})
        seconds = ksptest.number(r.get("rest seconds"))
        checks.check("%s: every craft comes to rest once loaded" % name,
                     seconds is not None and seconds <= REST_MAX_S, detail="%s s" % r.get("rest seconds"))
        checks.check("%s: Bill stands idle, the Place tool taken, the click in his window puts the jetpack in hand"
                     % name, (r.get("Bill") or "").startswith("Idle") and r.get("tool") == "place"
                     and r.get("held") == JETPACK_NAME,
                     detail="%s; tool %s; window expanded %s; holding %s" % (r.get("Bill"), r.get("tool"),
                                                                            r.get("window expanded"), r.get("held")))
    return log


# --- The save made again with this mod (_setup/, construction.py) -------------------------------------------------

SAVED_CLAIM = "the save holds Rover A, Bill and Jebediah, as the save it started from"


def read_scene(page):
    """Reads the craft, and Bill standing beside the rover."""
    read_parts()
    read_kerbal()


def extract_scene(loaded, page):
    """How many parts each craft holds, and Bill's state."""
    rows = []
    for craft in CRAFT:
        found = last(loaded, "craft", craft)
        rows.append([craft, "none" if found is None else found["parts"]])
    print(ksptest.table(["craft", "parts"], rows))
    print()
    print("## Bill")
    print()
    kerbal = last(loaded, "kerbal") or {}
    print(ksptest.table(["state", "held"], [[kerbal.get("state", "none"), kerbal.get("held")]]))


def in_save(vessel, page):
    """The craft loaded: the save holds asteroids and a comet too, never loaded."""
    return vessel.get("name") in CRAFT


def check_scene(checks, tables, page):
    """Rover A with all its parts, the two kerbals, Bill standing idle, nothing in hand."""
    craft = {r["craft"]: r for r in tables.get("Saved again with this mod", [[]])[0]}
    for name, parts in CRAFT.items():
        found = craft.get(name, {})
        checks.check("%s holds its %d part(s)" % (name, parts), found.get("parts") == str(parts),
                     detail="%s parts" % found.get("parts"))
    kerbal = row(tables, "Bill")
    checks.check("Bill stands idle, nothing in hand", (kerbal.get("state") or "").startswith("Idle")
                 and kerbal.get("held") == "None", detail="%s, holding %s" % (kerbal.get("state"), kerbal.get("held")))
