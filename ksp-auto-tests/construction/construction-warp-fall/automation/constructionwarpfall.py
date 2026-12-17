"""What the scripts of "Checking Construction Warp Fall" share, on top of ksptest.py: the installs, the game and its
saves, the two rovers and their physicsless parts, and the protocol: the ladder of a rover held in EVA construction
mode with the Place tool, time warped at 5x while it is held, then released; the game then saved and loaded again.

Two installs, one game: stock (without this mod) and fix (with it, as installed), both playing the sandbox game
construction-warp-fall. This mod is checked whole: no install turns one of its fixes off. With this mod, the page sets
logLevel = Debug in its ConstructionWarpFall node, for KSP.log to tell each part it keeps in place.

The scene, north of the runway, the one of the page of the fix: Bill, an engineer, on EVA between two rovers, the
active vessel. Each rover carries six Z-400 batteries under its frame and six OX-STAT solar panels, all of them
physicsless parts, and a ladder; Jebediah is aboard one of them.

Each gesture is played from the save loaded again: the construction panel opens with the Place tool, the ladder of
Rover A is clicked, which detaches it and puts it in Bill's hands (not for nothing-held, the control); time warps at 5x
for a few seconds, then back to normal time; every craft waited still; the panel closes, which drops the ladder on the
ground (EVAConstructionModeController.ClosePanel drops the held part before it marks the panel closed: the stock
handler of the release runs as with the panel open); every craft waited still again; the game is saved, and that save
loaded. The control, nothing-held, plays the same warp with the panel open and nothing in hand.

What the scripts read: for each physicsless part of both rovers, where it sits on the part it is attached to
(locate_part, its pose in that part's frame), and whether it is still on its rover (list_parts). A part that falls
leaves its place on its parent; one that explodes leaves its rover.

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import constructionwarpfall
    from constructionwarpfall import ksptest
"""
import math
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
GAME = "construction-warp-fall"

# The page, its save made without this mod (the starting point), and the save step 2 of _setup/setup.py makes from
# it with this mod, which both installs load.
TIME_WARP = "time-warp"
START = {TIME_WARP: "construction-warp-fall-time-warp"}
SAVE_AGAIN = {page: START[page] + "-save-again" for page in START}

PROVIDED = {GAME: [os.path.join(CHECKING, page, START[page] + ".sfs.zip") for page in START]}
SAVES = {page: {i: [SAVE_AGAIN[page]] for i in INSTALLS} for page in START}

GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME)

# The parts read, by persistent id (list_parts): kept by every save made from the one made without this mod. The
# physicsless parts of each rover: its six Z-400 batteries (ksp.r.largeBatteryPack), then its six OX-STAT solar
# panels (solarPanels5).
ROVERS = ["Rover A", "Rover B"]
PHYSICSLESS = {
    "Rover A": [3034231855, 3798241833, 3470933167, 385172609, 3053837153, 131230951,
                917430072, 3003244676, 472879477, 1633063981, 2169246040, 1217102236],
    "Rover B": [2068891823, 2273866511, 990890510, 859140670, 413570665, 1947721543,
                2856377478, 3013918227, 3840356455, 2733535072, 386437786, 2936477492],
}
LADDER = 2779800164      # the ladder of Rover A (telescopicLadder), the part the gesture holds
LADDER_ROVER = "Rover A"
LADDER_NAME = "telescopicLadder"
# The gestures: (name, whether the ladder is held).
GESTURES = [("ladder-held", True),
            ("nothing-held", False)]
HOLDING = {name for name, holds in GESTURES if holds}
# The time warp: 5x (rate 1 of KSP's rates on rails), for WARP_S of real time, as on the page of the fix.
WARP_RATE = 1
WARP_S = 3
# How far the camera stands from the ladder to click it, in metres.
LADDER_DISTANCE = 10
# A physicsless part further than this from where it sat once the save was loaded has left its place, in metres. In
# place, they stay within a micrometre (2026-12-16, stock: 3e-8 m once loaded again); fallen, 0.7 m and more.
IN_PLACE_M = 0.01
# How long to wait for every craft to come to rest after the warp, in seconds. On stock, with the ladder in hand, both
# rovers keep crawling, brakes on, once back to normal time (0.12 and 0.06 m/s after 120 s, 2026-12-16): the wait
# then gives up, writes so to the raw log, and the protocol goes on.
AFTER_WARP_MOST_S = 30

