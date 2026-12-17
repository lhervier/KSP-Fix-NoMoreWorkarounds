"""What the scripts of "Checking Construction Air Walk" share, on top of ksptest.py: the installs, the game and its
saves, the crane and the kerbal standing on it, and the protocol: a part picked in EVA construction mode with the
Place tool (the docking port on top of the crane, or a solar panel from the kerbal's inventory) and dropped on the
ground, then the kerbal walking off the crane (walk-off); and, for non-regression, the kerbal walking along the top
of the crane, nothing held (walking-along-the-crane).

Two installs, one game: stock (without this mod) and fix (with it, as installed), both playing the sandbox game
construction-air-walk. This mod is checked whole: no install turns one of its fixes off. With this mod, the page sets
logLevel = Debug in its ConstructionAirWalk node, for KSP.log to tell each contact it counts once.

The scene, on the Mun, the one of the page of the fix: a crane, its FL-T800 tank lying 9 m above the ground, a
Chop-O-Tron Jr docking port on top of it; Harraud Kerman, an engineer, on EVA, standing on an OX-STAT solar panel of
the tank, a physicsless part, the active vessel; an OX-STAT in slot 0 of his inventory, in place of his parachute
(the jetpack in slot 1).

Each gesture is played from the save loaded: the construction panel opens with the Place tool; a part is picked,
the docking port clicked, which detaches it (port-held), or the slot of the solar panel in Harraud's inventory
clicked (inventory-held), either one then in Harraud's hands; the ground is clicked, which drops it there (not for
nothing-held, the control: the panel opens, nothing is picked); the panel closes; Harraud walks 4 m north, off the
crane; WAIT_S later, he is read again.

What the scripts read: the count the game keeps of Harraud's contact with the collider of the solar panel he stands
on (Part.currentCollisions of his part, the entry of the collider named panel), whether he counts as landed
(vessel.Landed), his height above the ground and his state; where the docking port is (list_parts, list_vessels);
what his inventory holds, and what the mouse holds (read_inventories).

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import constructionairwalk
    from constructionairwalk import ksptest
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
GAME = "construction-air-walk"

# The page, its save made without this mod (the starting point), and the save step 2 of _setup/setup.py makes from
# it with this mod, which both installs load.
WALK_OFF = "walk-off"
START = {WALK_OFF: "construction-air-walk-walk-off"}
SAVE_AGAIN = {page: START[page] + "-save-again" for page in START}

PROVIDED = {GAME: [os.path.join(CHECKING, page, START[page] + ".sfs.zip") for page in START]}
SAVES = {page: {i: [SAVE_AGAIN[page]] for i in INSTALLS} for page in START}
# The non-regression page, the walk along the crane: it loads the save of walk-off, made again with this mod.
WALK_ALONG = "walking-along-the-crane"
SAVES[WALK_ALONG] = {i: [SAVE_AGAIN[WALK_OFF]] for i in INSTALLS}

GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME)

# The craft of every save, and their parts: the crane, Harraud on EVA.
CRANE = "Crane"
KERBAL = "Harraud Kerman"
CRAFT = {CRANE: 46, KERBAL: 1}
SITUATIONS = ("LANDED",)
# The parts, by persistent id (list_parts): kept by every save made from the one made without this mod.
PORT = 116200897         # the Chop-O-Tron Jr on top of the tank (dockingPort3), the part the gesture holds
PORT_NAME = "dockingPort3"
PANEL = "panel"          # the name of the collider of the OX-STAT (solarPanels5) Harraud stands on
# The part in Harraud's inventory (slot 0), an OX-STAT, the part the gesture inventory-held takes out of it.
STORED_NAME = "solarPanels5"
# The gestures: (name, what is picked and dropped: the port on the crane, the panel in Harraud's inventory, or nothing).
PORT_HELD = "port"
INVENTORY_HELD = "inventory"
GESTURES = [("port-held", PORT_HELD),
            ("inventory-held", INVENTORY_HELD),
            ("nothing-held", None)]
HOLDING = {name for name, holds in GESTURES if holds}
# The non-regression page: nothing held, the panel closed, Harraud walks east along the top
# of the crane in short steps, as a player does with short presses of the key (held down, he bounds in the low gravity
# of the Mun, and where he lands varies from one run to the next): from the solar panel he stands on to the one on
# the other side of the docking port, over the port (2026-12-16, three runs on stock: there after 6 to 8 steps; no
# count above 1). Each step: the key pressed for TAP_S, released, then TAP_PAUSE_S of rest; Harraud read after each;
# the walk ends once he stands on that other panel alone, MAX_TAPS steps at most.
MAX_TAPS = 12
TAP_S = 0.1
TAP_PAUSE_S = 1
START_PANEL = 2245439623   # the OX-STAT Harraud stands on once loaded
END_PANEL = 1124444600     # the OX-STAT on the other side of the docking port, where the walk ends
# How far the camera stands from the port to click it, in metres.
PORT_DISTANCE = 8
# Where the port is dropped: the camera back on Harraud, as set_camera says, and a click on the ground at DROP, left
# of the crane, in the pixels of a 1280 x 720 window (2026-12-16: the port then lies on the ground, 3.6 m from him).
DROP_CAMERA = {"distance": 8, "heading": 17, "pitch": 30}
DROP = (400, 250)
# The walk off the crane: north, 4 m, the tank lying east-west (2026-12-16: 4 m take him past its edge).
WALK_HEADING = 0
WALK_M = 4
# How long after the walk Harraud is read again, in seconds of real time. On stock, he sinks slowly: 8.75 m above
# the ground after the walk, 8.34 m 10 s later (2026-12-16).
WAIT_S = 10
# The entries of Part.currentCollisions read, by index: Harraud touches one collider or two at a time.
ENTRIES = 4

# What this mod writes in KSP.log about this fix: once at startup, then at Debug, one line per contact it counts
# once.
LOG = [("Construction Air Walk on", r"\[NMW/ConstructionAirWalk\] enabled True"),
       ("counted once", r"\[NMW/ConstructionAirWalk\] \[DEBUG\] .* counted once"),
       ("initializing flight mode", r"initializing flight mode")]

NODE = "ConstructionAirWalk"


# --- Setting up --------------------------------------------------------------------------------------------------

def setup_page(description, page):
    """The setup of a page: GROUP.setup_page; then, on an install with this mod, logLevel = Debug in its
    ConstructionAirWalk node."""
    construction.setup_page(GROUP, description, page, NODE)


# --- Playing -----------------------------------------------------------------------------------------------------

def on_crane():
    """The persistent ids of the parts of the crane, as list_parts gives them."""
    return [p["id"] for p in ksptest.call("list_parts", vessel=CRANE)]


def read_parts():
    """Reads how many parts each craft holds, and whether the port is on the crane; one entry per craft in the raw
    log."""
    for craft in CRAFT:
        parts = ksptest.call("list_parts", vessel=craft)
        data = {"vessel": craft, "parts": len(parts)}
        if craft == CRANE:
            data["port on it"] = PORT in [p["id"] for p in parts]
        ksptest.entry("craft", data)


# How many levels up from a collider its part is looked for: the collider of an OX-STAT lies 2 levels under its part
# (panel, model, solarPanels5); other parts nest theirs deeper (the hinge's BaseCol more than 5).
PART_DEPTHS = range(1, 8)


def owner(path, values):
    """The part a collider read at path belongs to, from the values get_member gave: (name, persistent id), the first
    part found going up from the collider; None when none is (the ground)."""
    for depth in PART_DEPTHS:
        prefix = "%s.transform%s.[Part].0." % (path, ".parent" * depth)
        pid = values.get(prefix + "persistentId")
        if pid is not None:
            return values.get(prefix + "partInfo.name"), pid
    return None


def read_kerbal():
    """Reads, in one frame, Harraud's contacts as his part counts them (the name of each collider, its count, and the
    part it belongs to), whether he counts as landed, and his height above the ground; then his state. One entry in
    the raw log."""
    members = ["vessel.Landed", "vessel.heightFromTerrain", "part.currentCollisions.Count"]
    for i in range(ENTRIES):
        key = "part.currentCollisions.KeysList.%d" % i
        members += [key + ".name", "part.currentCollisions.ValuesList.%d" % i]
        for depth in PART_DEPTHS:
            prefix = "%s.transform%s.[Part].0." % (key, ".parent" * depth)
            members += [prefix + "persistentId", prefix + "partInfo.name"]
    values = ksptest.call("get_member", type="KerbalEVA", members=members).get("values", {})
    count = values.get("part.currentCollisions.Count") or 0
    contacts = {}
    touched = []
    for i in range(min(count, ENTRIES)):
        key = "part.currentCollisions.KeysList.%d" % i
        name = values.get(key + ".name")
        if name is None:
            continue
        value = values.get("part.currentCollisions.ValuesList.%d" % i, 0)
        contacts[name] = contacts.get(name, 0) + value
        part = owner(key, values)
        touched.append({"collider": name, "count": value, "part": part[0] if part else None,
                        "id": part[1] if part else None})
    eva = (ksptest.call("get_state").get("vessel") or {}).get("eva") or {}
    ksptest.entry("kerbal", {"landed": values.get("vessel.Landed"), "height": values.get("vessel.heightFromTerrain"),
                             "contacts": contacts, "touched": touched, "state": eva.get("state")})
    return touched


def grab(part, tries=2):
    """Clicks the part with the mouse with the Place tool, as a player does: the camera aimed at it as its Aim Camera
    button does, PORT_DISTANCE away, turned to where it shows best, then a click where locate_part says the game sees
    the pointer over it; once more a second later when the part is still on the crane. Clicked, the part leaves the
    crane for Harraud's hands. Writes the click to the raw log; stops when the part is still on the crane."""
    ksptest.call("aim_camera", part=part)
    ksptest.call("set_camera", distance=PORT_DISTANCE)
    for attempt in range(1, tries + 1):
        located = ksptest.call("locate_part", part=part, find_view=True)
        if not located.get("point"):
            raise SystemExit("part %d does not show anywhere the camera was turned" % part)
        ksptest.call("mouse_click", x=located["point"]["x"], y=located["point"]["y"])
        ksptest.wait(0.5)
        held = part not in on_crane()
        if held or attempt == tries:
            break
        ksptest.entry("grab missed", {"part": part, "point": located["point"]})
        ksptest.wait(1)
    ksptest.entry("grab", {"part": part, "point": located["point"], "held": held, "tries": attempt})
    if not held:
        raise SystemExit("clicked part %d, still on %s" % (part, CRANE))


