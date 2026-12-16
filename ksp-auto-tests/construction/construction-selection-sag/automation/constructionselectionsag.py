"""What the scripts of "Checking Construction Selection Sag" share, on top of ksptest.py: the installs, the game and
its saves, the frame and its girders, and the protocol: the short girder of a frame selected in EVA construction mode,
time warped at 5x while it is selected, then released; the game then saved and loaded again.

Two installs, one game: stock (without this mod) and fix (with it, as installed), both playing the sandbox game
construction-selection-sag. This mod is checked whole: no install turns one of its fixes off. With this mod, the page
sets logLevel = Debug in its ConstructionSelectionSag node, for KSP.log to tell each time it holds a vessel or lets it
go.

The frame, on the runway, the one of the GIF of the page of the fix: a Modular Girder Segment XL lying on the ground
with three EAS-1 seats on top; at its near end, a short Modular Girder Segment holds that end up off the ground. Bill,
an engineer, is out on EVA next to it, the active vessel, with Bob and Jebediah.

Each gesture is played from the save loaded again: the construction panel opens with the gesture's tool, the short
girder is clicked (not for nothing-selected, the control), time warps at 5x for a few seconds, then back to normal time; every craft
waited still; the Place tool releases the girder, the panel closes, every craft waited still again; the game is saved,
and that save loaded. The control, nothing-selected, plays the same warp with the panel open and nothing selected.

What the scripts read: how far the XL girder rises above flat (locate_part, its tilt: 90° lying flat), how many of the
short girder's colliders are triggers (a trigger bears no weight).

A script of a page, in a folder of automation/, imports it from there:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import constructionselectionsag
    from constructionselectionsag import ksptest
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
import ksptest  # noqa: E402

AUTOMATION = os.path.dirname(os.path.abspath(__file__))
CHECKING = os.path.join(os.path.dirname(AUTOMATION), "checking")
INSTALLS = {"stock": "mods-stock.txt", "fix": "mods-fix.txt"}
WITH_THIS_MOD = {"fix"}
GAME = "construction-selection-sag"

# The page, its save made without this mod (the starting point), and the save step 2 of _setup/setup.py makes from
# it with this mod, which both installs load.
TIME_WARP = "time-warp"
START = {TIME_WARP: "construction-selection-sag-time-warp"}
SAVE_AGAIN = {page: START[page] + "-save-again" for page in START}

PROVIDED = {GAME: [os.path.join(CHECKING, page, START[page] + ".sfs.zip") for page in START]}
SAVES = {page: {i: [SAVE_AGAIN[page]] for i in INSTALLS} for page in START}

GROUP = ksptest.Group(AUTOMATION, INSTALLS, PROVIDED, SAVES, name=GAME)

# The parts read, by persistent id (list_parts): kept by every save made from the one made without this mod.
FRAME = 1599193779       # the Modular Girder Segment XL, lying on the ground, its near end raised
GIRDER = 1681386231      # the short Modular Girder Segment under that end, the part every gesture selects
FRAME_VESSEL = "SelectionSag"
# The gestures: (name, the tool the panel opens with, whether the girder is selected).
GESTURES = [("move", "move", True),
            ("rotate", "rotate", True),
            ("nothing-selected", "move", False)]
# The name the gesture with nothing selected bore in the raw logs of the first runs (2026-12-16), published as they
# are: extract() reads their sections under the name of today.
OLD_NAMES = {"control": "nothing-selected"}
SELECTING = {name for name, _, selects in GESTURES if selects}
# The time warp: 5x (rate 1 of KSP's rates on rails), for WARP_S of real time, as in the GIF.
WARP_RATE = 1
WARP_S = 3
# How far the camera stands from the girder to click it, in metres.
GIRDER_DISTANCE = 6
# Where the pointer goes once the girder is clicked: off the gizmo, which, under the pointer, keeps the game from
# switching tools (seen in the runs of Construction Collider, 2026-12-15).
POINTER_ASIDE = (1000, 650)

# What this mod writes in KSP.log about this fix: once at startup, then at Debug, each time it holds a vessel or lets
# it go, and when a held vessel goes on rails with no ground contact.
LOG = [("Construction Selection Sag on", r"\[NMW/ConstructionSelectionSag\] enabled True"),
       ("vessel held", r"\[NMW/ConstructionSelectionSag\] \[DEBUG\] Holding .* of " + FRAME_VESSEL),
       ("vessel let go", r"\[NMW/ConstructionSelectionSag\] \[DEBUG\] Letting go .* of " + FRAME_VESSEL),
       ("on rails as landed", r"\[NMW/ConstructionSelectionSag\] \[DEBUG\] .* goes on rails as landed"),
       ("initializing flight mode", r"initializing flight mode")]

THIS_MOD_SETTINGS = os.path.join("GameData", "KSPFixNoMoreWorkarounds", "PluginData", "settings.cfg")
NODE = "ConstructionSelectionSag"


def terrain_module():
    """terrain.py, the module of the tests of the ground: what it takes out of a save (strip_this_mod), for the save
    _setup makes again with this mod."""
    folder = os.path.join(AUTOMATION, "..", "..", "..", "ground", "terrain", "automation")
    if folder not in sys.path:
        sys.path.insert(0, folder)
    import terrain
    return terrain


# --- Setting up --------------------------------------------------------------------------------------------------

def set_log_level(ksp, level="Debug"):
    """Sets logLevel in the ConstructionSelectionSag node of this mod's settings.cfg in ksp, KSP closed, and leaves
    every other node and line as it is. Stops when the file, the node or its logLevel is not found."""
    path = os.path.join(ksp, THIS_MOD_SETTINGS)
    if not os.path.isfile(path):
        raise SystemExit("no %s: this mod is not installed" % path)
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.readlines()
    node = next((i for i, line in enumerate(lines) if line.strip() == NODE), None)
    if node is None or node + 1 >= len(lines) or lines[node + 1].strip() != "{":
        raise SystemExit("%s: no %s node" % (path, NODE))
    for i in range(node + 2, len(lines)):
        if lines[i].strip() == "}":
            break
        match = re.match(r"^(\s*logLevel\s*=\s*)(\S+)(\s*)$", lines[i])
        if match:
            lines[i] = match.group(1) + level + match.group(3)
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.writelines(lines)
            ksptest.say("%s: logLevel = %s in the %s node (was %s)"
                        % (THIS_MOD_SETTINGS.replace(os.sep, "/"), level, NODE, match.group(2)))
            return
    raise SystemExit("%s: no logLevel in the %s node" % (path, NODE))


def setup_page(description, page):
    """The setup of a page: GROUP.setup_page; then, on an install with this mod, logLevel = Debug in its
    ConstructionSelectionSag node."""
    GROUP.setup_page(description, page)
    if "--list-installs" in sys.argv[1:]:
        return
    import argparse
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--install")
    if parser.parse_known_args()[0].install in WITH_THIS_MOD:
        set_log_level(ksptest.ksp_folder())


# --- Playing -----------------------------------------------------------------------------------------------------

def load(folder, save):
    """Loads save, the windows of the Diags hidden, and waits until every craft lies still."""
    ksptest.read("load_save", folder=folder, save=save)
    ksptest.hide_diag_windows()
    ksptest.wait_for_rest(speed=0.005, least=10, most=120)


def read_frame():
    """Reads the XL girder (how far it rises above flat) and the short girder (its colliders, how many are triggers)
    with locate_part."""
    ksptest.read("locate_part", part=FRAME)
    ksptest.read("locate_part", part=GIRDER)


def pick(tool):
    """Picks tool, as the button of the construction panel does, and returns the tool the game is on then."""
    return (ksptest.read("construction_tool", tool=tool).get("tool") or "").lower()


def open_tool(tool):
    """Opens the construction panel, then picks tool, and checks the game took it. The game refuses Move and Rotate,
    and puts its tools back on Place, while the gizmo tools are input-locked (seen in the runs of Construction Snap,
    right after the camera was turned, for over a second). Picks it again every half second for 5 s at most; stops
    when it still does not take."""
    ksptest.read("construction_tool", panel="open")
    for _ in range(10):
        taken = pick(tool)
        if taken == tool:
            return
        ksptest.wait(0.5)
    raise SystemExit("the construction panel stays on %s: the %s tool did not take" % (taken, tool))


def select(part):
    """Clicks the part with the mouse, as a player does: the camera aimed at it as its Aim Camera button does,
    GIRDER_DISTANCE away, turned to where it shows best, then a click where locate_part says the game sees the pointer
    over it; once more a second later when the game took no notice. The pointer then goes aside, off the gizmo. Each
    try is written to the raw log. Stops when it is not the part selected then."""
    ksptest.call("aim_camera", part=part)
    ksptest.call("set_camera", distance=GIRDER_DISTANCE)
    for attempt in (1, 2):
        located = ksptest.call("locate_part", part=part, find_view=True)
        if not located.get("point"):
            raise SystemExit("part %d does not show anywhere the camera was turned" % part)
        ksptest.call("mouse_click", x=located["point"]["x"], y=located["point"]["y"])
        ksptest.wait(0.5)
        selected = ksptest.call("construction_tool")["selectedPart"]
        if selected == part or attempt == 2:
            break
        ksptest.entry("select missed", {"part": part, "point": located["point"], "selected": selected})
        ksptest.wait(1)
    ksptest.call("mouse_move", x=POINTER_ASIDE[0], y=POINTER_ASIDE[1])
    ksptest.entry("select", {"part": part, "point": located["point"], "selected": selected, "tries": attempt})
    if selected != part:
        raise SystemExit("clicked part %d, selected %s" % (part, selected))


def warp():
    """Warps time at 5x for WARP_S of real time, then back to normal time; the game time it took goes to the raw
    log."""
    start = ksptest.call("get_state")["ut"]
    ksptest.read("set_warp", rate_index=WARP_RATE)
    ksptest.wait(WARP_S)
    ksptest.read("set_warp", rate_index=0)
    end = ksptest.call("get_state")["ut"]
    ksptest.entry("warped", {"from": start, "to": end, "seconds": end - start})


def close_panel():
    """Closes the construction panel. The game may have closed it already: the tool then answers an error."""
    try:
        ksptest.read("construction_tool", panel="close")
    except RuntimeError as error:
        ksptest.entry("close", {"error": str(error)})


def gesture(folder, save, name, tool, selects):
    """One gesture: the panel open with tool, a click on the short girder (when selects), the stand read; time warped
    and back, every craft waited still, the frame read; the Place tool, which releases the girder, the panel closed,
    every craft waited still, the frame read; the game saved and that save loaded, every craft waited still, the
    frame read."""
    ksptest.section(name)
    open_tool(tool)
    if selects:
        select(GIRDER)
    ksptest.read("construction_tool")
    read_frame()
    ksptest.section("warped %s" % name)
    warp()
    ksptest.wait_for_rest(speed=0.005, least=10, most=120)
    ksptest.read("construction_tool")
    read_frame()
    ksptest.section("released %s" % name)
    pick("place")
    close_panel()
    ksptest.wait_for_rest(speed=0.005, least=10, most=120)
    read_frame()
    ksptest.section("reloaded %s" % name)
    saved = "%s-%s" % (save, name)
    ksptest.save_game(folder, saved)
    load(folder, saved)
    read_frame()


def play(options, page):
    """Plays the protocol of the page on the save of its install: for each gesture, the save loaded, every craft
    still, the frame read, the gesture played."""
    save, = SAVES[page][options.install]
    folder = GROUP.folder(options)
    ksptest.begin(options)
    ksptest.open_game(folder)
    for name, tool, selects in GESTURES:
        ksptest.section("load %s" % name)
        load(folder, save)
        read_frame()
        gesture(folder, save, name, tool, selects)
    ksptest.finish(options)


# --- Extracting --------------------------------------------------------------------------------------------------

def located(entries, part):
    """The answer of locate_part for part in the entries of a section, the last one; None when not read."""
    found = [e["data"] for e in entries if e["source"] == "locate_part" and e.get("args", {}).get("part") == part]
    return found[-1] if found else None


def triggers(entries, part):
    """'<triggers> of <colliders>' for the part in the entries of a section, 'none' when not read."""
    found = located(entries, part)
    return "none" if found is None else "%d of %d" % (found["triggers"], found["colliders"])


def raised(entries):
    """How far the XL girder rises above flat in the entries of a section, as text: 90° less its tilt from the
    vertical; 'none' when not read."""
    found = located(entries, FRAME)
    return "none" if found is None else "%.1f°" % (90 - found["tilt"])


def tools_taken(opened, released):
    """The tools the game was on: the last one picked in the entries of the gesture (the picks open_tool tried again
    before it are left out), then each one picked once released."""
    def picked(entries):
        return [(e["data"].get("tool") or "").lower() for e in entries
                if e["source"] == "construction_tool" and e.get("args", {}).get("tool")]
    return picked(opened)[-1:] + picked(released)


def extract(raw, log):
    """The Markdown of a run: for each gesture, how far the XL girder rises above flat once loaded, with the girder
    selected, after the warp, once released and once the save is loaded again; how many of the short girder's
    colliders are triggers while selected and once released. Then a section the page does not show, for the
    non-regression tests only (validate.py reads every table)."""
    sections = {}
    for title, entries in ksptest.parse_log(raw):
        if title is not None:
            words = title.split(" ")
            words[-1] = OLD_NAMES.get(words[-1], words[-1])
            title = " ".join(words)
        sections[title] = entries

    print("## The frame after each gesture")
    print()
    rows = []
    for name, _, _ in GESTURES:
        rows.append([name, raised(sections.get("load %s" % name, [])),
                     triggers(sections.get(name, []), GIRDER),
                     raised(sections.get(name, [])),
                     raised(sections.get("warped %s" % name, [])),
                     triggers(sections.get("released %s" % name, []), GIRDER),
                     raised(sections.get("released %s" % name, [])),
                     raised(sections.get("reloaded %s" % name, []))])
    print(ksptest.table(["gesture", "loaded", "triggers, selected", "selected", "after the warp",
                         "triggers, released", "released", "loaded again"], rows))
    print()

    print("## Non-regression only")
    print()
    print("### KSP.log")
    print()
    print(ksptest.table(["line", "count"], [[name, len(ksptest.log_lines(log, pattern))] for name, pattern in LOG]))
    print()
    print("### Selected")
    print()
    rows = []
    for name, _, _ in GESTURES:
        clicks = [e["data"] for e in sections.get(name, []) if e["source"] == "select"]
        held = [e["data"].get("selectedPart") for title in (name, "warped %s" % name)
                for e in sections.get(title, []) if e["source"] == "construction_tool" and not e.get("args")]
        tools = tools_taken(sections.get(name, []), sections.get("released %s" % name, []))
        rows.append([name, clicks[-1]["part"] if clicks else "none", clicks[-1]["selected"] if clicks else "none",
                     " ".join("none" if h is None else str(h) for h in held) or "not read",
                     " ".join(tools) or "none"])
    print(ksptest.table(["gesture", "part", "selected", "selected, before and after the warp", "tools"], rows))
    print()
    print("### Warp")
    print()
    rows = []
    for name, _, _ in GESTURES:
        warps = [e["data"] for e in sections.get("warped %s" % name, []) if e["source"] == "warped"]
        rows.append([name, "%.1f" % warps[-1]["seconds"] if warps else "none"])
    print(ksptest.table(["gesture", "game seconds"], rows))
    print()
    print("### Rest")
    print()
    rows = []
    for name, _, _ in GESTURES:
        for title in ("load %s" % name, "warped %s" % name, "released %s" % name, "reloaded %s" % name):
            rest = [e["data"] for e in sections.get(title, []) if e["source"] == "rest"]
            rows.append([title] + (["none" if rest[-1].get("timeout") else rest[-1]["seconds"]] if rest else ["none"]))
    print(ksptest.table(["when", "seconds"], rows))


# --- Validating --------------------------------------------------------------------------------------------------

REST_MAX_S = 120
WAITS = 4
# The craft of every save: the frame on the runway, Bill, Bob and Jebediah on EVA next to it.
SITUATIONS = ("LANDED", "PRELAUNCH")
CRAFT = {FRAME_VESSEL: 5, "Bill Kerman": 1, "Bob Kerman": 1, "Jebediah Kerman": 1}


def read_markdown(path):
    with open(path, encoding="utf-8") as f:
        return ksptest.read_tables(f.read())


def first(cell):
    """The number a cell starts with: "9.1°" → 9.1, "1 of 1" → 1; None when it holds none."""
    return ksptest.number((cell or "").split(" ")[0].rstrip("°"))


def frame(tables):
    """{gesture: row} from the table of the frame."""
    return {r["gesture"]: r for r in tables.get("The frame after each gesture", [[]])[0]}


def check_common(checks, tables, install):
    """The claims that do not depend on what this mod promises: the protocol ran as written."""
    fixed = install in WITH_THIS_MOD
    log = {row["line"]: row["count"] for row in tables.get("KSP.log", [[]])[0]}
    wanted = "1" if fixed else "0"
    checks.check("KSP.log: Construction Selection Sag on %s time(s)" % wanted,
                 log.get("Construction Selection Sag on") == wanted, fix=fixed,
                 detail=log.get("Construction Selection Sag on", "not read"))
    loads = 2 * len(GESTURES)
    checks.check("KSP.log: %d loads of a save" % loads, log.get("initializing flight mode") == str(loads),
                 detail=log.get("initializing flight mode", "not read"))
    selected = {r["gesture"]: r for r in tables.get("Selected", [[]])[0]}
    for name, tool, selects in GESTURES:
        row = selected.get(name, {})
        if selects:
            checks.check("%s: the click selects the short girder %d, still selected after the warp" % (name, GIRDER),
                         row.get("part") == row.get("selected") == str(GIRDER)
                         and row.get("selected, before and after the warp") == "%d %d" % (GIRDER, GIRDER),
                         detail="%s → %s; %s" % (row.get("part"), row.get("selected"),
                                                 row.get("selected, before and after the warp")))
        else:
            checks.check("%s: nothing selected, before and after the warp" % name,
                         row.get("part") == "none" and row.get("selected, before and after the warp") == "none none",
                         detail=row.get("selected, before and after the warp", "not read"))
        checks.check("%s: the game on the %s tool, then place" % (name, tool),
                     row.get("tools") == "%s place" % tool, detail=row.get("tools", "not read"))
    warps = {r["gesture"]: first(r["game seconds"]) for r in tables.get("Warp", [[]])[0]}
    short = [name for name, _, _ in GESTURES if (warps.get(name) or 0) < 5]
    checks.check("time warps at each gesture, 5 s of game time at least",
                 len(warps) == len(GESTURES) and not short,
                 detail=", ".join("%s %s s" % (n, s) for n, s in warps.items()) or "none")
    rest = tables.get("Rest", [[]])[0]
    slow = [r["when"] for r in rest if (ksptest.number(r["seconds"]) or REST_MAX_S + 1) > REST_MAX_S]
    checks.check("every craft comes to rest at each wait", len(rest) == WAITS * len(GESTURES) and not slow,
                 detail="not at rest: %s" % (", ".join(slow) or "none"))
    return log