# What this mod writes in KSP.log about this fix: once at startup, then at Debug, one line per physicsless part it
# keeps kinematic when its vessel comes off rails, and one per orphan Rigidbody it removes. And the game's, when a
# part explodes.
LOG = [("Construction Warp Fall on", r"\[NMW/ConstructionWarpFall\] enabled True"),
       ("kept kinematic", r"\[NMW/ConstructionWarpFall\] \[DEBUG\] .* kept kinematic after unpacking"),
       ("orphan removed", r"\[NMW/ConstructionWarpFall\] \[DEBUG\] .* orphan Rigidbody removed"),
       ("part exploded", r"Exploded!!"),
       ("initializing flight mode", r"initializing flight mode")]

NODE = "ConstructionWarpFall"


# --- Setting up --------------------------------------------------------------------------------------------------

def setup_page(description, page):
    """The setup of a page: GROUP.setup_page; then, on an install with this mod, logLevel = Debug in its
    ConstructionWarpFall node."""
    construction.setup_page(GROUP, description, page, NODE)


# --- Playing -----------------------------------------------------------------------------------------------------

def on_rover(rover):
    """The persistent ids of the parts of rover, as list_parts gives them."""
    return [p["id"] for p in ksptest.call("list_parts", vessel=rover)]


def read_parts():
    """Reads, for each rover, which of its physicsless parts are still on it, and where each sits on the part it is
    attached to (locate_part); one entry per rover in the raw log, the ladder's rover telling whether its ladder is
    on it."""
    for rover in ROVERS:
        parts = on_rover(rover)
        poses = {}
        for part in PHYSICSLESS[rover]:
            if part in parts:
                attachment = ksptest.call("locate_part", part=part).get("attachment") or {}
                position = attachment.get("position")
                poses[str(part)] = [position[k] for k in "xyz"] if position else None
        data = {"vessel": rover, "parts": len(parts), "poses": poses}
        if rover == LADDER_ROVER:
            data["ladder on it"] = LADDER in parts
        ksptest.entry("physicsless", data)


def grab(part, tries=2):
    """Clicks the part with the mouse with the Place tool, as a player does: the camera aimed at it as its Aim Camera
    button does, LADDER_DISTANCE away, turned to where it shows best, then a click where locate_part says the game
    sees the pointer over it; once more a second later when the part is still on its rover. Clicked, the part leaves
    its rover for Bill's hands. Writes the click to the raw log; stops when the part is still on its rover."""
    ksptest.call("aim_camera", part=part)
    ksptest.call("set_camera", distance=LADDER_DISTANCE)
    for attempt in range(1, tries + 1):
        located = ksptest.call("locate_part", part=part, find_view=True)
        if not located.get("point"):
            raise SystemExit("part %d does not show anywhere the camera was turned" % part)
        ksptest.call("mouse_click", x=located["point"]["x"], y=located["point"]["y"])
        ksptest.wait(0.5)
        held = part not in on_rover(LADDER_ROVER)
        if held or attempt == tries:
            break
        ksptest.entry("grab missed", {"part": part, "point": located["point"]})
        ksptest.wait(1)
    ksptest.entry("grab", {"part": part, "point": located["point"], "held": held, "tries": attempt})
    if not held:
        raise SystemExit("clicked part %d, still on %s" % (part, LADDER_ROVER))


def warp():
    """Warps time at 5x for WARP_S of real time, then back to normal time; the game time it took goes to the raw
    log."""
    start = ksptest.call("get_state")["ut"]
    ksptest.read("set_warp", rate_index=WARP_RATE)
    ksptest.wait(WARP_S)
    ksptest.read("set_warp", rate_index=0)
    end = ksptest.call("get_state")["ut"]
    ksptest.entry("warped", {"from": start, "to": end, "seconds": end - start})


def ladder_vessel():
    """The loaded vessel the ladder (a telescopicLadder) is part of, other than Rover B, written to the raw log; None
    when none holds it. Not by its id: dropped, it is a vessel of its own, and locate_part no longer finds it by the
    id it had on Rover A (2026-12-16)."""
    vessel = None
    for found in ksptest.call("list_vessels"):
        if found["loaded"] and found["name"] != "Rover B" and any(
                p["name"] == LADDER_NAME for p in ksptest.call("list_parts", vessel=found["id"])):
            vessel = found["name"]
            break
    ksptest.entry("ladder", {"vessel": vessel})
    return vessel