def read_inventory():
    """Reads Harraud's inventory, as the construction panel shows it, and the part the mouse holds; one entry in the
    raw log: the part in each slot (None when empty), the part held."""
    answer = ksptest.call("read_inventories")
    slots = []
    for inventory in answer.get("inventories", []):
        if (inventory.get("part") or {}).get("vessel") == KERBAL:
            slots = [slot.get("part") for slot in inventory.get("slots", [])]
            break
    ksptest.entry("inventory", {"slots": slots, "held": (answer.get("held") or {}).get("part")})
    return answer


def take_stored():
    """Clicks the slot of Harraud's inventory that holds STORED_NAME, in the construction panel, as a player does:
    the part leaves the slot for the mouse. Writes the click to the raw log; stops when no slot holds it, or when the
    mouse does not hold it afterwards."""
    point = None
    for inventory in ksptest.call("read_inventories").get("inventories", []):
        if (inventory.get("part") or {}).get("vessel") == KERBAL:
            point = next(({"x": s["x"], "y": s["y"]} for s in inventory.get("slots", [])
                          if s.get("part") == STORED_NAME), None)
    if point is None:
        raise SystemExit("no slot of %s's inventory holds a %s" % (KERBAL, STORED_NAME))
    ksptest.call("mouse_click", x=point["x"], y=point["y"])
    ksptest.wait(0.5)
    held = (ksptest.call("read_inventories").get("held") or {}).get("part") == STORED_NAME
    ksptest.entry("grab", {"part": STORED_NAME, "point": point, "held": held, "tries": 1})
    if not held:
        raise SystemExit("clicked the slot of the %s, the mouse does not hold it" % STORED_NAME)