def gesture(folder, save, name, holds):
    """One gesture: the panel open with the Place tool, a click on the ladder (when holds), the parts read; time
    warped and back, every craft waited still (AFTER_WARP_MOST_S at most: then the protocol goes on), the parts read; the panel closed, which drops the ladder, every craft
    waited still, the parts read; the game saved and that save loaded, every craft waited still, the parts read."""
    ksptest.section(name)
    open_tool("place")
    if holds:
        grab(LADDER)
    ksptest.read("construction_tool")
    read_parts()
    ksptest.section("warped %s" % name)
    warp()
    try:
        ksptest.wait_for_rest(speed=0.005, least=10, most=AFTER_WARP_MOST_S)
    except RuntimeError as error:
        ksptest.note("after the warp: %s; going on" % error)
    ksptest.read("construction_tool")
    read_parts()
    ksptest.section("released %s" % name)
    close_panel()
    ksptest.wait_for_rest(speed=0.005, least=10, most=120)
    ladder_vessel()
    read_parts()
    ksptest.section("reloaded %s" % name)
    saved = "%s-%s" % (save, name)
    ksptest.save_game(folder, saved)
    load(folder, saved)
    read_parts()


def play(options, page):
    """Plays the protocol of the page on the save of its install: for each gesture, the save loaded, every craft
    still, the parts read, the gesture played."""
    save, = SAVES[page][options.install]
    folder = GROUP.folder(options)
    ksptest.begin(options)
    ksptest.open_game(folder)
    for name, holds in GESTURES:
        ksptest.section("load %s" % name)
        load(folder, save)
        read_parts()
        gesture(folder, save, name, holds)
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

def physicsless(entries, rover):
    """The physicsless entry of rover in the entries of a section, the last one; None when not read."""
    found = [e["data"] for e in entries if e["source"] == "physicsless" and e["data"].get("vessel") == rover]
    return found[-1] if found else None


def moves(reference, now):
    """{part: how far it went from where it sat in reference, in metres} for the parts of now that reference placed;
    None when either was not read."""
    if reference is None or now is None:
        return None
    return {part: math.dist(reference["poses"][part], pose) for part, pose in now["poses"].items()
            if pose and reference["poses"].get(part)}


def farthest(reference, now):
    """The farthest a physicsless part went from its place, as text: '0.792 m'; 'none' when not read."""
    found = moves(reference, now)
    if found is None:
        return "none"
    return "%.3f m" % max(found.values(), default=0.0)


def moved_gone(reference, now, rover):
    """'<moved> moved, <gone> gone': how many physicsless parts of rover left their place by more than IN_PLACE_M,
    how many are no longer on it; 'none' when not read."""
    found = moves(reference, now)
    if found is None:
        return "none"
    gone = len(PHYSICSLESS[rover]) - len(now["poses"])
    return "%d moved, %d gone" % (sum(1 for d in found.values() if d > IN_PLACE_M), gone)


READINGS = [("held", ""), ("after the warp", "warped "), ("released", "released "), ("loaded again", "reloaded ")]


def extract(raw, log):
    """The Markdown of a run: for each gesture and rover, how far its farthest physicsless part went from where it
    sat once the save was loaded, then how many left their place and how many are gone, with the ladder held (or
    nothing, for the control), after the warp, once released and once the save is loaded again. Then a section the
    page does not show, for the non-regression tests only (validate.py reads every table)."""
    sections = dict(ksptest.parse_log(raw))

    def row(name, rover, cell):
        reference = physicsless(sections.get("load %s" % name, []), rover)
        return [name, rover] + [cell(reference, physicsless(sections.get(prefix + name, []), rover), rover)
                                for _, prefix in READINGS]

    headers = ["gesture", "rover"] + [label for label, _ in READINGS]
    print("## How far the physicsless parts went")
    print()
    print(ksptest.table(headers, [row(name, rover, lambda r, n, _: farthest(r, n))
                                  for name, _ in GESTURES for rover in ROVERS]))
    print()
    print("## The physicsless parts moved or gone")
    print()
    print(ksptest.table(headers, [row(name, rover, moved_gone) for name, _ in GESTURES for rover in ROVERS]))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in LOG]))
    print()
    print("### Loaded")
    print()
    rows = []
    for name, _ in GESTURES:
        for rover in ROVERS:
            found = physicsless(sections.get("load %s" % name, []), rover)
            rows.append([name, rover, "none" if found is None else found["parts"],
                         "none" if found is None else len(found["poses"])])
    print(ksptest.table(["gesture", "rover", "parts", "physicsless parts"], rows))
    print()
    print("### Held")
    print()
    rows = []
    for name, _ in GESTURES:
        grabs = [e["data"] for e in sections.get(name, []) if e["source"] == "grab"]
        ladder = [str(physicsless(sections.get(prefix + name, []), LADDER_ROVER).get("ladder on it"))
                  if physicsless(sections.get(prefix + name, []), LADDER_ROVER) else "none"
                  for prefix in ("load ", "", "warped ")]
        tools = [(e["data"].get("tool") or "").lower() + ("" if e["data"].get("panelOpen") else " closed")
                 for title in (name, "warped %s" % name) for e in sections.get(title, [])
                 if e["source"] == "construction_tool" and not e.get("args")]
        dropped = [e["data"]["vessel"] for e in sections.get("released %s" % name, []) if e["source"] == "ladder"]
        rows.append([name, grabs[-1]["held"] if grabs else "none", " ".join(ladder),
                     " ".join(tools) or "none", dropped[-1] or "none" if dropped else "not read"])
    print(ksptest.table(["gesture", "held", "ladder on Rover A: loaded, held, after the warp",
                         "tool, before and after the warp", "ladder released, on"], rows))
    print()
    print("### Warp")
    print()
    rows = []
    for name, _ in GESTURES:
        warps = [e["data"] for e in sections.get("warped %s" % name, []) if e["source"] == "warped"]
        rows.append([name, "%.1f" % warps[-1]["seconds"] if warps else "none"])
    print(ksptest.table(["gesture", "game seconds"], rows))
    print()
    print("### Rest")
    print()
    rows = []
    for name, _ in GESTURES:
        for title in ("load %s" % name, "warped %s" % name, "released %s" % name, "reloaded %s" % name):
            rest = [e["data"] for e in sections.get(title, []) if e["source"] == "rest"]
            rows.append([title] + (["none" if rest[-1].get("timeout") else rest[-1]["seconds"]] if rest else ["none"]))
    print(ksptest.table(["when", "seconds"], rows))


# --- Validating --------------------------------------------------------------------------------------------------

REST_MAX_S = 120
WAITS = 4
# The craft of every save: the two rovers, 19 parts each (a frame, six batteries, four wheels, a cabin, six solar
# panels, a ladder), Bill on EVA between them.
SITUATIONS = ("LANDED", "PRELAUNCH")
CRAFT = {"Rover A": 19, "Rover B": 19, "Bill Kerman": 1}


def by_gesture(tables, title):
    """{(gesture, rover): row} from the table title."""
    return {(r["gesture"], r["rover"]): r for r in tables.get(title, [[]])[0]}


def counts(cell):
    """(moved, gone) from a cell of the table of the parts moved or gone; None when not read."""
    words = (cell or "").split(" ")
    if len(words) != 4:
        return None
    return ksptest.number(words[0]), ksptest.number(words[2])