def dropped_vessel(part_name):
    """The loaded vessel a part named part_name is part of, other than the crane and Harraud, written to the raw log;
    None when none holds it. Not by its id: dropped, the part is a vessel of its own, named after its title in the
    language of the game."""
    vessel = None
    for found in ksptest.call("list_vessels"):
        if found["loaded"] and found["name"] not in CRAFT and any(
                p["name"] == part_name for p in ksptest.call("list_parts", vessel=found["id"])):
            vessel = found["name"]
            break
    ksptest.entry("dropped", {"part": part_name, "vessel": vessel})
    return vessel


def drop():
    """Drops the part in hand on the ground: the camera back on Harraud, turned as DROP_CAMERA says, then a click at
    DROP, written to the raw log."""
    ksptest.call("aim_camera")
    ksptest.call("set_camera", **DROP_CAMERA)
    ksptest.wait(0.5)
    clicked = ksptest.call("mouse_click", x=DROP[0], y=DROP[1])
    ksptest.entry("drop", {"point": list(DROP), "ui": clicked.get("ui") if isinstance(clicked, dict) else None})
    ksptest.wait(2)


def walk_off():
    """Walks Harraud WALK_M north, off the crane, and writes to the raw log how it ended: walked to the end, or fell
    (the walk tool stops when the kerbal falls over)."""
    try:
        answer = ksptest.call("walk", heading=WALK_HEADING, distance=WALK_M)
        ksptest.entry("walk", {"fell": False, "walked": answer.get("walked"),
                               "stopped": answer.get("stoppedBecause")})
    except RuntimeError as error:
        ksptest.entry("walk", {"fell": "fell" in str(error), "error": str(error)[:200]})


def gesture(name, holds):
    """One gesture: the panel open with the Place tool, Harraud and his inventory read; a click on the port (holds
    PORT_HELD) or on the slot of the panel in his inventory (INVENTORY_HELD), Harraud read, then a click on the
    ground, the part found and Harraud read (when holds); the panel closed, Harraud walked off the crane and read;
    WAIT_S later, read again."""
    ksptest.section("open %s" % name)
    open_tool("place")
    read_inventory()
    ksptest.section(name)
    if holds == PORT_HELD:
        grab(PORT)
    elif holds == INVENTORY_HELD:
        take_stored()
    ksptest.read("construction_tool")
    read_parts()
    read_inventory()
    read_kerbal()
    ksptest.section("dropped %s" % name)
    if holds:
        drop()
        dropped_vessel(PORT_NAME if holds == PORT_HELD else STORED_NAME)
    read_parts()
    read_inventory()
    read_kerbal()
    ksptest.section("walked %s" % name)
    close_panel()
    ksptest.wait(1)
    walk_off()
    read_kerbal()
    ksptest.section("later %s" % name)
    ksptest.wait(WAIT_S)
    read_kerbal()


def walk_along():
    """The non-regression walk: Harraud turned east, read, then short steps, each the forward key pressed for TAP_S
    and released, TAP_PAUSE_S of rest, Harraud read; until he stands on END_PANEL alone, MAX_TAPS steps at most."""
    ksptest.call("walk", heading=90, distance=0.05)
    ksptest.wait(TAP_PAUSE_S)
    read_kerbal()
    for _ in range(MAX_TAPS):
        ksptest.call("set_eva_controls", forward=1)
        ksptest.wait(TAP_S)
        ksptest.call("set_eva_controls", forward=0)
        ksptest.wait(TAP_PAUSE_S)
        touched = read_kerbal()
        if [t["id"] for t in touched] == [END_PANEL]:
            break