def check_common(checks, tables, install):
    """The claims that do not depend on what this mod promises: the protocol ran as written."""
    fixed = install in WITH_THIS_MOD
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Construction Warp Fall on %s time(s)" % wanted,
                 log.get("Construction Warp Fall on") == wanted, fix=fixed,
                 detail=log.get("Construction Warp Fall on", "not read"))
    loads = 2 * len(GESTURES)
    checks.check("KSP.log: %d loads of a save" % loads, log.get("initializing flight mode") == str(loads),
                 detail=log.get("initializing flight mode", "not read"))
    loaded = {(r["gesture"], r["rover"]): r for r in tables.get("Loaded", [[]])[0]}
    for name, _ in GESTURES:
        for rover in ROVERS:
            row = loaded.get((name, rover), {})
            checks.check("%s: loaded, %s holds its %d parts, its %d physicsless parts among them"
                         % (name, rover, CRAFT[rover], len(PHYSICSLESS[rover])),
                         row.get("parts") == str(CRAFT[rover])
                         and row.get("physicsless parts") == str(len(PHYSICSLESS[rover])),
                         detail="%s parts, %s physicsless" % (row.get("parts"), row.get("physicsless parts")))
    held = {r["gesture"]: r for r in tables.get("Held", [[]])[0]}
    for name, holds in GESTURES:
        row = held.get(name, {})
        if holds:
            checks.check("%s: the click puts the ladder %d in hand, off Rover A, before and after the warp; released, "
                         "it lies on its own" % (name, LADDER),
                         row.get("held") == "True"
                         and row.get("ladder on Rover A: loaded, held, after the warp") == "True False False"
                         and row.get("ladder released, on") not in ("none", "not read", LADDER_ROVER),
                         detail="%s; %s; released on %s" % (row.get("held"),
                                                            row.get("ladder on Rover A: loaded, held, after the warp"),
                                                            row.get("ladder released, on")))
        else:
            checks.check("%s: nothing in hand, the ladder on Rover A throughout" % name,
                         row.get("held") == "none"
                         and row.get("ladder on Rover A: loaded, held, after the warp") == "True True True"
                         and row.get("ladder released, on") == LADDER_ROVER,
                         detail="%s; released on %s" % (row.get("ladder on Rover A: loaded, held, after the warp"),
                                                         row.get("ladder released, on")))
        checks.check("%s: the construction panel open on the place tool, before and after the warp" % name,
                     row.get("tool, before and after the warp") == "place place",
                     detail=row.get("tool, before and after the warp", "not read"))
    warps = {r["gesture"]: first(r["game seconds"]) for r in tables.get("Warp", [[]])[0]}
    short = [name for name, _ in GESTURES if (warps.get(name) or 0) < 5]
    checks.check("time warps at each gesture, 5 s of game time at least",
                 len(warps) == len(GESTURES) and not short,
                 detail=", ".join("%s %s s" % (n, s) for n, s in warps.items()) or "none")
    rest = tables.get("Rest", [[]])[0]
    slow = [r["when"] for r in rest if (ksptest.number(r["seconds"]) or REST_MAX_S + 1) > REST_MAX_S]
    crawling = ["warped %s" % name for name in HOLDING]
    if fixed:
        # On stock the rovers crawl after the warp with the ladder in hand: that wait is what this mod promises.
        checks.check("every craft comes to rest at each wait", len(rest) == WAITS * len(GESTURES)
                     and not [w for w in slow if w not in crawling],
                     detail="not at rest: %s" % (", ".join(slow) or "none"))
        checks.check("every craft comes to rest after the warp with the ladder in hand",
                     not [w for w in slow if w in crawling], fix=True,
                     detail="not at rest: %s" % (", ".join(slow) or "none"))
    else:
        checks.check("every craft comes to rest at each wait, but after the warp with the ladder in hand (the rovers "
                     "may crawl then)", len(rest) == WAITS * len(GESTURES)
                     and not [w for w in slow if w not in crawling],
                     detail="not at rest: %s" % (", ".join(slow) or "none"))
    return log


# --- The save made again with this mod (_setup/, construction.py) -------------------------------------------------

SAVED_CLAIM = "the save holds both rovers and Bill, as the save it started from"


def read_scene(page):
    """Reads the rovers and their physicsless parts."""
    read_parts()


def extract_scene(loaded, page):
    """How many parts each rover holds, its physicsless parts among them."""
    rows = []
    for rover in ROVERS:
        found = physicsless(loaded, rover)
        rows.append([rover, "none" if found is None else found["parts"],
                     "none" if found is None else len(found["poses"])])
    print(ksptest.table(["rover", "parts", "physicsless parts"], rows))


def check_scene(checks, tables, page):
    """Each rover with all its parts, its physicsless parts among them."""
    rovers = {r["rover"]: r for r in tables.get("Saved again with this mod", [[]])[0]}
    for rover in ROVERS:
        row = rovers.get(rover, {})
        checks.check("%s holds its %d parts, its %d physicsless parts among them"
                     % (rover, CRAFT[rover], len(PHYSICSLESS[rover])),
                     row.get("parts") == str(CRAFT[rover])
                     and row.get("physicsless parts") == str(len(PHYSICSLESS[rover])),
                     detail="%s parts, %s physicsless" % (row.get("parts"), row.get("physicsless parts")))