def play(options, page):
    """Plays the protocol of the page on the save of its install. walk-off: for each gesture, the save loaded, every
    craft still, the craft and Harraud read, the gesture played. The walk along the crane: the save loaded, every
    craft still, the craft and Harraud read, the walk."""
    save, = SAVES[page][options.install]
    folder = GROUP.folder(options)
    ksptest.begin(options)
    ksptest.open_game(folder)
    if page == WALK_ALONG:
        ksptest.section("load %s" % WALK_ALONG)
        load(folder, save)
        read_parts()
        read_kerbal()
        ksptest.section(WALK_ALONG)
        walk_along()
    else:
        for name, holds in GESTURES:
            ksptest.section("load %s" % name)
            load(folder, save)
            read_parts()
            read_kerbal()
            gesture(name, holds)
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

def last(entries, source, vessel=None):
    """The data of the last entry of source in the entries of a section, of vessel when given; None when none."""
    found = [e["data"] for e in entries if e["source"] == source
             and (vessel is None or e["data"].get("vessel") == vessel)]
    return found[-1] if found else None


READINGS = [("standing", "load "), ("part in hand", ""), ("part dropped", "dropped "), ("walked off", "walked "),
            ("%d s later" % WAIT_S, "later ")]


def contact(kerbal):
    """The count of Harraud's contact with the panel, as text: '0' when he no longer touches it; 'none' when not
    read."""
    if kerbal is None:
        return "none"
    return str(kerbal["contacts"].get(PANEL, 0))


def height(kerbal):
    """Harraud's height above the ground, as text: '8.753 m'; 'none' when not read."""
    if kerbal is None or kerbal.get("height") is None:
        return "none"
    return "%.3f m" % kerbal["height"]


def landed(kerbal):
    """Whether Harraud counts as landed, as text; 'none' when not read."""
    return "none" if kerbal is None else str(kerbal.get("landed"))


def extract(raw, log):
    """The Markdown of a run: for each gesture, the count of Harraud's contact with the panel he stands on, his height
    above the ground, and whether he counts as landed, standing once loaded, the part in hand, the part dropped, once
    walked off the crane and WAIT_S later. Then a section the page does not show, for the non-regression tests only
    (validate.py reads every table)."""
    sections = dict(ksptest.parse_log(raw))
    headers = ["gesture"] + [label for label, _ in READINGS]

    def rows(cell):
        return [[name] + [cell(last(sections.get(prefix + name, []), "kerbal")) for _, prefix in READINGS]
                for name, _ in GESTURES]

    print("## The kerbal's contact with the panel")
    print()
    print(ksptest.table(headers, rows(contact)))
    print()
    print("## The kerbal's height above the ground")
    print()
    print(ksptest.table(headers, rows(height)))
    print()
    print("## The kerbal landed")
    print()
    print(ksptest.table(headers, rows(landed)))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in LOG]))
    print()
    print("### Loaded")
    print()
    table = []
    for name, _ in GESTURES:
        for craft in CRAFT:
            found = last(sections.get("load %s" % name, []), "craft", craft)
            table.append([name, craft, "none" if found is None else found["parts"]])
    print(ksptest.table(["gesture", "craft", "parts"], table))
    print()
    print("### Held")
    print()
    table = []
    for name, _ in GESTURES:
        grabs = [e["data"] for e in sections.get(name, []) if e["source"] == "grab"]
        port = [str((last(sections.get(prefix + name, []), "craft", CRANE) or {}).get("port on it", "none"))
                for prefix in ("load ", "", "dropped ")]
        slot = []
        for prefix in ("open ", "", "dropped "):
            found = last(sections.get(prefix + name, []), "inventory")
            slot.append("not read" if found is None else str((found["slots"] or [None])[0]))
        tools = [(e["data"].get("tool") or "").lower() + ("" if e["data"].get("panelOpen") else " closed")
                 for e in sections.get(name, []) if e["source"] == "construction_tool" and not e.get("args")]
        dropped = last(sections.get("dropped %s" % name, []), "dropped")
        table.append([name, grabs[-1]["held"] if grabs else "none", " ".join(port), " / ".join(slot),
                      " ".join(tools) or "none", "not read" if dropped is None else dropped["vessel"] or "none"])
    print(ksptest.table(["gesture", "held", "port on the crane: loaded, held, dropped",
                         "inventory slot 0: open, held, dropped", "tool", "dropped, on"], table))
    print()
    print("### Walk")
    print()
    table = []
    for name, _ in GESTURES:
        walk = last(sections.get("walked %s" % name, []), "walk")
        states = [str((last(sections.get(prefix + name, []), "kerbal") or {}).get("state"))
                  for prefix in ("walked ", "later ")]
        table.append([name, "none" if walk is None else walk["fell"], " / ".join(states)])
    print(ksptest.table(["gesture", "fell over while walking", "state, walked off / later"], table))
    print()
    print("### Rest")
    print()
    table = []
    for name, _ in GESTURES:
        rest = last(sections.get("load %s" % name, []), "rest")
        table.append([name, "none" if rest is None or rest.get("timeout") else rest["seconds"]])
    print(ksptest.table(["gesture", "seconds"], table))


# --- Validating --------------------------------------------------------------------------------------------------

REST_MAX_S = 120
# Harraud is in the air above this height, on the ground below GROUND_M. Standing on the panel, he is 9.16 m above
# the ground; fallen, 0.2 to 0.3 m (2026-12-16).
AIR_M = 5
GROUND_M = 1


def by_gesture(tables, title):
    """{gesture: row} from the table title."""
    return {r["gesture"]: r for r in tables.get(title, [[]])[0]}


def check_common(checks, tables, install):
    """The claims that do not depend on what this mod promises: the protocol ran as written, and the control."""
    fixed = install in WITH_THIS_MOD
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Construction Air Walk on %s time(s)" % wanted,
                 log.get("Construction Air Walk on") == wanted, fix=fixed,
                 detail=log.get("Construction Air Walk on", "not read"))
    loads = len(GESTURES)
    checks.check("KSP.log: %d loads of a save" % loads, log.get("initializing flight mode") == str(loads),
                 detail=log.get("initializing flight mode", "not read"))
    loaded = {(r["gesture"], r["craft"]): r for r in tables.get("Loaded", [[]])[0]}
    for name, _ in GESTURES:
        for craft, parts in CRAFT.items():
            row = loaded.get((name, craft), {})
            checks.check("%s: loaded, %s holds its %d part(s)" % (name, craft, parts),
                         row.get("parts") == str(parts), detail="%s parts" % row.get("parts"))
    rest = by_gesture(tables, "Rest")
    slow = [n for n, _ in GESTURES if (ksptest.number(rest.get(n, {}).get("seconds")) or REST_MAX_S + 1) > REST_MAX_S]
    checks.check("every craft comes to rest once loaded", not slow, detail="not at rest: %s" % (", ".join(slow) or "none"))
    contacts = by_gesture(tables, "The kerbal's contact with the panel")
    heights = by_gesture(tables, "The kerbal's height above the ground")
    held = by_gesture(tables, "Held")
    for name, holds in GESTURES:
        checks.check("%s: loaded, Harraud stands on the panel, in the air, one contact counted" % name,
                     contacts.get(name, {}).get("standing") == "1"
                     and (first(heights.get(name, {}).get("standing")) or 0) > AIR_M,
                     detail="%s, %s" % (contacts.get(name, {}).get("standing"), heights.get(name, {}).get("standing")))
        row = held.get(name, {})
        port = row.get("port on the crane: loaded, held, dropped")
        slot = row.get("inventory slot 0: open, held, dropped")
        detail = "%s; port on the crane %s; slot 0 %s; dropped on %s" % (row.get("held"), port, slot,
                                                                       row.get("dropped, on"))
        if holds == PORT_HELD:
            checks.check("%s: the click puts the port %d in hand, off the crane; the click on the ground drops it "
                         "there, a vessel of its own; the panel stays in the inventory" % (name, PORT),
                         row.get("held") == "True" and port == "True False False"
                         and slot == " / ".join([STORED_NAME] * 3)
                         and row.get("dropped, on") not in ("none", "not read"), detail=detail)
        elif holds == INVENTORY_HELD:
            checks.check("%s: the click on slot 0 of Harraud's inventory puts the %s in hand; the click on the ground "
                         "drops it there, a vessel of its own; the port stays on the crane" % (name, STORED_NAME),
                         row.get("held") == "True" and port == "True True True"
                         and slot == "%s / None / None" % STORED_NAME
                         and row.get("dropped, on") not in ("none", "not read"), detail=detail)
        else:
            checks.check("%s: nothing in hand, the port on the crane and the panel in the inventory throughout"
                         % name, row.get("held") == "none" and port == "True True True"
                         and slot == " / ".join([STORED_NAME] * 3), detail=detail)
            later = "%d s later" % WAIT_S
            checks.check("%s (the control): Harraud falls off the crane, on the ground %d s later" % (name, WAIT_S),
                         contacts.get(name, {}).get(later) == "0"
                         and (first(heights.get(name, {}).get(later)) or AIR_M) < GROUND_M,
                         detail="%s, %s" % (contacts.get(name, {}).get(later), heights.get(name, {}).get(later)))
        checks.check("%s: the construction panel open on the place tool" % name,
                     row.get("tool") == "place", detail=row.get("tool", "not read"))
    return log


# --- The walk along the crane --------------------------------------------------------------------------------------

def extract_walk(raw, log):
    """The Markdown of a run of the walk along the crane: at each step, the parts Harraud touches with the count of
    each contact, his height, whether he counts as landed and his state. Then a section the page does not show, for
    the non-regression tests only (validate.py reads every table)."""
    sections = dict(ksptest.parse_log(raw))
    print("## Walking along the crane")
    print()
    table = []
    steps = [e["data"] for e in sections.get(WALK_ALONG, []) if e["source"] == "kerbal"]
    for step, kerbal in enumerate(steps):
        under = ", ".join("%s %s (%s: %d)" % (t["part"], t["id"], t["collider"], t["count"]) if t["part"]
                          else "%s: %d" % (t["collider"], t["count"]) for t in kerbal.get("touched", [])) or "nothing"
        table.append([step, under, height(kerbal), landed(kerbal), kerbal.get("state")])
    print(ksptest.table(["step", "touching (count)", "height", "landed", "state"], table))
    print()
    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in LOG]))
    print()
    print("### Loaded")
    print()
    loaded = sections.get("load %s" % WALK_ALONG, [])
    rest = last(loaded, "rest")
    print(ksptest.table(["craft", "parts"], [[craft, (last(loaded, "craft", craft) or {}).get("parts", "none")]
                                             for craft in CRAFT]))
    print()
    print(ksptest.table(["rest seconds"], [["none" if rest is None or rest.get("timeout") else rest["seconds"]]]))


def check_walk_along(checks, tables, install):
    """The claims of the walk along the crane, the same on both installs, but for KSP.log: this mod must change
    nothing there."""
    fixed = install in WITH_THIS_MOD
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Construction Air Walk on %s time(s)" % wanted,
                 log.get("Construction Air Walk on") == wanted, fix=fixed,
                 detail=log.get("Construction Air Walk on", "not read"))
    checks.check("KSP.log: 1 load of a save", log.get("initializing flight mode") == "1",
                 detail=log.get("initializing flight mode", "not read"))
    checks.check("KSP.log: no contact counted once during the walk", log.get("counted once") == "0",
                 detail=log.get("counted once", "not read"))
    loaded = {r["craft"]: r["parts"] for r in tables.get("Loaded", [[]])[0]}
    checks.check("loaded, the crane holds its %d parts, Harraud on EVA" % CRAFT[CRANE],
                 loaded == {c: str(n) for c, n in CRAFT.items()}, detail=str(loaded))
    steps = tables.get("Walking along the crane", [[]])[0]
    checks.check("Harraud read before the walk and after each step, %d steps at most" % MAX_TAPS,
                 2 <= len(steps) <= MAX_TAPS + 1, detail="%d readings" % len(steps))
    if not steps:
        return
    low = [r["step"] for r in steps if (first(r["height"]) or 0) <= AIR_M]
    fallen = [r["step"] for r in steps if r["state"] == "Ragdoll"]
    checks.check("Harraud stays on the crane, more than %g m above the ground, and never falls over at "
                 "any step" % AIR_M, not low and not fallen,
                 detail="below: %s; fallen over: %s; heights %s" % (", ".join(low) or "none", ", ".join(fallen) or "none",
                                                                 ", ".join(r["height"] for r in steps)))
    checks.check("he walks from the solar panel %d to the solar panel %d, and ends standing on it alone"
                 % (START_PANEL, END_PANEL),
                 str(START_PANEL) in steps[0]["touching (count)"]
                 and steps[-1]["touching (count)"].startswith("solarPanels5 %d " % END_PANEL)
                 and "," not in steps[-1]["touching (count)"],
                 detail="start: %s; end, step %s: %s" % (steps[0]["touching (count)"], steps[-1]["step"],
                                                         steps[-1]["touching (count)"]))
    checks.check("standing still after the last step, landed",
                 steps[-1]["landed"] == "True" and (steps[-1]["state"] or "").startswith("Idle"),
                 detail="%s, %s" % (steps[-1]["landed"], steps[-1]["state"]))


# --- The save made again with this mod (_setup/, construction.py) -------------------------------------------------

SAVED_CLAIM = "the save holds the crane and Harraud, as the save it started from"


def read_scene(page):
    """Reads the craft, and Harraud standing on the crane."""
    read_parts()
    read_kerbal()


def extract_scene(loaded, page):
    """How many parts each craft holds, and Harraud standing on the crane."""
    rows = []
    for craft in CRAFT:
        found = last(loaded, "craft", craft)
        rows.append([craft, "none" if found is None else found["parts"]])
    print(ksptest.table(["craft", "parts"], rows))
    print()
    print("## Harraud")
    print()
    kerbal = last(loaded, "kerbal")
    print(ksptest.table(["contact with the panel", "height above the ground", "landed"],
                        [[contact(kerbal), height(kerbal), landed(kerbal)]]))


def check_scene(checks, tables, page):
    """The crane with all its parts, Harraud standing on its panel in the air."""
    craft = {r["craft"]: r for r in tables.get("Saved again with this mod", [[]])[0]}
    for name, parts in CRAFT.items():
        row = craft.get(name, {})
        checks.check("%s holds its %d part(s)" % (name, parts), row.get("parts") == str(parts),
                     detail="%s parts" % row.get("parts"))
    kerbal = (tables.get("Harraud", [[]])[0] or [{}])[0]
    checks.check("Harraud stands on the panel, one contact counted, landed, more than %g m above the ground" % AIR_M,
                 kerbal.get("contact with the panel") == "1" and kerbal.get("landed") == "True"
                 and (first(kerbal.get("height above the ground")) or 0) > AIR_M,
                 detail="%s, %s, landed %s" % (kerbal.get("contact with the panel"),
                                               kerbal.get("height above the ground"), kerbal.get("landed")))
